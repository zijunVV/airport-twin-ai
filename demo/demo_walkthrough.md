# Demo Walkthrough

## Commands

```bash
python3 -m src.pipelines.check_environment
python3 -m src.pipelines.download_osm
python3 -m src.pipelines.process_roads
python3 -m src.pipelines.generate_scene
python3 -m src.pipelines.verify_blender
python3 -m src.pipelines.export_assets
```

Optional direct Blender run:

```bash
blender --background --python src/blender/build_hkia_scene.py
```

## What To Show

1. Open `src/config/area_config.yaml` and explain the HKIA area definition.
2. Show `data/processed/road_edges.geojson` as the GIS output.
3. Open the Blender scene and show semantic collections.
4. Show `src/config/scenario_config.yaml`.
5. Show the standalone scenario files under `src/config/scenarios`.
6. Show `outputs/reports/asset_inventory.json`.
7. Open `usd/stages/hkia_airport_twin_stage.usda` and explain the USD-ready hierarchy.
8. End with the project positioning statement.
