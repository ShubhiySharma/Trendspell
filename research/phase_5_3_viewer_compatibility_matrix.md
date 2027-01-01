# Phase 5.3 — Viewer compatibility matrix

**Target verified against:** `src/trendspell/models/viewer.py` and `research/population_design.md`.  
**Rating:** Direct = same construct/unit with definitional checks; Contextual = informative but not a Viewer field/target; Incompatible = meaning or unit differs; Unavailable = not measured in reviewed source.

| Viewer attribute | PLFS 2023–24 candidate variable | Census 2011 candidate | CMS:T 2025 candidate | NFHS-5 candidate | Compatibility and handling |
|---|---|---|---|---|---|
| `age` (18–25 integer) | Person `Age`, years | C-13 single-year age | Person `age`, years | Person ages in questionnaire-specific universes | **Direct construct.** Filter person records to ages 18–25, or use exact single-year table categories. Denominator must be persons, not households. PLFS is first choice if approved because it is more current than Census and general-purpose. Published grouped tables are not to be split into invented one-year counts. |
| `state_or_region` (free text) | `State/UT Code`, district code | Geographic area names/codes, varies by table | State/district fields | State/district estimates | **Contextual / partial.** Preserve source’s official state/district geography. A text-normalization crosswalk is needed; source state does not resolve whether Viewer text means city or state. Do not invent city values. |
| `city_type` (`Tier 1`, `Tier 2`, `Tier 3`, `Rural`) | `Sector` rural/urban | Total/rural/urban | `sector` rural/urban | Rural/urban sample/strata | **Incompatible for tiers; partial for Rural only.** No reviewed source defines Trendspell city tiers. Do not map all urban respondents into a tier. Rural-to-Rural may be a one-category descriptive comparison only after the target population/denominator is explicitly aligned. |
| `preferred_language` | No direct preference/understanding measure | Census language/mother-tongue tables in other releases | No direct media-language measure | Interview language is not respondent preference | **Unavailable / incompatible.** Interview language or mother tongue is not preferred creator/content language or understood language list. |
| `understood_languages` | No direct measure | Mother tongue is not multilingual comprehension | No direct measure | No matching audience comprehension measure | **Unavailable.** Do not infer from state or mother tongue. |
| `interests` | No matching free-time interest measure; activity fields are work/labour | No matching content-interest measure | No matching content-interest measure | No matching creator/category interest measure | **Unavailable.** |
| `monthly_discretionary_budget` (individual monthly) | Earnings for defined employment types/statuses | Published work/income tables depending table; not disposable budget | Household usual monthly consumption in household file; not individual budget | Wealth index/household assets are not monthly budget | **Incompatible.** Employment earnings, household expenditure, wealth index, and Viewer discretionary budget are distinct concepts and units. Do not transform them into each other. |
| `price_sensitivity` | No measure | No measure | No measure | No measure | **Unavailable.** |
| `creator_trust` | No measure | No measure | No measure | No measure | **Unavailable.** |
| `ad_tolerance` | No measure | No measure | No measure | No measure | **Unavailable.** |
| `shopping_frequency` | No direct household/individual online purchase frequency construct in reviewed person fields | No measure | Household online purchase occurrence/count is not a person’s general shopping frequency | No compatible repeated personal shopping-frequency measure | **Incompatible / unavailable.** CMS household online purchase items cannot be assigned to an individual Viewer. |
| `product_preferences` | No measure | No measure | No beauty/personal-care preference field | No matching field | **Unavailable.** |
| `purchase_research_habit` | No measure | No measure | ICT skills/online access do not measure product research habit | No matching field | **Unavailable.** |
| `discount_responsiveness` | No measure | No measure | No measure | No measure | **Unavailable.** |
| `content_format_preferences` | No measure | No measure | No creator/content format preference | No matching field | **Unavailable.** |

## Candidate-specific details

| Dataset | Variable / official definition available in reviewed metadata | Unit / denominator | Required transformation | Rating for current Viewer |
|---|---|---|---|---|
| PLFS | `Age`; `Gender`; `General Education Level`; `Sector`; `State/UT Code`; activity/status and earnings; `Sub-sample wise Multiplier` | Person-file records within sampled households; estimates and eligible universe vary by indicator | Use official person record and survey-estimation guidance; exact age filter is 18–25. Preserve source categories. No age-band splitting. | **Best demographic candidate**, with age direct; location partial; no target fields for education/gender/labour/earnings. |
| Census 2011 C-13 | Single-year age returns by sex and total/rural/urban residence | Census population counts at supported geographic levels | Select documented age categories 18–25 and stated geography/sector only. No weights. Use no new geography crosswalk. | **Direct historical age aggregate**; stale for current population context. |
| CMS:T 2025 | `age`, `gender`, `sector`, state/district; recent mobile/internet use, internet ability and frequency, selected ICT skills | Person records for individual items; household file for household items | For a digital access statistic, use person-level exact age and the question’s exact reference period; use the official method/weight. Do not transfer household measures to Viewer. | **Contextual digital eligibility**, but no existing Viewer field for internet access. |
| NFHS-5 | Household and eligible women/men schedules; demographics and selected internet measures | Depends on schedule/indicator; not one universal all-person denominator | Follow each report/table’s eligible universe and weights; do not combine household and individual recodes. | **Contextual only**; restricted data/derivative rights and differing target universe. |
| HCES | Person age/sex/education and household consumption fields | Person or household depending file | Keep household and person data separate; respect official auxiliary-variable restrictions | **No direct benchmark recommended** for this Viewer. |
| TUS 2024 | Person age/sex and activity/time diary codes | Person and person-activity/time-slot records | Aggregate time only with design and person denominator; activity rows are not unique persons | **Contextual time use only**, no content or shopping measure. |

## Mapping rule

No datasets are pooled. Similar labels do not establish the same unit, question, reference period, denominator, sampling frame, or permission. A potential direct age comparison still needs a declared estimand (for example, age distribution among residents aged 18–25) and a target definition that Phase 5.1 can honestly report. It must not be described as a benchmark of Indian Instagram/YouTube beauty-content viewers.
