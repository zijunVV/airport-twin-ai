import bpy


def add_cylinder_asset(name: str, location: tuple[float, float, float], radius: float, depth: float, role: str) -> bpy.types.Object:
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=radius, depth=depth, location=location)
    obj = bpy.context.object
    obj.name = name
    obj["asset_role"] = role
    return obj


def add_signal_pole(name: str, location: tuple[float, float, float]) -> bpy.types.Object:
    return add_cylinder_asset(name, location, radius=0.15, depth=5.0, role="traffic_signal_placeholder")

