from src.agents.asset_management_agent import AssetManagementAgent
from src.agents.simulation_logic_agent import SimulationLogicAgent
from src.pipelines.export_usd import export_stage


def main() -> None:
    inventory = AssetManagementAgent().create_inventory()
    sim_config = SimulationLogicAgent().export_simulation_config()
    usd_manifest = export_stage()
    print(f"Exported {len(inventory)} asset classes")
    print(f"Exported {len(sim_config['scenarios'])} simulation scenarios")
    print(f"Exported USD-ready stage to {usd_manifest['stage']}")


if __name__ == "__main__":
    main()
