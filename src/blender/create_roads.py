import bpy


def create_road_strip(name: str, points: list[tuple[float, float, float]], width_m: float = 7.0) -> bpy.types.Object:
    curve = bpy.data.curves.new(name, type="CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = width_m / 2
    curve.resolution_u = 2
    polyline = curve.splines.new("POLY")
    polyline.points.add(len(points) - 1)
    for point, xyz in zip(polyline.points, points):
        point.co = (xyz[0], xyz[1], xyz[2], 1)
    obj = bpy.data.objects.new(name, curve)
    obj["asset_role"] = "road_mesh_placeholder"
    return obj

