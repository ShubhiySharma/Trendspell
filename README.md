# Trendspell

Trendspell is an India-focused research and simulation project for synthetic creators, viewers, and creator-content experiments. The repository combines implemented simulation software with research planning and evidence audits. It is an engineering and research prototype, not a nationally representative population model or an empirically validated predictor of real-world behavior.

## Project status

- **Phase 1 — Population Engine:** implemented. Generates reproducible synthetic viewer and creator records and creator-viewer affinity values. These records are generated examples, not a representative sample of Indian people or creators.
- **Phase 2 — Audience Behaviour Engine:** implemented. Applies provisional model parameters to simulate individual behavioral stages and outcomes. The equations and parameters are not empirically calibrated.
- **Phase 3 — Experiment Engine:** implemented. Runs reproducible comparisons over synthetic viewers and content variants. Results describe model behavior under the specified inputs; they do not establish real-world causal effects, purchase outcomes, or predictive accuracy.
- **Phase 4 — Behavioural Calibration Preparation:** research and protocol preparation only. No participant recruitment, cognitive interviews, pilot, or main study has been completed. Institutional, consent, external-review, measurement, and technical gates remain.
- **Phase 5 — Evidence and Data Foundation:** includes a Phase 5.1 aggregate-benchmarking interface and research on compatible public evidence and access limits. Later phases are audits and designs; restricted source data have not been added to this repository.
- **Phase 6.1–6.4 — Behavioural Evidence and Dataset Audits:** documents evidence limits, an exploratory numeric-code association, and unresolved source measurement and sampling details. The original Phase 6.3 JSON/CSV outputs are withheld pending data-use and participant-consent review; a separate neutral-source-label aggregate JSON derivative is included with its limitations. The original Zenodo files are not included.

There is no claim of empirical calibration, real-world predictive accuracy, completed participant research, or nationally representative simulation.

## Setup

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
```

## Generate a synthetic Phase 1 population

```powershell
python scripts/generate_population.py
python scripts/generate_population.py --creators 20 --viewers 200 --seed 42
```

The simulator, experiment runner, and benchmarking interface are under `src/trendspell/`. See `research/phase_2_behavioural_model.md`, `research/phase_3_experiment_engine.md`, and `research/phase_5_1_benchmarking_guide.md` for the relevant contracts and usage context. The saved skincare experiment is synthetic and uses a provisional example parameter set.

## Research and data availability

Research documents preserve historical audits, including work that used source files available locally at the time. Their references to local source paths do not mean those files are part of the public repository. The original Zenodo source dataset is excluded. Some derived Phase 6.3 outputs are also withheld while data-use and participant-consent questions remain unresolved. See [the publication data-access note](research/publication_safe/data_access_publication_note.md) for details.

## Tests

```powershell
python -m pytest
```

The test suite checks the implemented software with synthetic fixtures. Passing tests do not establish empirical validity or real-world predictive performance.
