from dataclasses import dataclass
from pathlib import Path
import json
import yaml


@dataclass
class SimulationLogicAgent:
    scenario_config_path: Path = Path("src/config/scenario_config.yaml")
    output_path: Path = Path("outputs/reports/simulation_config.json")

    def export_simulation_config(self) -> dict:
        scenarios = yaml.safe_load(self.scenario_config_path.read_text())["scenarios"]
        config = {
            "coordinate_frame": "EPSG:2326 projected meters",
            "time_step_seconds": 0.1,
            "route_model": "graph_edges_with_named_corridors",
            "vehicle_spawn_model": "edge_based_spawn_points",
            "traffic_rules": ["left_hand_traffic", "speed_limit_from_osm_or_default", "junction_yield_placeholders"],
            "signal_timing": "placeholder_fixed_cycle_profiles",
            "sensor_placeholders": ["front_camera", "lidar_32ch", "gnss_imu", "v2x_receiver"],
            "scenarios": scenarios,
        }
        self.output_path.parent.mkdir(parents=True, exist_ok=True)
        self.output_path.write_text(json.dumps(config, indent=2))
        return config

