from dataclasses import dataclass
from pathlib import Path
import yaml


@dataclass
class SpatialDataAgent:
    config_path: Path = Path("src/config/area_config.yaml")

    def load_config(self) -> dict:
        return yaml.safe_load(self.config_path.read_text())

    def describe_task(self) -> str:
        cfg = self.load_config()
        return (
            f"Download OSM drive network for {cfg['area_name']} around "
            f"{cfg['osm']['center_lat']}, {cfg['osm']['center_lon']} "
            f"within {cfg['osm']['dist_meters']} meters."
        )

