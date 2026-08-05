# AirportTwin AI

**AI-native GIS-to-3D digital twin pipeline for Hong Kong International Airport smart mobility simulation**

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![GIS](https://img.shields.io/badge/GIS-OSMnx%20%7C%20GeoPandas-green)
![3D](https://img.shields.io/badge/3D-Blender%20Python-orange)
![USD](https://img.shields.io/badge/USD-ready-lightgrey)
![Platform](https://img.shields.io/badge/platform-macOS-informational)
![Status](https://img.shields.io/badge/status-stable%20MVP-success)

AirportTwin AI is a portfolio-grade proof of concept that converts public OpenStreetMap road data around **Hong Kong International Airport (HKIA)** and **North Lantau** into cleaned GIS layers, scene-ready road meshes, smart mobility scenario configs, and a USD-ready digital twin hierarchy.

It was built to answer a practical R&D question:

> How can an AI-assisted engineering workflow turn real-world spatial data into a simulation-ready smart mobility digital twin foundation?

The current scope is a working, inspectable pipeline for **GIS acquisition -> road processing -> 3D scene preparation -> USD-ready asset organization -> scenario planning**. Photorealistic airport modeling and a completed Omniverse simulator are outside the current MVP.

## Why This Project Exists

Traditional digital twin work often starts with manual 3D modeling or platform-specific scene authoring. That can create impressive visuals, but it may be hard to reproduce, update, or connect back to real transport network data.

AirportTwin AI starts with real GIS data, followed by automated scene and asset generation.

```mermaid
flowchart TB
  subgraph Traditional["Traditional Digital Twin Workflow"]
    T1["Manual modeling / CAD import"] --> T2["Scene cleanup"]
    T2 --> T3["Visual review"]
    T3 --> T4["Late-stage simulation mapping"]
  end

  subgraph AirportTwin["AirportTwin AI Workflow"]
    A1["Public spatial data"] --> A2["GIS processing"]
    A2 --> A3["Road mesh preparation"]
    A3 --> A4["Scenario configuration"]
    A4 --> A5["USD-ready hierarchy"]
  end
```

## Why AI-Native Digital Twins

The “AI” in AirportTwin AI is architectural: the system is organized as cooperating agents with clear responsibilities. Each agent owns a distinct part of the pipeline, making the system easier to extend, audit, and explain.

```mermaid
flowchart LR
  SDA["Spatial Data Agent<br/>OSM download, CRS, GIS layers"] --> RNA["Road Network Agent<br/>classification, lane placeholders"]
  RNA --> SBA["Scene Builder Agent<br/>road meshes, blocks, markers"]
  RNA --> SPA["Scenario Planner Agent<br/>mobility use cases"]
  SBA --> AMA["Asset Management Agent<br/>inventory, naming, metadata"]
  SPA --> SLA["Simulation Logic Agent<br/>rules, spawns, metrics"]
  AMA --> USD["USD Export Layer<br/>/World hierarchy"]
  SLA --> DOC["Documentation Agent<br/>case study, demo, public docs"]
  USD --> DOC
```

This is useful for smart mobility R&D because digital twins are multi-domain systems: GIS, roads, vehicles, signals, assets, scenarios, and simulation logic all need to stay coordinated.

## Why Hong Kong International Airport

HKIA is a strong smart mobility testbed because it combines:

- airport perimeter roads
- terminal access and staff shuttle movement
- taxi and private vehicle circulation
- cargo and logistics access
- emergency routing requirements
- North Lantau smart mobility relevance
- future autonomous vehicle testing potential

The area is complex enough to be credible, but bounded enough for a focused MVP.

## Verified MVP Metrics

The current verified run produced:

| Metric | Count |
|---|---:|
| OSM graph nodes | 416 |
| OSM graph edges | 689 |
| Processed road edges | 577 |
| Road mesh records | 450 |
| Intersection markers | 180 |

## Project Status

| Component | Status |
|---|---|
| GIS pipeline | Completed |
| Scene generation | Completed with OBJ fallback |
| Blender render | Pending local Blender install |
| USD hierarchy | Completed |
| Scenario configs | Completed |
| Omniverse integration | Future work |

## Demo Preview

Current verified GIS preview:

![HKIA GIS road network preview](outputs/screenshots/gis_network_preview.png)

Generated preview artifacts:

```text
outputs/screenshots/gis_network_preview.png
outputs/scene_preview/hkia_digital_twin_mvp.obj
outputs/scene_preview/hkia_digital_twin_mvp.mtl
outputs/scene_preview/scene_generation_manifest.json
usd/stages/hkia_airport_twin_stage.usda
```

If Blender is installed locally, the same scene command can also generate:

```text
outputs/scene_preview/hkia_digital_twin_mvp.blend
outputs/screenshots/blender_scene_preview.png
```

## System Architecture

```mermaid
flowchart TD
  OSM["OpenStreetMap<br/>HKIA / North Lantau"] --> DL["download_osm.py"]
  DL --> RAW["data/raw/hkia_drive.graphml"]
  RAW --> PROC["process_roads.py"]
  PROC --> NODES["road_nodes.geojson"]
  PROC --> EDGES["road_edges.geojson"]
  PROC --> ROUTES["route_candidates.geojson"]
  PROC --> SCENEJSON["blender_scene_input.json"]
  SCENEJSON --> SCENE["generate_scene.py"]
  SCENE --> OBJ["OBJ/MTL fallback"]
  SCENE --> BLENDER["Blender .blend + screenshot<br/>when Blender is installed"]
  SCENEJSON --> USD["export_usd.py"]
  USD --> STAGE["usd/stages/hkia_airport_twin_stage.usda"]
  ROUTES --> SCENARIOS["scenario YAML configs"]
```

## GIS Pipeline

```mermaid
flowchart LR
  A["AOI center<br/>HKIA / North Lantau"] --> B["OSMnx drive graph"]
  B --> C["GraphML raw archive"]
  C --> D["Project to EPSG:2326"]
  D --> E["GeoPandas nodes/edges"]
  E --> F["Road classification"]
  F --> G["Route candidates"]
  G --> H["GeoJSON + preview PNG"]
```

Key outputs:

```text
data/raw/hkia_drive.graphml
data/processed/road_nodes.geojson
data/processed/road_edges.geojson
data/processed/route_candidates.geojson
data/processed/blender_scene_input.json
```

## USD Asset Pipeline

AirportTwin AI creates an inspectable USD ASCII stage with a simulation-oriented hierarchy:

```mermaid
flowchart TD
  W["/World"] --> A["/Airport"]
  W --> R["/RoadNetwork"]
  W --> I["/Intersections"]
  W --> B["/Buildings"]
  W --> V["/Vehicles"]
  W --> S["/Signals"]
  W --> O["/ScenarioObjects"]
```

Current USD output:

```text
usd/stages/hkia_airport_twin_stage.usda
outputs/reports/usd_export_manifest.json
```

Each major prim includes metadata for:

- asset category
- source data
- scenario relevance
- future Omniverse compatibility

## Scenario Generation

```mermaid
flowchart LR
  RN["Processed road network"] --> A["Autonomous staff shuttle"]
  RN --> B["Cargo congestion"]
  RN --> C["Heavy rain emergency route"]
  A --> M["Metrics: travel time, dwell, conflicts"]
  B --> N["Metrics: queue length, delay, throughput"]
  C --> O["Metrics: response time, preemption, visibility"]
```

Scenario files:

```text
src/config/scenarios/autonomous_staff_shuttle.yaml
src/config/scenarios/cargo_congestion.yaml
src/config/scenarios/heavy_rain_emergency_route.yaml
```

## Repository Architecture

```mermaid
flowchart TD
  ROOT["airport-twin-ai"] --> DOCS["docs<br/>architecture, case study, public technical docs"]
  ROOT --> SRC["src"]
  SRC --> AGENTS["agents<br/>responsibility modules"]
  SRC --> PIPE["pipelines<br/>download, process, scene, USD"]
  SRC --> BLEND["blender<br/>scene generation scripts"]
  SRC --> CONFIG["config<br/>area, scenarios, asset schema"]
  ROOT --> DATA["data<br/>raw and processed GIS outputs"]
  ROOT --> OUT["outputs<br/>screenshots, reports, scene preview"]
  ROOT --> USD["usd<br/>USD-ready stages/layers/assets"]
  ROOT --> DEMO["demo<br/>script and walkthrough"]
```

## Quick Start

### 1. Install Python Dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

### 2. Optional: Install Blender On macOS

Blender is optional for the GIS pipeline. It is required only for `.blend` and Blender-rendered screenshot output.

```bash
brew install --cask blender
```

### 3. Check Environment

```bash
python3 -m src.pipelines.check_environment
```

### 4. Run The MVP Pipeline

```bash
python3 -m src.pipelines.download_osm
python3 -m src.pipelines.process_roads
python3 -m src.pipelines.generate_scene
python3 -m src.pipelines.export_assets
python3 -m src.pipelines.verify_blender
```

If Blender is not installed, `generate_scene` writes an OBJ/MTL fallback scene. If Blender is installed, it runs the Blender Python scene script.

## Main Commands

| Command | Purpose |
|---|---|
| `python3 -m src.pipelines.check_environment` | Check Python packages and Blender availability |
| `python3 -m src.pipelines.download_osm` | Download HKIA / North Lantau OSM road graph |
| `python3 -m src.pipelines.process_roads` | Process GIS layers and scene input JSON |
| `python3 -m src.pipelines.generate_scene` | Generate Blender scene or OBJ fallback |
| `python3 -m src.pipelines.export_usd` | Generate USD-ready stage |
| `python3 -m src.pipelines.export_assets` | Generate asset inventory, simulation config, and USD stage |
| `python3 -m src.pipelines.verify_blender` | Verify Blender installation and expected render outputs |

## Tech Stack

- Python
- OSMnx
- GeoPandas
- Shapely
- NetworkX
- PyProj
- Matplotlib
- Blender Python API
- USD ASCII `.usda`
- YAML / JSON
- Markdown + Mermaid

## Documentation Map

| Document | Purpose |
|---|---|
| [Project Overview](docs/01_project_overview.md) | Context and roadmap |
| [System Architecture](docs/02_system_architecture.md) | Technical architecture |
| [GIS Pipeline](docs/04_gis_pipeline.md) | OSM and GeoPandas workflow |
| [USD Asset Pipeline](docs/06_usd_asset_pipeline.md) | USD-ready hierarchy |
| [Simulation Scenarios](docs/07_simulation_scenarios.md) | Scenario definitions |
| [Portfolio Case Study](docs/12_portfolio_case_study.md) | Recruiter-facing project narrative |
| [GitHub Repository Description](docs/14_github_repository_description.md) | Public repository copy |
| [GitHub Metadata](docs/17_github_metadata.md) | Topics, About text, and social preview guidance |
| [Repository Audit](docs/18_repository_audit_report.md) | Public quality audit and remaining gaps |

## Current Scope

Completed:

- Real OSM data acquisition around HKIA / North Lantau
- GIS processing and route classification
- Scene-ready road mesh records
- OBJ/MTL preview fallback
- Blender Python scene script
- USD-ready hierarchy
- Three smart mobility scenario configs
- Portfolio documentation

Not completed:

- Official airport GIS integration
- Photorealistic airport modeling
- Full traffic simulation
- Full Omniverse simulation
- ROS vehicle control or sensor runtime
- Certified operational airport analysis

## Roadmap

See [ROADMAP.md](ROADMAP.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT License. See [LICENSE](LICENSE).

## Portfolio Positioning

> My background is not in traditional 3D artistry; my strength is designing AI-assisted digital twin pipelines that turn real-world spatial data into simulation-ready smart mobility environments.
