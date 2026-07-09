from dataclasses import dataclass
from pathlib import Path
import yaml


@dataclass
class ScenarioPlannerAgent:
    config_path: Path = Path("src/config/scenario_config.yaml")

    def load_scenarios(self) -> dict:
        return yaml.safe_load(self.config_path.read_text())["scenarios"]

    def scenario_ids(self) -> list[str]:
        return list(self.load_scenarios().keys())

