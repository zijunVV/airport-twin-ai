import json
import math
from pathlib import Path
import shutil
import subprocess
from typing import Optional


ROOT = Path(__file__).resolve().parents[2]
SCENE_INPUT = ROOT / "data/processed/blender_scene_input.json"
BLENDER_SCRIPT = ROOT / "src/blender/build_hkia_scene.py"
OBJ_OUT = ROOT / "outputs/scene_preview/hkia_digital_twin_mvp.obj"
MTL_OUT = ROOT / "outputs/scene_preview/hkia_digital_twin_mvp.mtl"
MANIFEST_OUT = ROOT / "outputs/scene_preview/scene_generation_manifest.json"


def _find_blender() -> Optional[str]:
    blender = shutil.which("blender")
    if blender:
        return blender
    app_binary = Path("/Applications/Blender.app/Contents/MacOS/Blender")
    if app_binary.exists():
        return str(app_binary)
    return None


def _quad_for_segment(start: list[float], end: list[float], width: float) -> list[tuple[float, float, float]]:
    x1, y1, _ = start
    x2, y2, _ = end
    dx = x2 - x1
    dy = y2 - y1
    length = math.hypot(dx, dy)
    if length < 0.5:
        return []
    half_width = max(width, 3.5) / 2
    nx = -dy / length
    ny = dx / length
    return [
        (x1 + nx * half_width, y1 + ny * half_width, 0.02),
        (x1 - nx * half_width, y1 - ny * half_width, 0.02),
        (x2 - nx * half_width, y2 - ny * half_width, 0.02),
        (x2 + nx * half_width, y2 + ny * half_width, 0.02),
    ]


def _write_obj_fallback() -> dict:
    if not SCENE_INPUT.exists():
        raise FileNotFoundError(f"Missing {SCENE_INPUT}. Run python3 -m src.pipelines.process_roads first.")

    scene = json.loads(SCENE_INPUT.read_text())
    OBJ_OUT.parent.mkdir(parents=True, exist_ok=True)

    materials = {
        "regional_access": "mat_regional_access",
        "airport_access": "mat_airport_access",
        "cargo_candidate": "mat_cargo_candidate",
        "emergency_candidate": "mat_emergency_candidate",
        "local_access": "mat_local_access",
        "airport_block": "mat_airport_block",
    }
    MTL_OUT.write_text(
        "\n".join(
            [
                "newmtl mat_regional_access\nKd 0.08 0.10 0.12",
                "newmtl mat_airport_access\nKd 0.10 0.20 0.45",
                "newmtl mat_cargo_candidate\nKd 0.38 0.24 0.08",
                "newmtl mat_emergency_candidate\nKd 0.55 0.05 0.05",
                "newmtl mat_local_access\nKd 0.22 0.24 0.25",
                "newmtl mat_airport_block\nKd 0.55 0.58 0.60",
            ]
        )
        + "\n"
    )

    vertex_count = 0
    face_count = 0
    lines = [f"mtllib {MTL_OUT.name}", "o AirportTwin_AI_MVP"]
    for road in scene["roads"]:
        route_type = road["route_type"]
        lines.append(f"g {road['asset_id']}_{route_type}")
        lines.append(f"usemtl {materials.get(route_type, 'mat_local_access')}")
        for start, end in zip(road["points"][:-1], road["points"][1:]):
            quad = _quad_for_segment(start, end, road["width_m"])
            if not quad:
                continue
            for vertex in quad:
                lines.append(f"v {vertex[0]:.3f} {vertex[1]:.3f} {vertex[2]:.3f}")
            lines.append(f"f {vertex_count + 1} {vertex_count + 2} {vertex_count + 3} {vertex_count + 4}")
            vertex_count += 4
            face_count += 1

    for block in scene["placeholder_blocks"]:
        x, y, z = block["location"]
        sx, sy, sz = block["dimensions"]
        minx, maxx = x - sx / 2, x + sx / 2
        miny, maxy = y - sy / 2, y + sy / 2
        minz, maxz = z - sz / 2, z + sz / 2
        cube_vertices = [
            (minx, miny, minz), (maxx, miny, minz), (maxx, maxy, minz), (minx, maxy, minz),
            (minx, miny, maxz), (maxx, miny, maxz), (maxx, maxy, maxz), (minx, maxy, maxz),
        ]
        cube_faces = [(1, 2, 3, 4), (5, 8, 7, 6), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 8, 4), (4, 8, 5, 1)]
        lines.append(f"g {block['asset_id']}")
        lines.append("usemtl mat_airport_block")
        for vertex in cube_vertices:
            lines.append(f"v {vertex[0]:.3f} {vertex[1]:.3f} {vertex[2]:.3f}")
        for face in cube_faces:
            lines.append("f " + " ".join(str(vertex_count + index) for index in face))
        vertex_count += 8
        face_count += 6

    OBJ_OUT.write_text("\n".join(lines) + "\n")
    return {
        "mode": "obj_fallback",
        "obj": str(OBJ_OUT),
        "mtl": str(MTL_OUT),
        "roads": len(scene["roads"]),
        "intersections": len(scene["intersections"]),
        "vertices": vertex_count,
        "faces": face_count,
    }


def main() -> None:
    blender = _find_blender()
    if blender:
        subprocess.run([blender, "--background", "--python", str(BLENDER_SCRIPT)], cwd=ROOT, check=True)
        manifest = {
            "mode": "blender",
            "blend": str(ROOT / "outputs/scene_preview/hkia_digital_twin_mvp.blend"),
            "screenshot": str(ROOT / "outputs/screenshots/blender_scene_preview.png"),
        }
    else:
        manifest = _write_obj_fallback()

    MANIFEST_OUT.write_text(json.dumps(manifest, indent=2))
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
