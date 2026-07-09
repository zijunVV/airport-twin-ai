# 11 MVP Run Log

## Environment Check

Verified locally:

- Python: 3.9.6
- OSMnx: 2.0.7
- GeoPandas: 1.0.1
- Shapely: 2.0.7
- NetworkX: 3.2.1
- PyProj: 3.6.1
- Pandas: 2.3.0
- Matplotlib: 3.9.4
- Blender: not found on PATH or in `/Applications/Blender.app`

## OSM Download

Command:

```bash
python3 -m src.pipelines.download_osm
```

Output:

- `data/raw/hkia_drive.graphml`
- 416 graph nodes
- 689 graph edges

## Road Processing

Command:

```bash
python3 -m src.pipelines.process_roads
```

Output:

- `data/processed/road_nodes.geojson`
- `data/processed/road_edges.geojson`
- `data/processed/route_candidates.geojson`
- `data/processed/blender_scene_input.json`
- `outputs/screenshots/gis_network_preview.png`

Processed counts:

- 577 road edges
- 416 nodes
- 450 scene road records
- 180 intersection markers

## Scene Generation

Command:

```bash
python3 -m src.pipelines.generate_scene
```

Because Blender was not installed locally, the command used the OBJ fallback path.

Output:

- `outputs/scene_preview/hkia_digital_twin_mvp.obj`
- `outputs/scene_preview/hkia_digital_twin_mvp.mtl`
- `outputs/scene_preview/scene_generation_manifest.json`

OBJ fallback counts:

- 450 roads
- 20,448 vertices
- 5,124 faces

## Blender Verification

Command:

```bash
python3 -m src.pipelines.verify_blender
```

Local result:

- Blender was not found on PATH or at `/Applications/Blender.app/Contents/MacOS/Blender`.
- Verification manifest written to `outputs/reports/blender_verification.json`.
- Expected Blender outputs are `outputs/scene_preview/hkia_digital_twin_mvp.blend` and `outputs/screenshots/blender_scene_preview.png` once Blender is installed.

## USD-Ready Export

Command:

```bash
python3 -m src.pipelines.export_usd
```

Output:

- `usd/stages/hkia_airport_twin_stage.usda`
- `outputs/reports/usd_export_manifest.json`

Hierarchy:

```text
/World
  /Airport
  /RoadNetwork
  /Intersections
  /Buildings
  /Vehicles
  /Signals
  /ScenarioObjects
```

The stage contains metadata for asset category, source, scenario relevance, and future Omniverse compatibility.
