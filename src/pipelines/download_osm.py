from pathlib import Path
import yaml


def main() -> None:
    import osmnx as ox

    cfg = yaml.safe_load(Path("src/config/area_config.yaml").read_text())
    lat = cfg["osm"]["center_lat"]
    lon = cfg["osm"]["center_lon"]
    dist = cfg["osm"]["dist_meters"]
    network_type = cfg["osm"]["network_type"]
    out = Path(cfg["outputs"]["raw_graphml"])
    out.parent.mkdir(parents=True, exist_ok=True)

    ox.settings.use_cache = True
    ox.settings.log_console = True

    print(
        f"Downloading {network_type} OSM network around "
        f"{cfg['area_name']} ({lat}, {lon}), radius {dist} m"
    )
    graph = ox.graph_from_point((lat, lon), dist=dist, network_type=network_type, simplify=True)
    ox.save_graphml(graph, out)
    print(f"Saved OSM graph to {out}")
    print(f"Nodes: {len(graph.nodes):,}")
    print(f"Edges: {len(graph.edges):,}")


if __name__ == "__main__":
    main()
