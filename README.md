# HLTH-20104: Lean 4 Mathematical Model Formalization for HLTH-20104: HLTH-20104: Formal Epidemiological & Screening Theory for Preventing Schizophrenia (Lean 4)

[![Verify Lean 4](https://github.com/sntntHb/hlth-20104-preventing-schizophrenia-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20104-preventing-schizophrenia-lean4/actions/workflows/verify-lean4.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25469153.svg)](https://doi.org/10.5281/zenodo.25469153)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20104** (Jordan E. DeVylder, *"Preventing Schizophrenia and Severe Mental Illness: A Grand Challenge for Social Work"*, *Research on Social Work Practice* **26**(4), 449–459, 2015/2016, `doi:10.1177/1049731515622687`).

## Main Formalized Theorems (`PreventingSchizophreniaResolution.lean`)
1. `dup_linear_functional_loss_reduction`: Cutting Duration of Untreated Psychosis ($d_1 \to d_2$) strictly saves $\alpha(d_1 - d_2) > 0$ functional impairment.
2. `chr_low_prevalence_ppv_ceiling`, `chr_ppv_rational_witness`: Exact $\mathrm{PPV} < 1/2$ ceiling for rare CHR screening ($\pi = 1/100, \mathrm{Se} = 4/5, \mathrm{FPR} = 1/10 \implies \mathrm{PPV} < 1/2$).
3. `universal_vs_indicated_risk_shift`: Exact criterion for universal youth prevention vs. indicated CHR prevention.
4. `early_psychosis_prevention_sos_optimum`: Exact SOS optimality for universal prevention vs. early-intervention clinical services.

## Citation

- **Version DOI (v1.0.0):** [10.5281/zenodo.25469153](https://doi.org/10.5281/zenodo.25469153)
- **Concept DOI (all versions):** [10.5281/zenodo.25469152](https://doi.org/10.5281/zenodo.25469152)
- **Zenodo Record:** https://zenodo.org/records/25469153

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
