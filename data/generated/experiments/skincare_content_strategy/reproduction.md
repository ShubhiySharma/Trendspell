# Reproduction

Run from the repository root after installing the project and test extra:

```powershell
python scripts/run_skincare_content_strategy.py `
  --population-dir data/generated `
  --parameter-set data/generated/experiments/skincare_content_strategy/parameter_set.json `
  --output-dir data/generated/experiments/skincare_content_strategy
```

The script loads the existing creators and viewers, validates their Phase 1 model version, and writes only beneath the experiment output directory. It repeats the run internally and fails if serialized results differ. The parameter file is the existing test-example set from `tests/test_behavioural_engine.py::make_parameters`.
