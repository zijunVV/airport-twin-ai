# 02 System Architecture

## High-Level Architecture

```mermaid
flowchart TD
  OSM["OpenStreetMap / Public GIS Data"] --> SDA["Spatial Data Agent"]
  SDA --> RAW["Raw OSM GraphML"]
  RAW --> RNA["Road Network Agent"]
  RNA --> GEO["Processed GeoJSON Layers"]
  GEO --> SBA["Scene Builder Agent"]
  SBA --> BLEND["Blender Scene"]
  GEO --> SPA["Scenario Planner Agent"]
  SPA --> SLA["Simulation Logic Agent"]
  AMA["Asset Management Agent"] --> USD["USD-Ready Asset Hierarchy"]
  BLEND --> USD
  SLA --> SIM["Simulation Config Files"]
  USD --> DOC["Documentation Agent"]
  SIM --> DOC
```

## Agent Responsibilities

| Agent | Main Responsibility | Output |
|---|---|---|
| Spatial Data Agent | OSM acquisition, CRS normalization, geometry export | raw and processed spatial files |
| Road Network Agent | road classification, lane placeholders, route candidates | enriched road network |
| Scene Builder Agent | Blender scene generation | `.blend` scene and preview assets |
| Asset Management Agent | asset taxonomy, metadata, USD folders | inventory and USD-ready hierarchy |
| Scenario Planner Agent | smart mobility scenarios | scenario YAML |
| Simulation Logic Agent | route, spawn, rule, signal, sensor configs | simulation JSON |
| Documentation Agent | portfolio and technical explanation | Markdown docs |

## Design Principles

- Every generated object should have a role, source, and asset class.
- GIS data remains traceable from OSM to processed layer to scene object.
- Scene hierarchy should match simulation semantics, not only visual categories.
- Scenarios should be parameterized as data rather than hardcoded into Blender.
- Proprietary platforms are downstream integration targets, not project blockers.

