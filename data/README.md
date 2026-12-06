# Data sources

Raw inputs are not included. `input_manifest.csv` is the unchanged source manifest exported by the supplied full experiment. It records exact URLs, byte lengths and SHA-256 digests for nine archives (approximately 382 MB in total). The notebook downloads these public source archives or accepts a local directory containing their exact filenames.

- UCI Adult: https://archive.ics.uci.edu/dataset/2/adult — DOI [10.24432/C5XW20](https://doi.org/10.24432/C5XW20).
- U.S. Census Bureau ACS PUMS: https://www.census.gov/programs-surveys/acs/microdata/access.html — 2018 and 2022 1-year person records for CA, TX, FL and NY.
- Folktables: https://github.com/socialfoundations/folktables — the ACSIncome eligibility and label conventions inform the study; the notebook implements its own harmonized predictors.

The manifest is historical provenance, not proof that the upstream files remain unchanged today. `scripts/run_analysis.py` checks the downloaded or locally provided archives against it before execution. If an upstream file changes, obtain the original archive or explicitly document a new experiment; do not overwrite the manifest to hide a mismatch.

The archived row-level audit files contain source-row keys, binary income labels and, for predictions, sex/race categories and model outputs. These keys may be linkable to source records. Review redistribution terms, privacy and institutional requirements before making these files public. They are included here to preserve the supplied results, not as a determination that public redistribution is appropriate.
