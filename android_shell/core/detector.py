from pathlib import Path

def detect_gradle_type(root: Path):
    if (root / "build.gradle.kts").exists():
        return "kts"
    if (root / "build.gradle").exists():
        return "groovy"
    raise Exception("No Gradle file detected")
