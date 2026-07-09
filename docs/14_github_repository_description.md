# 14 GitHub Repository Description

## GitHub Short Description

AI-assisted GIS-to-3D digital twin MVP for Hong Kong International Airport smart mobility simulation.

## README Opening Paragraph

AirportTwin AI is a macOS-compatible portfolio project that converts public OpenStreetMap data around Hong Kong International Airport and North Lantau into processed GIS layers, scene-ready road meshes, smart mobility scenario configs, and a USD-ready digital twin hierarchy. It is designed as a public proof of concept for smart mobility and digital twin engineering, with an honest focus on pipeline automation and simulation readiness rather than photorealistic rendering.

## Feature List

- Downloads HKIA / North Lantau road network data using OSMnx.
- Projects and processes road data with GeoPandas, Shapely, PyProj, and NetworkX-ready graph outputs.
- Exports raw GraphML, processed GeoJSON, route candidates, and Blender scene input JSON.
- Converts road centerlines into flat road mesh records and intersection markers.
- Generates a GIS preview screenshot and OBJ/MTL scene fallback when Blender is unavailable.
- Provides a Blender Python scene builder for `.blend` and rendered preview output when Blender is installed.
- Creates a USD-ready stage hierarchy under `/World`.
- Defines three smart mobility scenarios for shuttle, cargo, and emergency/weather operations.
- Includes portfolio documentation, public repository copy, demo walkthrough, and GitHub metadata guidance.

## Tech Stack

- Python
- OSMnx
- GeoPandas
- Shapely
- NetworkX
- PyProj
- Matplotlib
- Blender Python API
- USD ASCII `.usda` structure
- YAML / JSON configuration
- Markdown and Mermaid documentation

## Demo Outputs Section

Current verified outputs:

- `data/raw/hkia_drive.graphml`
- `data/processed/road_nodes.geojson`
- `data/processed/road_edges.geojson`
- `data/processed/route_candidates.geojson`
- `data/processed/blender_scene_input.json`
- `outputs/screenshots/gis_network_preview.png`
- `outputs/scene_preview/hkia_digital_twin_mvp.obj`
- `outputs/scene_preview/hkia_digital_twin_mvp.mtl`
- `usd/stages/hkia_airport_twin_stage.usda`
- `outputs/reports/blender_verification.json`
- `outputs/reports/usd_export_manifest.json`

Verified MVP metrics:

- 416 OSM graph nodes
- 689 OSM graph edges
- 577 processed road edges
- 450 road mesh records
- 180 intersection markers

## Limitations Section

This is a proof-of-concept digital twin pipeline, not an official airport simulator. It uses public OpenStreetMap data rather than authoritative HKIA GIS or CAD/BIM datasets. Road lanes, signals, buildings, vehicle behavior, weather, and traffic logic are simplified. Blender rendering requires a local Blender installation; without Blender, the project produces an OBJ/MTL fallback scene. Omniverse integration is planned as future work and is not claimed as completed.
