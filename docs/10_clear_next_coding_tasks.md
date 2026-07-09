# 10 Clear Next Coding Tasks

## Completed In MVP Pass

1. Installed and verified OSMnx with existing GeoPandas, Shapely, NetworkX, PyProj, Matplotlib, and PyYAML.
2. Downloaded real OSM drive-network data around HKIA / North Lantau.
3. Wrote raw graph output to `data/raw/hkia_drive.graphml`.
4. Processed road nodes and edges into GeoJSON.
5. Added route classification fields for `airport_access`, `cargo_candidate`, `local_access`, and `regional_access`.
6. Generated `data/processed/blender_scene_input.json`.
7. Generated a GIS preview image at `outputs/screenshots/gis_network_preview.png`.
8. Reworked the Blender script to read processed scene input and create flat road meshes, intersection markers, and airport blocks.
9. Added `python3 -m src.pipelines.generate_scene`, which runs Blender when installed and writes OBJ/MTL fallback output otherwise.
10. Updated README run instructions with actual MVP outputs and local verification notes.

## Still Remaining

1. Install Blender on the target Mac and run the real `.blend` plus rendered screenshot path.
2. Add NetworkX shortest-path route extraction for shuttle, cargo, taxi, and emergency corridors.
3. Improve route classification using named HKIA access roads and known logistics corridors.
4. Convert intersection markers into traffic signal, yield, and stop-control placeholders.
5. Add simple vehicle placeholder models for shuttle, taxi, cargo truck, and emergency vehicle.
6. Export Blender collections to `.usda` or `.usd` files where local tooling permits.
7. Add a short screen-recorded demo using the 3-minute script.

## Medium-Term Tasks

1. Integrate SUMO for traffic simulation.
2. Add lane-level network conversion.
3. Add weather visualization profiles.
4. Add scenario replay JSON.
5. Validate road network against authoritative public transport routes if available.
6. Add a dashboard report with scenario metrics.
