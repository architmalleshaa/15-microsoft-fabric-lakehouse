#!/usr/bin/env python3
from pathlib import Path
root = Path(__file__).resolve().parents[1]
source = (root / "notebooks/ingest_retail.py").read_text()
(root / "fabric_items/IngestRetail.Notebook/notebook-content.py").write_text(source)
print("Prepared Fabric item sources without embedding credentials.")
