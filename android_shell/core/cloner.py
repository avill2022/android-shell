import shutil
from pathlib import Path

def clone_project(template: Path, output: Path):
    if output.exists():
        raise Exception("Output folder already exists")

    shutil.copytree(template, output)
