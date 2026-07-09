# AirportTwin AI v1.0 Release Notes

## Summary

AirportTwin AI v1.0 is a stable portfolio MVP for AI-assisted GIS-to-3D digital twin generation around Hong Kong International Airport perimeter roads.

The release proves the core pipeline:

```text
OSM road data -> GIS processing -> scene-ready road meshes -> preview outputs -> USD-ready hierarchy -> scenario configs
```

## Highlights

- Real OSM road network extraction around HKIA / North Lantau.
- Processed road and node GeoJSON outputs.
- Route category preparation for airport access, cargo, local, and regional roads.
- Scene-ready JSON for Blender or OBJ/MTL fallback generation.
- USD-ready `/World` hierarchy with metadata.
- Three smart mobility scenarios:
  - autonomous airport staff shuttle
  - cargo vehicle congestion
  - heavy rain emergency priority route
- Recruiter-facing portfolio documentation.

## Verified MVP Metrics

| Metric | Count |
|---|---:|
| OSM graph nodes | 416 |
| OSM graph edges | 689 |
| Processed road edges | 577 |
| Road mesh records | 450 |
| Intersection markers | 180 |

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Optional Blender install:

```bash
brew install --cask blender
```

## Run

```bash
python3 -m src.pipelines.check_environment
python3 -m src.pipelines.download_osm
python3 -m src.pipelines.process_roads
python3 -m src.pipelines.generate_scene
python3 -m src.pipelines.export_assets
```

## Known Limitations

- Public OSM data only.
- No full Omniverse simulation yet.
- No full traffic simulator runtime yet.
- Blender rendering depends on a local Blender installation.

