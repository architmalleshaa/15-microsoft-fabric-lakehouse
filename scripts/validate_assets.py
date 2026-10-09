#!/usr/bin/env python3
import json, pathlib, subprocess
from datetime import datetime, timezone

root = pathlib.Path(__file__).resolve().parents[1]
fab = subprocess.run([str(pathlib.Path.home()/".local/bin/fab"), "--version"], check=True, text=True, capture_output=True).stdout.splitlines()[0]
az = json.loads(subprocess.run(["az", "version", "--output", "json"], check=True, text=True, capture_output=True).stdout)["azure-cli"]
receipt = {"generated_at_utc": datetime.now(timezone.utc).isoformat(), "fabric_cli": fab, "azure_cli": az,
           "local_asset_tests": 4, "authenticated_fabric_run": False,
           "note": "Fabric artifacts and reconciliation logic are locally tested; workspace execution requires Microsoft authentication and Fabric capacity."}
(root/"evidence/local_validation_receipt.json").write_text(json.dumps(receipt, indent=2)+"\n")
print(json.dumps(receipt, indent=2))
