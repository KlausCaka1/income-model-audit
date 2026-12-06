# Compact Income Classifiers Under Geographic and Temporal Shift

Research code and archived empirical results for a study of predictive utility, subgroup reliability and model compactness under distribution shift. The primary benchmark uses ACS PUMS; UCI Adult provides a separate historical benchmark.

**Status:** Pre-release reproducibility package. The notebook names *International Journal of Data Science and Analytics* as the intended journal. No publication or DOI is claimed.

## Research questions

1. How much predictive utility do compact models retain across locked holdouts?
2. How do subgroup errors and calibration change across holdouts and when sensitive predictors are included?
3. At matched leaf budgets, what fidelity and subgroup behavior do distilled trees retain compared with directly trained trees?

## Experimental design

The primary benchmark samples 20,000 eligible person records per state-year cohort (160,000 total). The outcome is nominal annual personal income above USD 50,000, following the notebook's ACSIncome definition. Development uses household-disjoint fitting, tuning, calibration and operating-threshold splits. Models and operating thresholds are locked using source-only data.

| Domain | States | Year | Held-out rows |
| --- | --- | --- | ---: |
| ACS within-source | CA, TX | 2018 | 7,969 |
| ACS geographic | FL, NY | 2018 | 40,000 |
| ACS temporal | CA, TX | 2022 | 40,000 |
| ACS joint | FL, NY | 2022 | 40,000 |
| Adult official | Official UCI test | — | 16,281 |

Candidate models: logistic, spline additive, pruned tree, histogram boosting and random forest. Direct trees and hard/soft distilled trees are compared at 8, 16 and 32 leaves. Full profile: seed 260619, 500 bootstrap draws, 0.01 AUC comparison margin, primary tree budget 16 leaves.

## Selected archived findings

The selected compact champion is spline additive; the ensemble reference is histogram boosting. Compact-minus-reference ROC-AUC differences and pointwise paired 95% bootstrap intervals are reported below.

| Domain | AUC difference | 95% interval | Within 0.01 margin with interval |
| --- | ---: | --- | --- |
| ACS within-source | -0.00435 | [-0.00664, -0.00205] | Yes |
| ACS geographic | -0.00349 | [-0.00455, -0.00237] | Yes |
| ACS temporal | -0.00492 | [-0.00593, -0.00390] | Yes |
| ACS joint | -0.00360 | [-0.00463, -0.00249] | Yes |
| Adult official | -0.01555 | [-0.01762, -0.01331] | No |

Source: [paired AUC contrasts](results/reproducibility/paired_auc_contrasts.csv). The compact model has lower AUC in all five domains, but its interval meets the study's analytic margin in all four ACS domains, not Adult. This is not a universal equivalence claim.

## Repository structure

```text
analysis.ipynb        Original computational notebook (unchanged)
requirements.txt      Recorded scientific package versions
CITATION.cff.example  Author-completed citation template
data/                 Source manifest and access instructions
results/              Archived full-profile figures, tables and audit files
scripts/              Verified-input runner and artifact checks
docs/                 Pre-release checklist
```

## Reproduce the analysis

Use Python 3.13 (the archived run recorded 3.13.18 on Linux). The five recorded scientific package versions are pinned; the original threadpoolctl version was not recorded. Transitive dependencies and OS are not fully locked.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/verify_artifacts.py
python scripts/run_analysis.py --profile smoke
python scripts/run_analysis.py --profile full
```

The runner downloads nine official source archives, checks SHA-256 and size against the original manifest, and executes the original notebook code cells in order. Downloads are reused. Allow disk space for source archives, expanded data and new results. For offline execution place all nine named archives in a local directory and use `--input-dir /path/to/archives --offline`. The default output root is `runs/`; use `--work-dir` to change it. The runner refuses an existing profile output directory to avoid mixing runs. Select a fresh work directory for a repeat run. The smoke profile checks execution only, not manuscript results.

Alternatively open `analysis.ipynb` in Jupyter or Kaggle (CPU, internet enabled for downloading). The notebook itself records input checksums but does not enforce the historical manifest; use the runner for strict input verification. Environment variables: `UMUT_RUN_PROFILE`, `UMUT_INPUT_DIR`, `UMUT_WORK_DIR`. New results should be compared with the archived numerical outputs, allowing for documented floating-point/platform differences. Byte-identical regenerated PDFs and gzip files are not guaranteed.

## Manuscript assets and audit

Start with [the manuscript asset index](results/manuscript_asset_index.csv). The archive contains all six main and six supplementary assets, plus model locks, full subgroup diagnostics, calibration bins, split IDs and predictions. [Run metadata](results/reproducibility/run_metadata.json) records the settings and software of the supplied experiment.

**Verification status:** the archive CRC, copied-file SHA-256 checksums, notebook code syntax, asset inventory and prediction/split consistency were checked during packaging. The full model training was not independently rerun. Raw input bytes were not supplied and their published checksums have not been independently confirmed.

## Interpretation and responsible use

ACS results are unweighted fixed-cohort benchmarks, not Census population estimates. The constant nominal income threshold means changes may reflect inflation, measurement and cohort shifts. Bootstrap intervals condition on fitted models and observed cohorts; they are pointwise, not simultaneous, and exclude future-state and retraining uncertainty. Subgroup comparisons are descriptive, not causal evidence of discrimination. Teacher agreement is not true-label accuracy or fairness. Model structural complexity is not measured energy consumption or demonstrated human interpretability. This is a research benchmark, not a system intended for individual decisions.

## Data availability and licensing

Official data links and exact archive hashes: [data/README.md](data/README.md). Raw data are not included. Before public release, review the redistribution and privacy implications of row-level derived files, which contain linkable source-row keys and sensitive audit attributes. The software license and author metadata require owner approval. Do not infer a license for upstream data from any future code license.

## Citation

Complete `CITATION.cff.example` with verified authors and archive metadata, then rename it to `CITATION.cff`. Create a versioned release and deposit it with Zenodo once the pre-release checks are complete. Add the DOI only after it has been issued. See [pre-release checklist](docs/PRE_RELEASE.md).
