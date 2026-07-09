# Contributing

AirportTwin AI is a portfolio-oriented open-source proof of concept. Contributions should keep the project practical, reproducible, and honest about its current scope.

## Project Principles

- Prefer real spatial data and reproducible pipelines over hand-authored demo artifacts.
- Keep macOS compatibility.
- Do not introduce proprietary runtime dependencies for the core MVP.
- Treat Omniverse, ROS, SUMO, and CARLA as integration targets unless a working integration is actually implemented.
- Document limitations clearly.

## Development Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m src.pipelines.check_environment
```

Optional Blender install on macOS:

```bash
brew install --cask blender
```

## Verification Commands

Before opening a pull request, run:

```bash
PYTHONPYCACHEPREFIX=.pycache python3 -m py_compile src/pipelines/*.py src/agents/*.py
python3 -m src.pipelines.check_environment
python3 -m src.pipelines.export_usd
python3 -m src.pipelines.export_assets
```

If network access is available and OSMnx dependencies are installed, also run:

```bash
python3 -m src.pipelines.download_osm
python3 -m src.pipelines.process_roads
python3 -m src.pipelines.generate_scene
```

## Contribution Areas

Good contributions:

- Improve documentation clarity.
- Improve error handling around GIS and Blender dependencies.
- Add tests for pure Python transformation logic.
- Improve road classification in a transparent, configurable way.
- Improve USD metadata without claiming unsupported Omniverse features.

Avoid:

- Adding visual detail that cannot be regenerated.
- Claiming authoritative airport accuracy from public OSM data.
- Adding platform-specific requirements that break the macOS MVP.
- Committing private datasets or credentials.

## Pull Request Checklist

- The README remains technically accurate.
- Generated outputs are either reproducible or clearly documented.
- New dependencies are added to `requirements.txt`.
- Any new scenario, asset, or USD behavior is documented.
- Limitations are updated if the project scope changes.

