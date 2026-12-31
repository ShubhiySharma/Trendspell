# TrendSpell — Phase 1

TrendSpell Phase 1 generates a reproducible synthetic population of Indian lifestyle,
beauty, skincare, and personal-care creators and 18–25-year-old viewers.

This is an engineering prototype, not a nationally representative dataset.

## Setup

```powershell
py -3.11 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -e ".[test]"
```

## Generate a population

```powershell
python scripts/generate_population.py
python scripts/generate_population.py --creators 20 --viewers 200 --seed 42
```

## Test

```powershell
python -m pytest
```
