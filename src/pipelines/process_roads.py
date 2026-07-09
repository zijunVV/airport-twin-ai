from pathlib import Path
import json
import re
import yaml


def _first_int(value: object, default: int = 2) -> int:
    match = re.search(r"\d+", str(value))
    return int(match.group()) if match else default


def _road_class(highway: object) -> str:
    value = str(highway)
    if any(token in value for token in ("motorway", "trunk", "primary")):
        return "major_access"
    if any(token in value for token in ("secondary", "tertiary")):
        return "local_connector"
    return "service_or_internal"


def _route_type(row: object) -> str:
    haystack = " ".join(
        str(row.get(key, "")).lower()
        for key in ("name", "ref", "highway", "service")
    )
    if any(token in haystack for token in ("cargo", "freight", "logistics", "catering", "asia airfreight")):
        return "cargo_candidate"
    if any(token in haystack for token in ("airport", "terminal", "chek lap kok", "skycity")):
        return "airport_access"
    if any(token in haystack for token in ("emergency", "fire", "police")):
        return "emergency_candidate"
    if any(token in haystack for token in ("motorway", "trunk", "primary")):
        return "regional_access"
    return "local_access"


def _line_points(geometry: object) -> list[list[float]]:
    if geometry.geom_type == "LineString":
        return [[float(x), float(y), 0.0] for x, y in geometry.coords]
    if geometry.geom_type == "MultiLineString":
        longest = max(geometry.geoms, key=lambda line: line.length)
        return [[float(x), float(y), 0.0] for x, y in longest.coords]
    return []


def _write_scene_input(edges, nodes, output_path: Path) -> None:
    bounds = edges.total_bounds
    origin_x = float((bounds[0] + bounds[2]) / 2)
    origin_y = float((bounds[1] + bounds[3]) / 2)

    roads = []
    for idx, row in edges.sort_values("length_m", ascending=False).head(450).reset_index().iterrows():
        points = _line_points(row.geometry)
        if len(points) < 2:
            continue
        roads.append(
            {
                "asset_id": f"road_{idx:04d}",
                "name": str(row.get("name", "")),
                "highway": str(row.get("highway", "")),
                "road_class": str(row["road_class"]),
                "route_type": str(row["route_type"]),
                "width_m": float(row["mesh_width_m"]),
                "length_m": float(row["length_m"]),
                "points": [[round(x - origin_x, 3), round(y - origin_y, 3), z] for x, y, z in points],
            }
        )

    intersections = []
    node_frame = nodes.reset_index()
    degree_col = "street_count" if "street_count" in node_frame.columns else None
    if degree_col:
        node_frame = node_frame[node_frame[degree_col].fillna(0) >= 3]
    for idx, row in node_frame.head(180).iterrows():
        intersections.append(
            {
                "asset_id": f"intersection_{idx:04d}",
                "x": round(float(row.geometry.x) - origin_x, 3),
                "y": round(float(row.geometry.y) - origin_y, 3),
                "z": 0.2,
            }
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(
            {
                "project": "AirportTwin AI",
                "source": "OpenStreetMap via OSMnx",
                "crs": str(edges.crs),
                "origin": {"x": origin_x, "y": origin_y, "z": 0.0},
                "roads": roads,
                "intersections": intersections,
                "placeholder_blocks": [
                    {
                        "asset_id": "terminal_placeholder",
                        "collection": "20_Airport_Blocks",
                        "location": [-350, 40, 10],
                        "dimensions": [700, 180, 20],
                    },
                    {
                        "asset_id": "cargo_area_placeholder",
                        "collection": "20_Airport_Blocks",
                        "location": [780, -430, 8],
                        "dimensions": [520, 280, 16],
                    },
                    {
                        "asset_id": "perimeter_security_zone",
                        "collection": "60_Scenario_Objects",
                        "location": [0, 500, 3],
                        "dimensions": [1750, 45, 6],
                    },
                ],
            },
            indent=2,
        )
    )


def _write_preview(edges, nodes, output_path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib.lines import Line2D
    import matplotlib.pyplot as plt

    route_styles = {
        "airport_access": {"color": "#1f77b4", "linewidth": 2.2, "label": "Airport access"},
        "cargo_candidate": {"color": "#ff7f0e", "linewidth": 2.0, "label": "Cargo candidate"},
        "emergency_candidate": {"color": "#d62728", "linewidth": 2.4, "label": "Emergency candidate"},
        "regional_access": {"color": "#2ca02c", "linewidth": 2.1, "label": "Regional access"},
        "local_access": {"color": "#7f7f7f", "linewidth": 0.8, "label": "Local access"},
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(12, 8))
    for route_type in ["local_access", "regional_access", "airport_access", "cargo_candidate", "emergency_candidate"]:
        group = edges[edges["route_type"] == route_type]
        if group.empty:
            continue
        style = route_styles[route_type]
        group.plot(
            ax=ax,
            color=style["color"],
            linewidth=style["linewidth"],
            alpha=0.95 if route_type != "local_access" else 0.55,
            zorder=3 if route_type != "local_access" else 1,
        )
    nodes.head(250).plot(ax=ax, markersize=5, color="#222222", alpha=0.45, zorder=4)
    ax.set_title("AirportTwin AI - HKIA / North Lantau OSM Road Network Preview")
    ax.set_axis_off()
    legend_handles = [
        Line2D(
            [0],
            [0],
            color=style["color"],
            linewidth=style["linewidth"],
            label=style["label"],
            alpha=0.95 if route_type != "local_access" else 0.55,
        )
        for route_type, style in route_styles.items()
        if not edges[edges["route_type"] == route_type].empty
    ]
    legend_handles.append(
        Line2D([0], [0], marker="o", color="none", markerfacecolor="#222222", alpha=0.45, markersize=5, label="Intersection marker")
    )
    ax.legend(handles=legend_handles, loc="lower left", fontsize=8, frameon=True)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def main() -> None:
    import osmnx as ox

    cfg = yaml.safe_load(Path("src/config/area_config.yaml").read_text())
    graph_path = Path(cfg["outputs"]["raw_graphml"])
    projected_crs = cfg["crs"]["projected"]
    nodes_out = Path(cfg["outputs"]["processed_nodes"])
    edges_out = Path(cfg["outputs"]["processed_edges"])
    routes_out = Path(cfg["outputs"]["route_candidates"])
    scene_input_out = Path(cfg["outputs"]["blender_scene_input"])
    preview_out = Path(cfg["outputs"]["gis_preview_png"])

    graph = ox.load_graphml(graph_path)
    graph_proj = ox.project_graph(graph, to_crs=projected_crs)
    nodes, edges = ox.graph_to_gdfs(graph_proj)

    keep = cfg["road_filters"]["include_highways"]
    edges = edges[edges["highway"].astype(str).str.contains("|".join(keep), regex=True, na=False)].copy()
    edges["length_m"] = edges.geometry.length
    edges["road_class"] = edges["highway"].map(_road_class)
    edges["route_type"] = edges.apply(_route_type, axis=1)
    if "lanes" in edges.columns:
        edges["lane_count_est"] = edges["lanes"].map(_first_int)
    else:
        edges["lane_count_est"] = 2
    edges["mesh_width_m"] = edges["lane_count_est"].clip(lower=1, upper=6) * 3.5
    edges["source"] = "OpenStreetMap"
    edges["digital_twin_role"] = "road_centerline"
    edges = edges[edges.geometry.notna() & ~edges.geometry.is_empty].copy()

    nodes_out.parent.mkdir(parents=True, exist_ok=True)
    nodes.to_file(nodes_out, driver="GeoJSON")
    edges.to_file(edges_out, driver="GeoJSON")
    edges[edges["route_type"].isin(["airport_access", "cargo_candidate", "emergency_candidate", "regional_access"])].to_file(
        routes_out,
        driver="GeoJSON",
    )
    _write_scene_input(edges, nodes, scene_input_out)
    _write_preview(edges, nodes, preview_out)

    print(f"Saved processed nodes to {nodes_out}")
    print(f"Saved processed edges to {edges_out}")
    print(f"Saved route candidates to {routes_out}")
    print(f"Saved Blender scene input to {scene_input_out}")
    print(f"Saved GIS preview image to {preview_out}")
    print(f"Processed roads: {len(edges):,}")
    print(f"Processed nodes: {len(nodes):,}")


if __name__ == "__main__":
    main()
