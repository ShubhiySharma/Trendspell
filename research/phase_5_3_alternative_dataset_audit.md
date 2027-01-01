# Phase 5.3 — alternative Indian population dataset audit

**Review date:** 31 December 2026  
**Disposition:** Public documentation and catalog metadata reviewed; no unit-level data downloaded or processed.

## Purpose and evidence labels

This audit checks whether an Indian source can support evidence about the fields that actually exist in Trendspell’s Phase 1 `Viewer`. It does not select a source for behavioral estimation, modify the population, or imply that the synthetic audience is nationally representative.

- **Verified/public:** confirmed in an official report, catalog, or public table listing.
- **Catalog-documented:** variable or design is described in official catalog metadata; detailed codes or estimator may still require the technical attachment.
- **Access route visible, permission pending:** an official request/login route exists, but this project has not obtained access or permission.
- **Unverified:** exact codes, use scope, or file behavior require the actual release documentation or an authorized file.

## Architecture inspected

The implementation is `src/trendspell/models/viewer.py`; the nearby Phase 1 design description is `research/population_design.md` (there is no file named `phase_1_population_design.md`). The model contains these exact fields:

| Viewer field | Implemented representation |
|---|---|
| `viewer_id` | Synthetic identifier, not a population characteristic |
| `age` | Integer constrained to 18–25 |
| `state_or_region` | Required free text; state and city identity are not separately represented |
| `city_type` | `Tier 1`, `Tier 2`, `Tier 3`, or `Rural` |
| `preferred_language` | One value from the model’s 11-language literal set |
| `understood_languages` | Non-empty unique list from that same set, including preferred language |
| `interests` | Non-empty unique list of free-text strings |
| `monthly_discretionary_budget` | Non-negative synthetic individual monthly amount |
| `price_sensitivity`, `creator_trust`, `ad_tolerance`, `discount_responsiveness` | Synthetic continuous values from 0 to 1 |
| `shopping_frequency` | `Rare`, `Monthly`, `Weekly`, or `Frequent` |
| `product_preferences` | Non-empty unique list of free-text strings |
| `purchase_research_habit` | `Low`, `Medium`, or `High` |
| `content_format_preferences` | Non-empty unique list from `Reels`, `Short videos`, `Long-form video`, `Stories`, `Posts` |

The model has **no gender, education, employment, household-size, household-membership, exact city, internet-use, social-platform-use, or observed-income field**. Creator and behavior-model fields are outside the Viewer scope of this audit. Phase 1’s category distributions are configured engineering assumptions, as stated in the design document.

The Phase 5.1 comparator reads Viewer artifacts and separately prepared aggregate counts. It mechanically supports only the declared Phase 1 target ID and existing model fields. It does not verify that a survey population is the same population as the synthetic target, calculate survey weights, or create compatibility from a shared label. Unsupported fields/target definitions remain unsupported.

## Sources investigated

### PLFS 2023–24 — strongest first candidate for person-level age structure

**Release:** Periodic Labour Force Survey, July 2023–June 2024, catalog ID `DDI-IND-CSO-PLFS-2023-24`. MoSPI/NSSO’s annual release provides rural and urban estimates. The person file `perv1` is cataloged with 418,159 records and 139 variables. Its dictionary lists person serial, gender, age, education, state/UT, district, sector, employment/status codes, earnings fields, and `mult_perv1` (“Sub-sample wise Multiplier”). These catalog counts describe sample records, not population totals. [Official catalog](https://microdata.gov.in/NADA/index.php/catalog/213) · [person-file dictionary](https://microdata.gov.in/NADA/index.php/catalog/213/data-dictionary/F4) · [annual report](https://mospi.gov.in/sites/default/files/publication_reports/AnnualReport_PLFS2023-24L2.pdf).

The survey uses rural and urban household samples and an urban rotational panel with revisits. The annual report describes annual estimates for rural and urban areas, status definitions, sample design, and an estimation-procedure appendix. The full estimator must be read from the release documentation before any aggregate calculation; the presence of a multiplier field alone is not enough. PLFS supports exact age filtering in principle because `Age` is a person field, but the official report’s labour-force indicators commonly use age 15+ and their denominator must not be confused with an all-person 18–25 denominator.

Published annual reports and aggregate tables are publicly available. The unit-level page explicitly requires login or registration for a free portal account. MoSPI’s current GSDD FAQ classifies anonymized NSS unit-level records as Category B registered access and requires registration, application, and a Data Access Agreement/Undertaking; non-commercial research is free, while commercial use is priced and includes product/service/report development. Trendspell’s project classification, access approval, and derived-output sharing rights are not established. [PLFS microdata access page](https://microdata.gov.in/NADA/index.php/catalog/213/get-microdata) · [MoSPI GSDD FAQ](https://mospi.gov.in/faq).

**Fit:** best first candidate for an age-defined person population profile and possible future age × rural/urban or state context, if an authorized microdata route is approved. It has no direct current Viewer gender/education/employment field, and earnings are not `monthly_discretionary_budget`. State and rural/urban do not resolve city tiers. It is a population-side source, not a social-media audience sample.

### Census of India 2011 — public historical aggregate benchmark

**Release:** Population Census 2011. The official table C-13 provides single-year age returns by sex and total/rural/urban residence, with India/state/district levels described in the catalog. The public Population Finder/PCA also exposes indicators such as households, population by sex, selected age groups, SC/ST, and work status at available administrative levels. The tables are aggregate geography-by-category counts; no individual respondent records are provided by these tables. [Census tables](https://censusindia.gov.in/census.website/data/census-tables) · [Population Finder](https://www.censusindia.gov.in/census.website/en/data/population-finder) · [C-13 catalog record](https://censusindia.gov.in/nada/index.php/catalog/1436).

This is a census, not a sample survey, so sampling weights are not needed for its published counts. It has strong exact-age and rural/urban concept coverage for a historical benchmark, but is 2011 data and too old to stand alone as a current 2026 audience profile. Tables are publicly listed/downloadable. The exact reuse and redistribution terms for each table were not established in this review; do not infer a license from public visibility. Census 2027 operations have begun, but no Census 2027 population results are available for this audit. [Official Census Division page](https://censusindia.gov.in/census.website/en/node/378) · [Census 2027 gazette notice](https://censusindia.gov.in/nada/index.php/catalog/47084/download/51329/GAZ_NOTIFICATION_10.pdf).

**Fit:** useful for checking a published historical age/geography aggregate and for a method/provenance dry run if terms permit. Census rural/urban is not Tier 1/2/3; mother tongue, where available in other tables, is not preferred or understood media language. It cannot represent current personal platform access.

### CMS: Telecom 2025 — strongest digital-access context source

**Release:** Comprehensive Modular Survey on Telecom, NSS 80th Round, January–March 2025, ID `DDI-IND-MOSPI-NSS-CMST80-2025`. The survey covers India except difficult-to-access villages in Andaman and Nicobar Islands. Its catalog records household and person files; `CMST80PER` has 142,065 person records and 40 variables, including exact age, gender, sector, state/district fields, mobile use/ownership, internet ability and recent use, frequency, and selected ICT skills. It lists a `MULT` field. The survey is two-stage stratified, with FSU and household selection described in the methodology. [Official catalog](https://microdata.gov.in/NADA/index.php/catalog/239) · [person dictionary](https://microdata.gov.in/NADA/index.php/catalog/239/data-dictionary/F2?file_name=CMST80PER) · [methodology/report](https://mospi.gov.in/sites/default/files/publication_reports/CMST_report_m.pdf).

MoSPI’s published report/factsheet gives weighted aggregate results, including a broad 15–29 age band, not the exact 18–25 band needed for a clean age-filtered digital-access estimate. Unit-level records are behind the same MoSPI login/registration and GSDD Category B process described above. Exact category code labels, record-level file format, and project/derived-output permission remain unverified. [Microdata access page](https://microdata.gov.in/NADA/index.php/catalog/239/get-microdata) · [official press release](https://mospi.gov.in/sites/default/files/press_release/Final_press%20release_CMS_T.pdf).

**Fit:** strongest contextual source for whether young people use the internet/mobile and for selected digital skills. “Internet used in the last three months” does not mean Instagram/YouTube user, beauty-content viewer, or influencer exposure. No current Viewer field records internet access, so CMS:T cannot directly benchmark a field in the present model.

### NFHS-5 2019–21 — rich published context, restricted individual files

**Release:** National Family Health Survey 2019–21 (NFHS-5), India/state/UT and many district estimates. It used household, women’s, men’s, and biomarker questionnaires. All women aged 15–49 and men aged 15–54 in selected households were eligible for the sex-specific individual interviews; household information covers usual members and visitors from the previous night. The official page describes a two-stage rural/urban sample and a roughly 610,000-household India sample. [Official NFHS-5 page](https://www.nfhsiips.in/nfhsuser/nfhs5.php).

Published reports and factsheets are publicly viewable. NFHS individual-level files require a login/data request and an intended-use abstract. The official request page states personal, educational, or research use and prohibits commercial gain; its privacy terms also prohibit derivative works without prior written permission and require secure handling/citation. No request or approval has been made. [NFHS data request and terms](https://www.nfhsiips.in/nfhsuser/datarequest.php).

**Fit:** useful published demographic/household and internet-use context for its questionnaire-specific populations, but age universe and household/individual denominators vary by measure. Its health and family survey focus, older collection period, access limits, and derivative-work restriction make it a poor first source for this product’s current Viewer fields.

### HCES 2023–24 — already audited in Phase 5.2

HCES is a recent household consumption survey with person and household files. As recorded in [the Phase 5.2 audit](phase_5_2_mospi_dataset_audit.md), microdata access requires registration, project-specific/derived-output rights are unresolved, auxiliary demographic fields have official restrictions for population-share estimation, and household consumption is not personal discretionary budget. It is not preferred for a person-level age benchmark. [Official HCES catalog](https://microdata.gov.in/NADA/index.php/catalog/237).

### Time Use Survey 2024 — relevant to time allocation, not current Viewer traits

**Release:** Time Use Survey, January–December 2024, ID `DDI-IND-NSO-TUS-2024-24`. Its purpose is to measure participation and time spent in paid/unpaid activities, learning, socializing, leisure, and self-care. It covers India except hard-to-access A&N villages and uses a stratified two-stage household sample. Public report outputs are available; unit files are in the MoSPI catalog access system and require access review. [Official catalog](https://microdata.gov.in/NADA/index.php/catalog/236) · [TUS report](https://www.mospi.gov.in/sites/default/files/publication_reports/TUS_Report_2024_28.03.2025F.pdf).

It may describe time-use context but has no Creator trust, content exposure, platform or shopping-response measure. Socializing/leisure is not an acceptable proxy for social media or influencer engagement.

## What is accessible now

Publicly viewable/downloadable documentation includes MoSPI reports/factsheets and Census 2011 tables. The public evidence reviewed is enough to establish release identity, basic survey design, listed variables, and access paths. It is **not** an authorized, harmonized set of exact 18–25 weighted margins. PLFS/CMS:T/HCES/TUS unit-level pages require a registered login; NFHS files require a data request/approval. No project account, approval, accepted agreement, file, or checksum is available here. Census table reuse permissions also need to be checked before redistribution or repository inclusion.

The most promising permitted-first step is to use published PLFS tables as contextual evidence while explicitly retaining their official age bands and denominator. That does not create an exact 18–25 benchmark unless a published table provides the needed exact age categories. For an exact age filter, PLFS person microdata is the leading candidate only after access and use authorization. CMS:T is the leading candidate for digital-access context, not a Viewer attribute benchmark.
