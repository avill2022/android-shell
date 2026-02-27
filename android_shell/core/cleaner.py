import shutil
from pathlib import Path

def clean_project(root: Path):
    for folder in [".gradle", "build", ".idea"]:
        p = root / folder
        if p.exists():
            shutil.rmtree(p)
