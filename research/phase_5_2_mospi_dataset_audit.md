# Phase 5.2 — MoSPI HCES 2023–24 dataset audit

**Audit date:** 2026-12-31  
**Disposition:** Public documentation reviewed; unit-level data not accessed or processed.

## Scope and evidence labels

- **Verified / public:** visible in the official public catalog or official publication.
- **Documented / inferred:** supported by official metadata, with the stated inference kept narrow.
- **Unverified:** requires the actual file, complete technical document, or an approved account.
- **Requires registration / approval:** unit-level access and project-specific use permission.

This audit concerns the Household Consumption Expenditure Survey 2023–24 (HCES) as a possible evidence source for Phase 5.2. It does not constitute permission to access or reuse unit-level records.

## Release identity and coverage

The official [MoSPI/NADA catalog record](https://microdata.gov.in/NADA/index.php/catalog/237) identifies the release as `DDI-IND-MOSPI-NSS-HCES23-24`, covering August 2023 through July 2024. The survey collects household consumption expenditure and related information for consumption and living-standard analysis. The catalog describes a multi-stage stratified sample: 14,827 first-stage units (8,684 rural and 6,143 urban), with 18 sampled households per FSU and ten three-month panels. Four questionnaires are used: FDQ, CSQ, DGQ, and HCQ. These are **sample design facts**, not weighted population totals.

The official [HCES factsheet](https://mospi.gov.in/sites/default/files/publication_reports/HCES%20FactSheet%202023-24.pdf) reports 261,953 sampled households (154,357 rural and 107,596 urban). Catalog row counts must not be treated as population counts or as weighted estimates.

## Catalog files and formats

The [data dictionary listing](https://microdata.gov.in/NADA/index.php/catalog/237/data-dictionary) exposes 15 unit-level file entries, including person, household, and expenditure/section files. Catalog-listed counts range from 261,953 to 12,754,437 cases, depending on file. Related public materials listed by the [related-materials page](https://microdata.gov.in/NADA/index.php/catalog/237/related-materials) include the survey methodology and estimation procedure (PDF), questionnaire/readme, file layout (XLSX), state-code table, imputation-rate workbook, volume II, and a rider for users of unit-level data.

The related-materials page identifies formats for these **documentation files**. The delivered format(s) of the HCES unit-level files have not been verified. The catalog’s [microdata access page](https://microdata.gov.in/NADA/index.php/catalog/237/get-microdata) requires login or registration. No microdata or technical attachments were downloaded for this audit, and the complete contents of the rider, layout, and estimation guide have not been inspected.

## Access and permitted use

The public catalog says login is required to access data. MoSPI’s [GSDD FAQ](https://mospi.gov.in/faq) describes anonymized NSS unit-level data as Category B registered access. The revised GSDD was notified on 27 April 2026 and published in the Gazette on 6 May 2026; see the [official Gazette notification](https://mospi.gov.in/uploads/acts_and_policies/acts_and_policies1778231030122_a1a3ee77-e36d-4895-8da5-b294751cbb1a_272304_(1).pdf). The FAQ describes a registration/application and Data Access Agreement/Undertaking process. It distinguishes non-commercial research from commercial use; commercial use is priced and the definition is broad enough that product/service development or reporting derived from data may be relevant. This project’s classification cannot be determined from public metadata alone.

No account was used, no application was made, no agreement was accepted, and no access was granted. Permission for this project’s purpose and permission to publish or share derived aggregates remain **unverified**. Publicly available reports and metadata do not confer unit-level access.

## Survey design and weights

The catalog describes stratification, sampling stages, panel timing, questionnaires, and an expansion/multiplier field in relevant data dictionaries. Person Level 02 and household Level 03 both list `Multiplier`; Level 15 also lists `MULTIPLIER`. Their presence does not establish the correct formula, scaling, record selection, or variance estimator. The official method guide is listed publicly but its relevant details were not confirmed in this audit. Consequently, no multiplier is applied and no weighted result is asserted.

The survey uses repeated visits/questionnaire components and separate person-, household-, and item-level files. Key relationships, visit semantics, duplicate handling, imputation/missing codes, and the correct estimation unit must be established from the complete layout and methodology before processing. In particular, Level 15 has more rows than the household count; those rows must not be summed as if they were unique households without resolving the record structure.

## Variables and official interpretation limits

The [person Level 02 dictionary](https://microdata.gov.in/NADA/index.php/catalog/237/data-dictionary/F2?file_name=LEVEL+-+02+(Section+3)) lists `Age`, `Gender`, `Education_Level`, `Sector`, `State`, and `Multiplier`, among other fields. Displayed “valid” row counts and field widths do not provide all code meanings or prove substantive completeness. Category labels and special missing-value conventions need the official layout/codebook.

The [household Level 03 dictionary](https://microdata.gov.in/NADA/index.php/catalog/237/data-dictionary/F3?file_name=LEVEL+-+03) includes `HH_Size_FDQ`, household type and household economic-activity/income-source indicators. These refer to the household and do not establish an individual viewer’s employment or income.

The [Level 15 dictionary](https://microdata.gov.in/NADA/index.php/catalog/237/data-dictionary/F13?file_name=LEVEL+-+15+(Section+1_1,+A2,B2+C2)) lists `MONTHLY_CONSUMPTION_EXP` as household usual monthly consumption expenditure in rupees and `ONLINE_EXPENDITURE` as total expenditure on online purchase/payment in the last 30 days, alongside visit, household-size, response, and multiplier fields. The dictionary reports invalid/missing entries for some variables; their meaning and handling need the release documentation. Household consumption expenditure is not individual disposable income or discretionary budget.

The MoSPI [Final Report HCES 2023–24](https://mospi.gov.in/sites/default/files/publication_reports/Final_Report_HCES_2023-24L.pdf) includes a note for users of unit-level data. It cautions that auxiliary demographic fields are intended for cross-classification of consumption estimates, not for estimating population proportions such as sex ratio, literacy, or social-group shares. It also says auxiliary online purchase/payment information is for internal consistency/validation, not for compiling estimates or indicators from those items. Below-state/UT MPCE estimates are cautioned against because district samples may be inadequate. Those limitations rule out treating these fields as direct Phase 1 demographic margins or online-shopping benchmarks.

## Audit result

HCES is a documented household-consumption survey with person and household fields, but no compatible Phase 1 Viewer measure has been established. Access and project-specific use remain unresolved; the exact multiplier convention and record layout have not been verified. Phase 5.2 therefore stops at public-documentation review and design. No unit-level data were downloaded, processed, or transformed into aggregates.
