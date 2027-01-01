# Phase 5.2 — HCES to Phase 1 variable mapping

**Status:** Candidate mapping only; no unit-level observations processed.  
**Target model:** `src/trendspell/models/viewer.py` (`Viewer`).

| HCES field / concept | HCES unit and meaning | Possible Viewer field | Mapping decision | Limits / required evidence |
|---|---|---|---|---|
| `Age` (Person Level 02) | Person age in years | `age` | **Not a population-margin mapping.** Could be used to filter a separately justified HCES consumption estimate to an age range, subject to the official auxiliary-variable warning. | Viewer is synthetically defined as 18–25. HCES person records are not synthetic platform viewers. MoSPI cautions against using auxiliary demographic variables to estimate population proportions. Verify codes and missing conventions from layout. |
| `Gender` | Person-level category | None | No target field; do not add a field in this phase. | Viewer has no gender. Official report cautions against using the auxiliary variable to estimate population shares. Categories not confirmed from public dictionary display. |
| `Education_Level` | Person-level highest educational attainment code | None | No target field. | Viewer has no education field. Auxiliary demographic field; not a basis for population education proportions. Code labels and special values need the layout. |
| `Sector` | Survey rural/urban sector | `city_type` | **Incompatible.** No mapping. | Rural/urban does not identify Tier 1/2/3 city class. Do not equate urban with any tier. |
| `State` | Survey state code/field | `state_or_region` | **Potential only after explicit normalization**, not currently mapped. | Viewer field is free text that may contain state or city. Verify code table, geographic scope, and exact label policy. State is not a city classification. |
| State/UT MPCE (published household consumption indicator) | Household per-capita monthly consumption measure, with survey estimator | `monthly_discretionary_budget` | **Incompatible.** | MPCE is a household consumption statistic, not the synthetic individual’s discretionary monthly budget or income. Do not convert or relabel it as such. Respect MoSPI’s below-state/UT caution. |
| `MONTHLY_CONSUMPTION_EXP` (Level 15) | Household’s usual monthly consumption expenditure, rupees | `monthly_discretionary_budget` | **Incompatible.** | Household total, not individual budget. Row/visit structure and invalid values also need resolution before any permitted analysis. |
| `HH_Size_FDQ` / `HOUSEHOLD_SIZE` | Household member count | None | No target field. | Viewer represents an individual and has no household membership/size. Resolve which file/visit field is authoritative before any household analysis. |
| Household economic-activity indicators / maximum-income activity | Household-level indicators or activity source | None | No target field; not individual employment. | Do not infer a Viewer job or income attribute from a household proxy. Exact variable labels/codes and reference period need layout review. |
| `ONLINE_EXPENDITURE` | Household online purchase/payment expenditure in last 30 days | None | **Not a direct shopping behavior benchmark.** | Official report describes auxiliary online items as internal consistency/validation fields, not indicators to estimate. No Viewer online spending field exists. |
| Interest, preferred language, creator trust, ad tolerance, platform/content preferences, shopping frequency, purchase research, discount response | No equivalent identified in the reviewed HCES dictionaries | Corresponding Viewer fields | No mapping. | HCES is not a creator/social-media audience survey; no proxy should be invented. |

## Population and comparator compatibility

The Phase 1 population is a synthetic set of viewers aged 18–25 with assumed characteristics. HCES samples households and persons under its own survey design and definitions. There is no demonstrated population-definition equivalence between the two. The Phase 5.1 comparator accepts externally prepared aggregate category counts but its target identity is the Phase 1 synthetic viewer population. Its ability to read aggregate JSON does not make an HCES household/person margin compatible.

No HCES field is approved as a direct calibration margin for the current Viewer schema. An explicitly labeled contextual comparison could be considered later only if its estimand, denominator, use terms, and reporting contract are defined and accepted; no such mode is implemented here. The mapping supports a **no-go for direct HCES-to-Viewer calibration** at this stage.
