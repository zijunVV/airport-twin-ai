# Roadmap

AirportTwin AI is currently a stable MVP. The roadmap below separates completed work from credible next steps.

## v1.0 - Stable Portfolio MVP

Status: completed

- Real OSM download around HKIA / North Lantau.
- Road network projection and processing.
- GeoJSON outputs for road nodes, road edges, and route candidates.
- Scene input JSON for 3D generation.
- OBJ/MTL fallback scene output.
- Blender Python scene generation script.
- USD-ready `/World` hierarchy.
- Three smart mobility scenario YAML files.
- Portfolio documentation and public repository materials.

## v1.1 - Engineering Hardening

Status: planned

- Add unit tests for route classification and scene JSON export.
- Add CLI arguments for area radius, output paths, and run modes.
- Add structured logging.
- Add optional data validation reports.
- Improve failure messages for missing GIS/Blender dependencies.

## v1.2 - Blender Scene Quality

Status: planned

- Add lane markings, curbs, basic traffic signals, bus stops, and cargo gate placeholders.
- Add material presets for route categories.
- Add camera presets for portfolio screenshots.
- Add weather visualization presets for heavy rain and reduced visibility.

## v1.3 - Simulation Integration Preparation

Status: planned

- Export route candidate files suitable for SUMO or CARLA preprocessing.
- Add vehicle spawn point generation.
- Add signal timing placeholder schema.
- Add scenario metric probe definitions.

## v2.0 - Future Omniverse / ROS Integration

Status: future work

- Replace placeholder USD prims with richer authored USD mesh layers.
- Add semantic labels, physics metadata, and material binding.
- Add ROS-friendly vehicle and sensor placeholders.
- Connect scenario YAML to simulation runtime behavior.
- Validate against authoritative airport or transport datasets if available.
