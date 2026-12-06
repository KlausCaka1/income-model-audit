# Archived full-profile outputs

All files from the original results ZIP are preserved byte-for-byte, with their original internal layout. Start with [manuscript_asset_index.csv](manuscript_asset_index.csv), [README.txt](README.txt) and [run metadata](reproducibility/run_metadata.json).

- `main_figures/`, `main_tables/`: six principal manuscript assets.
- `supplementary_figures/`, `supplementary_tables/`: six supplementary assets.
- `reproducibility/`: input provenance, tuning, model locks, domain and subgroup metrics, calibration, paired AUC contrasts, exploratory importance, split membership and held-out predictions.

These are supplied results, not results from an independent rerun. `scripts/verify_artifacts.py` verifies packaged file integrity and audit consistency. New runs write outside this directory. Review the row-level files before public release (see [pre-release checklist](../docs/PRE_RELEASE.md)).
