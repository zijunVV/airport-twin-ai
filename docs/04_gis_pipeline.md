# 04 GIS Pipeline

## GIS Processing Logic

1. Define HKIA / North Lantau area of interest using a center coordinate and radius.
2. Download drivable OpenStreetMap network using OSMnx.
3. Save raw graph as GraphML for reproducibility.
4. Project graph from `EPSG:4326` to Hong Kong 1980 Grid `EPSG:2326`.
5. Convert graph nodes and edges to GeoDataFrames.
6. Filter road classes relevant to airport access and perimeter movement.
7. Preserve key OSM tags such as `highway`, `lanes`, `bridge`, `tunnel`, `oneway`, and `maxspeed`.
8. Export processed nodes and edges as GeoJSON.
9. Create route candidate layers for shuttle, cargo, taxi, and emergency movement.

## Core Files

- `src/pipelines/download_osm.py`
- `src/pipelines/process_roads.py`
- `src/config/area_config.yaml`

## Cleaning Rules

- Use projected meters for length and width calculations.
- Keep road centerlines as the authoritative network source.
- Estimate missing lane count conservatively.
- Treat bridges and tunnels as attributes first, then later as vertical/visual geometry.
- Avoid claiming official airport geometry when using public OSM data.

## Outputs

| Output | Purpose |
|---|---|
| `data/raw/hkia_drive.graphml` | reproducible raw OSM road graph |
| `data/processed/road_nodes.geojson` | graph nodes and junction points |
| `data/processed/road_edges.geojson` | cleaned road centerlines |
| `data/processed/route_candidates.geojson` | scenario route candidates |

