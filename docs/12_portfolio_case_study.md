# 12 Portfolio Case Study

## Project

**AirportTwin AI**  
AI Agent for Generating a Simulation-Ready Digital Twin of Hong Kong International Airport Perimeter Roads

## Problem Context

Smart mobility digital twins need a practical bridge between real-world spatial data and simulation-ready environments. For airport mobility, this bridge is especially important because roads, junctions, logistics access, shuttle routes, emergency response paths, and future autonomous vehicle operations all interact in a constrained, high-value setting.

The purpose of this project is to show that a digital twin can begin as a repeatable engineering pipeline rather than a one-off manual 3D model.

## Why HKIA Perimeter Roads

Hong Kong International Airport and the North Lantau airport access area are strong smart mobility testbeds because they involve:

- airport perimeter roads
- terminal and staff shuttle circulation
- taxi and private vehicle flows
- cargo and logistics access
- emergency routes
- smart airport operations
- autonomous mobility trial relevance

This area is complex enough to be credible, but still bounded enough for a focused portfolio MVP.

## Data Pipeline

The pipeline starts with OpenStreetMap data around HKIA / North Lantau.

```text
OpenStreetMap
  -> OSMnx drive graph
  -> projected road network in EPSG:2326
  -> processed GeoJSON road and node layers
  -> Blender scene input JSON
  -> OBJ/Blender preview scene
  -> USD-ready hierarchy
```

Verified MVP metrics:

- 416 OSM graph nodes
- 689 OSM graph edges
- 577 processed road edges
- 450 road mesh records
- 180 intersection markers

## Agent Architecture

```mermaid
flowchart LR
  SDA["Spatial Data Agent"] --> RNA["Road Network Agent"]
  RNA --> SBA["Scene Builder Agent"]
  RNA --> SPA["Scenario Planner Agent"]
  SBA --> AMA["Asset Management Agent"]
  SPA --> SLA["Simulation Logic Agent"]
  AMA --> USD["USD-Ready Export Layer"]
  SLA --> DOC["Documentation Agent"]
  USD --> DOC
```

The agent architecture separates concerns:

- spatial acquisition and projection
- road classification and mesh preparation
- scene generation
- asset inventory
- scenario planning
- simulation configuration
- documentation and portfolio communication

## GIS-To-3D Workflow

The road network is downloaded with OSMnx and processed with GeoPandas/Shapely. Road centerlines are projected into Hong Kong 1980 Grid so geometry operations use meters. The system classifies each road into route roles such as airport access, cargo candidate, local access, or regional access.

The processed road lines are converted into flat road mesh records. Intersections are exported as marker points. Terminal, cargo, and perimeter areas are represented as simple placeholder blocks so the digital twin has spatial context without pretending to be a photorealistic airport model.

## Asset Pipeline

The asset pipeline separates digital twin components into stable categories:

- Roads
- Intersections
- Buildings
- Vehicles
- Signals
- Vegetation
- Scenario objects

The current USD-ready stage is:

```text
usd/stages/hkia_airport_twin_stage.usda
```

It defines:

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

Each major prim includes metadata for asset category, source data, scenario relevance, and future Omniverse compatibility.

## Simulation Scenarios

The portfolio includes three scenario configuration files:

- `src/config/scenarios/autonomous_staff_shuttle.yaml`
- `src/config/scenarios/cargo_congestion.yaml`
- `src/config/scenarios/heavy_rain_emergency_route.yaml`

These scenarios cover:

- autonomous staff shuttle operation during weekday morning peak
- cargo vehicle congestion near logistics access roads
- heavy rain, reduced visibility, and emergency vehicle priority routing

Each scenario defines vehicle types, route logic, traffic density, weather, visibility, spawn assumptions, and metrics.

## Current Outputs

Generated outputs include:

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

Blender was not installed in the current local verification environment, so the project generated an OBJ/MTL fallback scene. On a Mac with Blender installed, the same scene command can generate a `.blend` file and rendered preview image.

## Limitations

This is not an operational airport simulator. It uses public OSM data rather than authoritative airport GIS. Lane counts, traffic signals, weather, vehicle behavior, and building geometry are simplified. The Blender scene is intentionally low-detail because the main value is automation, structure, and simulation readiness.

## Future Omniverse Integration

The project is designed so Omniverse can become a future integration target:

1. Replace placeholder USD prims with mesh USD layers.
2. Bind materials, semantics, and physics metadata.
3. Add vehicle and sensor assets.
4. Connect scenario YAML to simulator runtime logic.
5. Add weather, lighting, traffic signal, and V2X behavior.
6. Validate against authoritative GIS and traffic data.

The important design decision is that the project already separates road networks, buildings, signals, vehicles, and scenario objects into a USD-ready hierarchy.

## Relevance To HKPC Smart Mobility Digital Twin Consultant Role

This project is relevant because it demonstrates the practical skills needed to connect spatial data, AI-assisted automation, 3D scene generation, asset governance, and simulation planning.

The portfolio message is:

> I may not be a traditional 3D artist, but I can design an AI-assisted digital twin pipeline that turns real-world spatial data into simulation-ready smart mobility environments.

For HKPC, the value is not only the scene preview. The value is a repeatable, inspectable pipeline that can be extended with authoritative data, simulation engines, Omniverse/USD workflows, and smart mobility use cases.

