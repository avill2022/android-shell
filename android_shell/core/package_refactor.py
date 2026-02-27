import re
from pathlib import Path
from android_shell.utils.regex_patterns import APPLICATION_ID, NAMESPACE

EXCLUDED = {".gradle", "build", ".idea", ".git"}

def refactor_package(root: Path, new_package: str, gradle_type: str):
    old_package = None

    for file in root.rglob("*"):
        if any(part in EXCLUDED for part in file.parts):
            continue

        if file.suffix in [".kt", ".java", ".gradle", ".kts", ".xml"]:
            content = file.read_text(encoding="utf-8", errors="ignore")

            if not old_package:
                match = re.search(APPLICATION_ID, content)
                if match:
                    old_package = match.group(1)

            if old_package:
                content = content.replace(old_package, new_package)
                file.write_text(content, encoding="utf-8")

    move_package_structure(root, old_package, new_package)
    return old_package


def move_package_structure(root: Path, old_package: str, new_package: str):
    for source_dir in ["java", "kotlin"]:
        base = root / "app" / "src" / "main" / source_dir
        if base.exists():
            old_path = base.joinpath(*old_package.split("."))
            new_path = base.joinpath(*new_package.split("."))

            if old_path.exists():
                new_path.parent.mkdir(parents=True, exist_ok=True)
                old_path.rename(new_path)
