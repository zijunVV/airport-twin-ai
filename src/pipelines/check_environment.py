import importlib.metadata
import shutil
from pathlib import Path


PACKAGES = ["osmnx", "geopandas", "shapely", "networkx", "pyproj", "pandas", "yaml", "matplotlib"]


def _version(package: str) -> str:
    lookup = "pyyaml" if package == "yaml" else package
    try:
        return importlib.metadata.version(lookup)
    except importlib.metadata.PackageNotFoundError:
        return "not installed"


def main() -> None:
    print("AirportTwin AI environment check")
    for package in PACKAGES:
        print(f"- {package}: {_version(package)}")
    blender = shutil.which("blender")
    app_binary = Path("/Applications/Blender.app/Contents/MacOS/Blender")
    if blender:
        print(f"- blender: {blender}")
    elif app_binary.exists():
        print(f"- blender: {app_binary}")
    else:
        print("- blender: not found")


if __name__ == "__main__":
    main()
