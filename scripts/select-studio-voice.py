"""Persist the owner's chosen voice, including the exact auditioned settings."""
import argparse
import hashlib
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "campaigns/V01/audio/ai-v01/voices.json"
PROFILE = ROOT / "brand/voice/active.json"


def select(catalog_path, choice, approval, destination):
    if not approval.strip():
        raise ValueError("Supply the owner's voice-selection message.")
    data = catalog_path.read_bytes()
    catalog = json.loads(data)
    preset = catalog["voices"][choice]
    selection = {
        **preset,
        "choice": choice,
        "engine": catalog["engine"],
        "model_revision": catalog["model_revision"],
        "pronunciation_overrides": catalog["pronunciation_overrides"],
        "catalog_sha256": hashlib.sha256(data).hexdigest(),
        "license_provenance": "docs/VOICE_RIGHTS.md",
        "approval_message": approval,
        "approval_utc": datetime.now(timezone.utc).isoformat(),
    }
    if destination.is_file():
        current = json.loads(destination.read_text())
        if all(current.get(key) == value for key, value in selection.items() if key != "approval_utc"):
            return
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=destination.parent, delete=False) as f:
        json.dump(selection, f, ensure_ascii=False, indent=2)
        f.write("\n")
        temporary = f.name
    os.replace(temporary, destination)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("choice", choices=["A", "B", "C"])
    parser.add_argument("--approval", required=True, help="Exact owner selection message")
    args = parser.parse_args()
    select(CATALOG, args.choice, args.approval, PROFILE)
    print(f"Saved voice {args.choice} in {PROFILE}")
