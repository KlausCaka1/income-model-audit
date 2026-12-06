"""Verify shipped archive hashes, asset index and prediction/split consistency."""
import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def require(condition, message):
    if not condition:
        raise ValueError(message)

def main():
    manifest = json.loads((ROOT / "docs/artifact_sha256.json").read_text())
    for name, digest in manifest.items():
        with (ROOT / name).open("rb") as f:
            require(hashlib.file_digest(f, "sha256").hexdigest() == digest, f"Hash mismatch: {name}")
    print(f"Verified {len(manifest)} archived files and source snapshots")
    notebook = json.loads((ROOT / "analysis.ipynb").read_text())
    for i, cell in enumerate(notebook["cells"]):
        if cell["cell_type"] == "code":
            compile("".join(cell["source"]), f"analysis.ipynb:cell-{i}", "exec")
    results = ROOT / "results"
    with (results / "manuscript_asset_index.csv").open(newline="") as f:
        assets = list(csv.DictReader(f))
    require(len(assets) == 12 and len({r['filename'] for r in assets}) == 12, "Expected 12 unique assets")
    for row in assets:
        require(len(list(results.rglob(row['filename']))) == 1, f"Missing or duplicate asset: {row['filename']}")
    repro = results / "reproducibility"
    expected = {"ACS within-source": 7969, "ACS geographic": 40000, "ACS temporal": 40000, "ACS joint": 40000, "Adult official": 16281}
    splits = {}
    with gzip.open(repro / "split_membership.csv.gz", "rt", newline="") as f:
        for r in csv.DictReader(f):
            require(r['uid'] not in splits, "Duplicate split UID")
            splits[r['uid']] = (r['source'], r['y'], r['benchmark'], r['partition'])
    predictions = set()
    counts = Counter()
    with gzip.open(repro / "held_out_predictions.csv.gz", "rt", newline="") as f:
        for r in csv.DictReader(f):
            uid = r['uid']
            require(uid not in predictions, "Duplicate prediction UID")
            require(splits.get(uid) == (r['source'], r['y'], r['benchmark'], r['domain']), f"Split mismatch: {uid}")
            predictions.add(uid)
            counts[r['domain']] += 1
    require(counts == expected, f"Unexpected holdout counts: {counts}")
    require(predictions == {uid for uid, fields in splits.items() if fields[-1] in expected}, "Holdout coverage mismatch")
    print(f"Verified 12 manuscript assets, {len(splits):,} split rows and {len(predictions):,} held-out predictions.")
    print("Integrity checks passed; this is not an independent training rerun.")

if __name__ == "__main__":
    main()
