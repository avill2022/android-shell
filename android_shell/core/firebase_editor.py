import json
from pathlib import Path

def update_firebase(root: Path, new_package: str):
    firebase_file = root / "app" / "google-services.json"

    if not firebase_file.exists():
        return

    data = json.loads(firebase_file.read_text())

    for client in data.get("client", []):
        client["client_info"]["android_client_info"]["package_name"] = new_package

    firebase_file.write_text(json.dumps(data, indent=2))
