# 01 Project Overview

## Project Purpose

AirportTwin AI is a macOS-compatible prototype that shows how public GIS data can be transformed into a modular digital twin environment for smart mobility simulation around Hong Kong International Airport and North Lantau.

The project is intentionally scoped as an R&D proof of concept. It focuses on repeatable data-to-scene automation, asset discipline, scenario definition, and simulation readiness rather than photorealistic 3D art.

## Why HKIA

HKIA is a strong smart mobility testbed because it combines:

- airport perimeter roads
- terminal access circulation
- shuttle and staff mobility
- taxi and private vehicle flows
- logistics and cargo access
- emergency response requirements
- autonomous vehicle trial relevance
- North Lantau smart mobility policy context

## Portfolio Message

This project communicates:

> I can design an AI-assisted digital twin pipeline that turns real-world spatial data into simulation-ready smart mobility environments.

## Development Roadmap

| Phase | Goal | Deliverable |
|---|---|---|
| 1 | GIS acquisition | OSM graph and GeoJSON road layers |
| 2 | Road network processing | Cleaned projected network and route candidates |
| 3 | 3D automation | Blender-generated simplified HKIA scene |
| 4 | Asset management | Asset inventory and USD-ready hierarchy |
| 5 | Scenario generation | Three smart mobility scenarios |
| 6 | Simulation config | Routes, spawn rules, signal placeholders, sensors |
| 7 | Documentation | README, architecture, demo script, public project notes |

## Engineering Constraints

- macOS compatible
- no proprietary dependencies required
- OpenStreetMap data only for the public prototype
- Blender used as open 3D automation platform
- USD treated as a scene organization and interchange target
- NVIDIA Omniverse treated as future integration, not a dependency
