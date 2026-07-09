# 06 USD Asset Pipeline

## USD-Ready Asset Hierarchy

```text
usd/
  stages/
    hkia_airport_twin_stage.usda
  layers/
    roads.usda
    buildings.usda
    vehicles.usda
    street_furniture.usda
    signals.usda
    vegetation.usda
    scenario_objects.usda
  assets/
    roads/
    buildings/
    vehicles/
    street_furniture/
    signals/
    vegetation/
```

## Layering Concept

```mermaid
flowchart TD
  STAGE["hkia_airport_twin_stage.usda"] --> ROADS["roads.usda"]
  STAGE --> BUILDINGS["buildings.usda"]
  STAGE --> SIGNALS["signals.usda"]
  STAGE --> FURNITURE["street_furniture.usda"]
  STAGE --> VEG["vegetation.usda"]
  STAGE --> SCENARIO["scenario_objects.usda"]
```

## Current MVP Stage

The current MVP writes an inspectable USD ASCII stage:

```bash
python3 -m src.pipelines.export_usd
```

Output:

```text
usd/stages/hkia_airport_twin_stage.usda
outputs/reports/usd_export_manifest.json
```

Stage hierarchy:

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

Each major prim includes metadata for asset category, source, scenario relevance, and future Omniverse compatibility.

## Asset Naming Convention

```text
<class>_<location-or-route>_<type>_<version>
```

Examples:

- `road_hkia_perimeter_major_access_v001`
- `signal_terminal_access_fixed_cycle_v001`
- `vehicle_staff_shuttle_autonomous_v001`
- `scenario_emergency_priority_route_v001`

## Metadata Discipline

Every asset class has explicit metadata fields in `src/config/asset_schema.yaml`. This is important because simulation-ready assets need traceability, not only visual appearance.
