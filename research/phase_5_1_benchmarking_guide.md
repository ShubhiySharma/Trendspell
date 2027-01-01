# Phase 5.1 Registry and Population Benchmarking Guide

This component compares existing Phase 1 `viewers.json` exports with externally prepared aggregate category counts. It is offline and read-only. It does not download microdata, compute survey weights from raw rows, change generator behavior, or make a representativeness claim.

## Register a source

Edit [`data_registry.json`](data_registry.json) and append a dataset object to `datasets`. Use a stable unique `dataset_id`. Keep `verification.status` at `partially_verified`, `access_unconfirmed`, or `awaiting_file_verification` until the corresponding fields have actually been checked. List verified and pending fields separately. `synthetic_test_fixture` is a software fixture, not a research dataset.

The CLI rejects a benchmark whose `source_id` is absent from this registry. The registry loader validates required metadata and unique IDs.

## Prepare a benchmark file

Use the JSON structure in [`../examples/population_benchmark_test_fixture.json`](../examples/population_benchmark_test_fixture.json) as a schema example. Its counts are explicitly invented software fixture values, not Indian statistics.

For an authorized real source, create a separate JSON file outside version control (the repository ignores `data/benchmarks/local/`). Prepare category counts from the authorized source using the survey's documented weights/design as appropriate, or transcribe an explicitly published aggregate. Keep the original source unchanged. The file must state:

- a registered `source_id`, collection year, geographic scope and comparison population definition;
- `evidence_class`: `published_aggregate` or `authorised_derived_aggregate`;
- for every dimension: source variable, Phase 1 field, explicit source-to-category mapping, transformation, missing-data treatment and assumptions;
- reference category counts and a denominator whose value exactly equals the category-count sum;
- a denominator label and unit. If missing observations were excluded, put their count in `reference_missing_count` and label the denominator as complete cases. If included, define an explicit missing category and include its count in the denominator.

The comparison target identifier must be `trendspell.phase1.synthetic_viewers.age_18_25.v1` to produce supported comparisons. Use it only when the reference was actually filtered/defined to the target used by that dimension. Otherwise the comparison is reported as unsupported. A common age range alone does not establish that a survey represents Trendspell’s synthetic viewer audience.

## Supported Phase 1 fields

The current `Viewer` model provides `age` and `city_type` among its existing demographic/geographic fields. The benchmark mapping can combine ages into bins or map exact city types. The categories must reflect a real documented definition; city type labels are not automatically Census urban/rural categories.

Phase 1 viewers do not currently have gender, education, employment or household membership/characteristics. A dimension requesting these is reported as unsupported. `monthly_discretionary_budget` is an individual synthetic assumption, not household consumption expenditure; it must not be benchmarked against HCES MPCE as though the concepts were equivalent.

## Run a comparison

From the repository root:

```powershell
python scripts/benchmark_population.py `
  --population data/generated/viewers.json `
  --benchmark examples/population_benchmark_test_fixture.json `
  --output examples/population_benchmark_test_output.json
```

The command uses `research/data_registry.json` by default. `--registry` can point to another validated registry. The output records the source ID/name/status, dataset year, geography, population definition, artifact version/seed/count, synthetic and reference denominators, category proportions, signed and absolute percentage-point differences, relative differences, category gaps and transformation/provenance.

Relative difference is `(synthetic percent - reference percent) / reference percent × 100`. It is null and labelled undefined when the reference category share is zero. Unsupported dimensions remain in the report with a reason and reference denominator.

## Interpretation boundary

This is a descriptive comparison of declared distributions. It does not calculate uncertainty from complex survey design, establish compatible sampling frames, validate behavior, estimate coefficients, or recalibrate synthetic records. A benchmark JSON file must be based on a source actually inspected and permitted for the intended use. The included example output is generated only from synthetic test fixture inputs.
