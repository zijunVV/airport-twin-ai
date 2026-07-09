# AirportTwin AI Technical Report Draft

## Executive Summary

AirportTwin AI is a proof-of-concept digital twin generation pipeline for Hong Kong International Airport perimeter roads and the North Lantau airport access area. The system uses public OpenStreetMap data, Python GIS processing, Blender automation, and USD-ready asset organization to demonstrate how smart mobility scenarios can be prepared for future simulation.

The prototype is designed for interview discussion with HKPC. It shows digital twin system thinking, GIS-to-3D automation, simulation scenario planning, and asset management discipline without depending on proprietary tools.

## Problem Statement

Smart mobility projects often need a bridge between real-world spatial data and simulation environments. Manual 3D modeling alone is slow, difficult to update, and weakly connected to transport network logic. AirportTwin AI addresses this by treating the digital twin as a data pipeline:

```text
public spatial data -> cleaned road network -> structured 3D scene -> asset hierarchy -> simulation scenario configuration
```

## Technical Approach

### GIS Layer

The Spatial Data Agent downloads a drivable road network around HKIA using OSMnx. The network is saved as GraphML, projected into Hong Kong 1980 Grid, filtered by road classes, and exported as GeoJSON.

### Road Network Layer

The Road Network Agent classifies roads into major access, local connector, and service/internal categories. It estimates lane-level placeholders and calculates mesh width fields that can drive later 3D generation.

### Scene Layer

The Scene Builder Agent uses Blender Python to create a simplified airport digital twin scene. It organizes roads, airport blocks, street furniture, signals, vegetation, and scenario objects into semantic collections.

### Asset Layer

The Asset Management Agent defines asset classes and metadata requirements. The output structure is prepared for USD layering so future simulation platforms can consume modular scene components.

### Scenario Layer

The Scenario Planner Agent defines three smart mobility scenarios:

- autonomous staff shuttle during weekday morning peak
- cargo vehicle congestion near logistics access roads
- heavy rain with reduced visibility and emergency vehicle priority routing

### Simulation Logic Layer

The Simulation Logic Agent exports route, spawn, traffic rule, signal timing, and sensor placeholder configuration. This creates a bridge toward SUMO, CARLA, Omniverse, or a custom simulation runtime.

## Key Engineering Decisions

- Use open-source tools so the project remains reproducible on macOS.
- Keep OSM data separate from processed data for traceability.
- Use Hong Kong projected coordinates for metric geometry operations.
- Use semantic scene collections that align with simulation roles.
- Treat USD as the future interchange structure, even before full USD export is implemented.
- Document limitations clearly to maintain credibility.

## Limitations

This prototype does not use authoritative airport GIS, live traffic feeds, or certified simulation data. Lane counts, signals, and asset placements are placeholders where public data is incomplete. The Blender scene is simplified and intended to prove workflow, not visual realism.

## Future Work

- Add NetworkX route candidate generation.
- Add lane-level road mesh generation.
- Integrate SUMO for traffic behavior.
- Export validated USD layers.
- Add weather and visibility rendering profiles.
- Connect authoritative HKIA or transport datasets where permitted.
- Build a scenario metrics dashboard.

## Conclusion

AirportTwin AI demonstrates that a digital twin project can start from real spatial data and grow into simulation-ready infrastructure through disciplined automation. It is a strong portfolio project because it connects GIS, 3D scene generation, asset management, AI agent orchestration, and smart mobility scenario design.

