# Pre-release checklist

- [ ] Confirm author names, order, affiliations and ORCID identifiers; complete `CITATION.cff.example` and rename to `CITATION.cff`.
- [ ] Confirm the manuscript title, journal and review anonymity rules. Do not expose identifying repository metadata to reviewers if double-anonymous review requires otherwise.
- [ ] Select an institution-approved software license; add LICENSE. Code license does not automatically cover upstream data or derived records.
- [ ] Confirm permission to redistribute all derived data. In particular review `results/reproducibility/held_out_predictions.csv.gz` and `split_membership.csv.gz`: source-row keys and labels can be linked to public microdata. If necessary, keep these files private and regenerate the public manifest, documentation and verification expectations before release.
- [ ] Verify archived assets with `python scripts/verify_artifacts.py`.
- [ ] Run the smoke profile and then the full profile using verified official inputs and the recorded Python environment. Compare numerical tables and metadata; investigate discrepancies. Smoke outputs are not manuscript evidence.
- [ ] Confirm all manuscript numbers and interpretations against the archived outputs. Avoid causal or deployment fairness claims, and avoid treating the 0.01 AUC margin as a universal standard.
- [ ] Make a GitHub release only after checking Zenodo integration and public release permissions. Archive version `v1.0.0` and record the actual DOI in the README and citation metadata.
- [ ] Insert the final repository URL and DOI in the manuscript; confirm journal requirements.

No author identity, license, DOI, review approval or independent replication is asserted by this package.
