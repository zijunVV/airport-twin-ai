from dataclasses import dataclass
from pathlib import Path
import json
import yaml


@dataclass
class AssetManagementAgent:
    schema_path: Path = Path("src/config/asset_schema.yaml")
    output_path: Path = Path("outputs/reports/asset_inventory.json")

    def create_inventory(self) -> dict:
        schema = yaml.safe_load(self.schema_path.read_text())
        inventory = {
            name: {
                "usd_layer": spec["usd_layer"],
                "assets": [],
                "metadata_fields": spec["metadata_fields"],
            }
            for name, spec in schema["asset_classes"].items()
        }
        self.output_path.parent.mkdir(parents=True, exist_ok=True)
        self.output_path.write_text(json.dumps(inventory, indent=2))
        return inventory

