import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCENE_INPUT = ROOT / "data/processed/blender_scene_input.json"
USD_STAGE = ROOT / "usd/stages/hkia_airport_twin_stage.usda"
MANIFEST_OUT = ROOT / "outputs/reports/usd_export_manifest.json"


def _quote(value: object) -> str:
    return str(value).replace("\\", "\\\\").replace('"', '\\"')


def _prim_block(path: str, category: str, source: str, scenario: str, compatibility: str, extra: dict) -> str:
    attrs = [
        f'        string asset_category = "{_quote(category)}"',
        f'        string source = "{_quote(source)}"',
        f'        string scenario_relevance = "{_quote(scenario)}"',
        f'        string future_omniverse_compatibility = "{_quote(compatibility)}"',
    ]
    for key, value in extra.items():
        attrs.append(f'        string {key} = "{_quote(value)}"')
    return "\n".join([f'    def Xform "{path}"', "    {", *attrs, "    }"])


def export_stage() -> dict:
    if not SCENE_INPUT.exists():
        raise FileNotFoundError(f"Missing {SCENE_INPUT}. Run python3 -m src.pipelines.process_roads first.")

    scene = json.loads(SCENE_INPUT.read_text())
    USD_STAGE.parent.mkdir(parents=True, exist_ok=True)

    road_count = len(scene["roads"])
    intersection_count = len(scene["intersections"])
    block_count = len(scene["placeholder_blocks"])
    route_types = sorted({road["route_type"] for road in scene["roads"]})

    lines = [
        "#usda 1.0",
        "(",
        '    defaultPrim = "World"',
        '    metersPerUnit = 1',
        '    upAxis = "Z"',
        ")",
        "",
        'def Xform "World"',
        "{",
        '    string project = "AirportTwin AI"',
        '    string source = "OpenStreetMap via OSMnx"',
        f'    string crs = "{_quote(scene["crs"])}"',
        '    string stage_role = "USD-ready smart mobility digital twin hierarchy"',
        '    string future_omniverse_compatibility = "Layered hierarchy prepared for Omniverse import and later material/physics binding"',
        "",
        _prim_block(
            "Airport",
            "site_context",
            "OpenStreetMap plus simplified procedural placeholders",
            "All HKIA perimeter mobility scenarios",
            "Container prim for airport-specific layers",
            {"area": "Hong Kong International Airport / North Lantau"},
        ),
        "",
        _prim_block(
            "RoadNetwork",
            "roads",
            "data/processed/road_edges.geojson",
            "Shuttle, cargo, emergency, taxi/private vehicle route planning",
            "Road mesh prims can be replaced by authored USD mesh layers",
            {"road_mesh_records": road_count, "route_types": ", ".join(route_types)},
        ),
        "",
        _prim_block(
            "Intersections",
            "junctions",
            "data/processed/road_nodes.geojson",
            "Signal timing and conflict analysis placeholders",
            "Marker prims can be replaced by signal controller assets",
            {"intersection_markers": intersection_count},
        ),
        "",
        _prim_block(
            "Buildings",
            "buildings",
            "procedural placeholder blocks",
            "Terminal, cargo, and perimeter context",
            "Mass models can be swapped for official BIM/CAD-derived USD assets",
            {"placeholder_blocks": block_count},
        ),
        "",
        _prim_block(
            "Vehicles",
            "vehicles",
            "scenario configuration placeholders",
            "Autonomous shuttle, cargo, emergency, taxi, private vehicle actors",
            "Vehicle prims can bind to simulator-specific behavior schemas",
            {"vehicle_asset_status": "placeholder"},
        ),
        "",
        _prim_block(
            "Signals",
            "signals",
            "intersection markers and future traffic-control data",
            "Signal timing, priority routing, and junction logic",
            "Prepared for future traffic light USD assets and control metadata",
            {"signal_asset_status": "placeholder"},
        ),
        "",
        _prim_block(
            "ScenarioObjects",
            "scenario_objects",
            "src/config/scenarios/*.yaml",
            "Weather, spawn points, priority corridors, and metric probes",
            "Scenario objects can be loaded as separate USD layers or simulator configs",
            {"scenario_count": 3},
        ),
        "}",
        "",
    ]
    USD_STAGE.write_text("\n".join(lines))

    manifest = {
        "stage": str(USD_STAGE),
        "default_prim": "/World",
        "hierarchy": [
            "/World",
            "/World/Airport",
            "/World/RoadNetwork",
            "/World/Intersections",
            "/World/Buildings",
            "/World/Vehicles",
            "/World/Signals",
            "/World/ScenarioObjects",
        ],
        "road_mesh_records": road_count,
        "intersection_markers": intersection_count,
        "placeholder_blocks": block_count,
        "route_types": route_types,
    }
    MANIFEST_OUT.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_OUT.write_text(json.dumps(manifest, indent=2))
    return manifest


def main() -> None:
    print(json.dumps(export_stage(), indent=2))


if __name__ == "__main__":
    main()

