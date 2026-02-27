from pathlib import Path

def validate_project(root: Path):
    if not (root / "app").exists():
        raise Exception("Invalid Android structure")

    if not (root / "app" / "src" / "main" / "AndroidManifest.xml").exists():
        raise Exception("Missing AndroidManifest")
