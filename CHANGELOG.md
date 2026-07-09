# Changelog

All notable changes to AirportTwin AI are documented here.

## v1.0.0 - Stable Portfolio MVP

Released: 2026-07-08

### Added

- OSMnx-based road network download around Hong Kong International Airport / North Lantau.
- GeoPandas/Shapely road processing pipeline.
- Processed GIS outputs for nodes, edges, route candidates, and scene input.
- Matplotlib GIS preview screenshot.
- Blender Python scene generation script.
- OBJ/MTL fallback scene export when Blender is unavailable.
- USD-ready ASCII stage at `usd/stages/hkia_airport_twin_stage.usda`.
- Asset inventory and simulation config exports.
- Three smart mobility scenario YAML files.
- Portfolio case study, public repository copy, GitHub metadata, and repository audit.
- Open-source polish: README, contributing guide, roadmap, changelog, license, and repository audit.

### Verified Metrics

- 416 OSM graph nodes.
- 689 OSM graph edges.
- 577 processed road edges.
- 450 road mesh records.
- 180 intersection markers.

### Known Limitations

- Uses public OpenStreetMap data, not official airport GIS.
- Blender render requires local Blender installation.
- OBJ fallback is a preview, not a full simulator scene.
- Omniverse integration is future work.
- Traffic behavior is scenario configuration, not a running traffic simulator.
