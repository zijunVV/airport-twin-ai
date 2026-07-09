from dataclasses import dataclass
from pathlib import Path


@dataclass
class SceneBuilderAgent:
    blender_script: Path = Path("src/blender/build_hkia_scene.py")

    def build_command(self) -> str:
        return f"blender --background --python {self.blender_script}"

    def collections(self) -> list[str]:
        return [
            "00_GIS_Reference",
            "10_Roads",
            "20_Airport_Blocks",
            "30_Street_Furniture",
            "40_Signals",
            "50_Vegetation",
            "60_Scenario_Objects",
        ]

