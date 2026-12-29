# `F-04` — CO₂/H₂S Pipeline Internal Corrosion Prediction & Inhibitor Dosing Simulator

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Materials & Corrosion | **Tier:** Intermediate | **Priority Score:** 8.02/10 (Rank #39)  
> **Contribution Class:** `Standard Implementation` | **Data Provenance:** `published_empirical_standards`

## Engineering Problem
Wet natural-gas, biogas-upgrading, and CO₂-transport pipelines suffer catastrophic sweet (CO₂ carbonic acid) and sour (H₂S) internal corrosion, risking leaks and ruptures.

## Scope & Implementation Summary
De Waard-Milliams CO2 sweet-corrosion rate estimator (pH/T/f_CO2 dependent), H2S sour-risk screening, and ASME B31G remaining-strength pressure & remaining-life calculator.

## Mathematical Model & Governing Equations
- De Waard-Milliams (1995): $\log_{10} V_{cor} = 5.8 - \frac{1710}{T(K)} + 0.67 \log_{10}(f_{CO_2})$
- ASME B31G Folias factor (short flaw): $M = \sqrt{1 + 0.8 \frac{L^2}{D t}}$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/pipeline-corrosion-simulator.git
cd pipeline-corrosion-simulator
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m pipe_corr.cli --out-dir results
```

## Repository Layout
```text
pipeline-corrosion-simulator/
├── src/pipe_corr/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- de Waard, C., Lotz, U., & Milliams, D. E. (1991). *Corrosion*, 47(12), 976-985.
- ASME B31G-2023: Manual for Determining the Remaining Strength of Corroded Pipelines.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/pipeline-corrosion-simulator`.
