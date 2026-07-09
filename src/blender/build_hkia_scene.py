import bpy
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = ROOT / "data/processed/blender_scene_input.json"
DEFAULT_BLEND = ROOT / "outputs/scene_preview/hkia_digital_twin_mvp.blend"
DEFAULT_RENDER = ROOT / "outputs/screenshots/blender_scene_preview.png"


def clear_scene() -> None:
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()


def make_collection(name: str) -> bpy.types.Collection:
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    collection = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(collection)
    return collection


def link_to_collection(obj: bpy.types.Object, collection: bpy.types.Collection) -> None:
    collection.objects.link(obj)
    for existing in list(obj.users_collection):
        if existing != collection:
            existing.objects.unlink(obj)


def make_material(name: str, color: tuple[float, float, float, float]) -> bpy.types.Material:
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    material = bpy.data.materials.new(name)
    material.diffuse_color = color
    return material


def add_block(name: str, location: list[float], scale: list[float], collection: bpy.types.Collection, material: bpy.types.Material) -> None:
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    obj["asset_role"] = "airport_placeholder"
    obj.data.materials.append(material)
    link_to_collection(obj, collection)


def road_mesh_from_points(name: str, points: list[list[float]], width: float, collection: bpy.types.Collection, material: bpy.types.Material) -> None:
    vertices = []
    faces = []
    half_width = max(width, 3.5) / 2

    for start, end in zip(points[:-1], points[1:]):
        x1, y1, _ = start
        x2, y2, _ = end
        dx = x2 - x1
        dy = y2 - y1
        length = math.hypot(dx, dy)
        if length < 0.5:
            continue
        nx = -dy / length
        ny = dx / length
        base = len(vertices)
        vertices.extend(
            [
                (x1 + nx * half_width, y1 + ny * half_width, 0.02),
                (x1 - nx * half_width, y1 - ny * half_width, 0.02),
                (x2 - nx * half_width, y2 - ny * half_width, 0.02),
                (x2 + nx * half_width, y2 + ny * half_width, 0.02),
            ]
        )
        faces.append((base, base + 1, base + 2, base + 3))

    if not faces:
        return

    mesh = bpy.data.meshes.new(f"{name}_mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    obj["asset_role"] = "road_mesh"
    obj.data.materials.append(material)
    link_to_collection(obj, collection)


def add_intersection_marker(name: str, location: tuple[float, float, float], collection: bpy.types.Collection, material: bpy.types.Material) -> None:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=6, radius=5.0, location=location)
    obj = bpy.context.object
    obj.name = name
    obj["asset_role"] = "intersection_marker"
    obj.data.materials.append(material)
    link_to_collection(obj, collection)


def add_camera_and_light() -> None:
    bpy.ops.object.light_add(type="SUN", location=(0, 0, 900))
    sun = bpy.context.object
    sun.name = "sun_key_light"
    sun.data.energy = 2.5

    bpy.ops.object.camera_add(location=(0, -2600, 1800), rotation=(math.radians(58), 0, 0))
    camera = bpy.context.object
    bpy.context.scene.camera = camera
    camera.name = "overview_camera"
    camera.data.lens = 28


def configure_render(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        bpy.context.scene.render.engine = "BLENDER_EEVEE_NEXT"
    except TypeError:
        bpy.context.scene.render.engine = "BLENDER_EEVEE"
    bpy.context.scene.render.resolution_x = 1600
    bpy.context.scene.render.resolution_y = 1000
    bpy.context.scene.render.filepath = str(path)


def main() -> None:
    if not DEFAULT_INPUT.exists():
        raise FileNotFoundError(f"Missing scene input: {DEFAULT_INPUT}. Run python3 -m src.pipelines.process_roads first.")

    scene = json.loads(DEFAULT_INPUT.read_text())

    clear_scene()
    collections = {name: make_collection(name) for name in [
        "00_GIS_Reference",
        "10_Roads",
        "10_Roads_airport_access",
        "10_Roads_cargo_candidate",
        "10_Roads_emergency_candidate",
        "10_Roads_regional_access",
        "10_Roads_local_access",
        "20_Airport_Blocks",
        "30_Street_Furniture",
        "40_Signals",
        "50_Vegetation",
        "60_Scenario_Objects",
    ]}

    materials = {
        "regional_access": make_material("mat_regional_access", (0.08, 0.10, 0.12, 1)),
        "airport_access": make_material("mat_airport_access", (0.10, 0.20, 0.45, 1)),
        "cargo_candidate": make_material("mat_cargo_candidate", (0.38, 0.24, 0.08, 1)),
        "emergency_candidate": make_material("mat_emergency_candidate", (0.55, 0.05, 0.05, 1)),
        "local_access": make_material("mat_local_access", (0.22, 0.24, 0.25, 1)),
        "intersection": make_material("mat_intersection", (0.98, 0.82, 0.18, 1)),
        "block": make_material("mat_airport_blocks", (0.55, 0.58, 0.60, 1)),
    }

    for road in scene["roads"]:
        route_type = road["route_type"]
        collection = collections.get(f"10_Roads_{route_type}", collections["10_Roads"])
        material = materials.get(route_type, materials["local_access"])
        name = f"{road['asset_id']}_{route_type}"
        road_mesh_from_points(name, road["points"], road["width_m"], collection, material)

    for intersection in scene["intersections"]:
        add_intersection_marker(
            intersection["asset_id"],
            (intersection["x"], intersection["y"], intersection["z"]),
            collections["40_Signals"],
            materials["intersection"],
        )

    for block in scene["placeholder_blocks"]:
        add_block(
            block["asset_id"],
            block["location"],
            block["dimensions"],
            collections[block["collection"]],
            materials["block"],
        )

    add_camera_and_light()
    configure_render(DEFAULT_RENDER)

    DEFAULT_BLEND.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(DEFAULT_BLEND))
    bpy.ops.render.render(write_still=True)
    print(f"Saved Blender scene to {DEFAULT_BLEND}")
    print(f"Saved Blender screenshot to {DEFAULT_RENDER}")


if __name__ == "__main__":
    main()
