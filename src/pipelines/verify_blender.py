import json
from pathlib import Path
import shutil
import subprocess


ROOT = Path(__file__).resolve().parents[2]
BLENDER_SCRIPT = ROOT / "src/blender/build_hkia_scene.py"
BLEND_OUT = ROOT / "outputs/scene_preview/hkia_digital_twin_mvp.blend"
SCREENSHOT_OUT = ROOT / "outputs/screenshots/blender_scene_preview.png"
MANIFEST_OUT = ROOT / "outputs/reports/blender_verification.json"


def find_blender() -> str:
    blender = shutil.which("blender")
    if blender:
        return blender
    app_binary = Path("/Applications/Blender.app/Contents/MacOS/Blender")
    if app_binary.exists():
        return str(app_binary)
    return ""


def main() -> None:
    blender = find_blender()
    manifest = {
        "blender_found": bool(blender),
        "blender_path": blender or None,
        "script": str(BLENDER_SCRIPT),
        "expected_blend": str(BLEND_OUT),
        "expected_screenshot": str(SCREENSHOT_OUT),
        "status": "not_run",
        "notes": [],
    }

    if not blender:
        manifest["status"] = "missing_blender"
        manifest["notes"].append("Install Blender with: brew install --cask blender")
    else:
        subprocess.run([blender, "--background", "--python", str(BLENDER_SCRIPT)], cwd=ROOT, check=True)
        manifest["status"] = "completed"
        manifest["blend_exists"] = BLEND_OUT.exists()
        manifest["screenshot_exists"] = SCREENSHOT_OUT.exists()

    MANIFEST_OUT.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_OUT.write_text(json.dumps(manifest, indent=2))
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()

