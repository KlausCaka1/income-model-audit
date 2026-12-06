"""Run original notebook code with verified historical input archives."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import urllib.request

ROOT = Path(__file__).resolve().parents[1]

def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--profile", choices=("smoke", "full"), default="full")
    p.add_argument("--input-dir", type=Path)
    p.add_argument("--work-dir", type=Path, default=ROOT / "runs")
    p.add_argument("--offline", action="store_true", help="Require all inputs locally")
    args = p.parse_args()
    work = args.work_dir.resolve()
    inputs = (args.input_dir or work / "verified_inputs").resolve()
    out = work / f"Income_Model_Audit_{args.profile}"
    if out.exists():
        p.error(f"Output already exists: {out}. Choose a fresh --work-dir.")
    inputs.mkdir(parents=True, exist_ok=True)
    with (ROOT / "data/input_manifest.csv").open(newline="") as manifest:
        for row in csv.DictReader(manifest):
            target = inputs / row["file"]
            if not target.is_file():
                if args.offline:
                    p.error(f"Missing offline input: {target}")
                temp = target.with_suffix(".part")
                print(f"Downloading {row['file']}", flush=True)
                try:
                    req = urllib.request.Request(row["url"], headers={"User-Agent": "Mozilla/5.0 (research reproducibility)"})
                    with urllib.request.urlopen(req, timeout=100) as response, temp.open("wb") as stream:
                        shutil.copyfileobj(response, stream)
                    if temp.stat().st_size != int(row["bytes"]) or sha256(temp) != row["sha256"]:
                        raise ValueError(f"Downloaded input differs from archived manifest: {target.name}")
                    temp.replace(target)
                finally:
                    temp.unlink(missing_ok=True)
            if target.stat().st_size != int(row["bytes"]) or sha256(target) != row["sha256"]:
                raise ValueError(f"Input mismatch: {target}; obtain the original archive")
            print(f"Verified {target.name}", flush=True)
    os.environ.update(UMUT_RUN_PROFILE=args.profile, UMUT_INPUT_DIR=str(inputs), UMUT_WORK_DIR=str(work), MPLBACKEND="Agg")
    notebook = json.loads((ROOT / "analysis.ipynb").read_text(encoding="utf-8"))
    namespace = {"__name__": "__main__"}
    for i, cell in enumerate(notebook["cells"]):
        if cell["cell_type"] == "code":
            print(f"Running notebook cell {i}", flush=True)
            exec(compile("".join(cell["source"]), f"analysis.ipynb:cell-{i}", "exec"), namespace)

if __name__ == "__main__":
    main()
