# 05 Scene Generation Pipeline

## Blender Automation Logic

The Blender layer creates a simplified but structured digital twin scene. It should be judged by organization and automation quality, not by cinematic rendering.

## Scene Build Steps

1. Clear existing Blender scene.
2. Create semantic collections:
   - `00_GIS_Reference`
   - `10_Roads`
   - `20_Airport_Blocks`
   - `30_Street_Furniture`
   - `40_Signals`
   - `50_Vegetation`
   - `60_Scenario_Objects`
3. Convert processed road centerlines into road strips or mesh buffers.
4. Add terminal, cargo, and boundary placeholder blocks.
5. Place traffic signals, barriers, bus stops, taxi queue areas, and vegetation placeholders.
6. Assign custom object properties for asset class, source, and scenario role.
7. Save a `.blend` file under `outputs/scene_preview`.

## Geometry Strategy

The prototype uses simplified road strips and massing blocks. This is appropriate for early-stage simulation because the key requirement is repeatable spatial logic. Later versions can add:

- lane-level mesh generation
- curb and sidewalk geometry
- bridge elevation handling
- traffic light orientation
- textured road markings
- authoritative airport CAD/GIS overlays

