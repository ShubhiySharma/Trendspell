# Phase 5.3 — implementation decision

**Decision: Do not begin a dataset-processing pipeline yet.** The evidence supports a candidate and an input specification, but no dataset is presently both project-authorized and confirmed compatible enough to prepare a real aggregate in this workspace.

## Exact blockers

1. **No authorized microdata input.** PLFS and CMS:T unit-level pages require login/registration. MoSPI’s GSDD FAQ says Category B requires registration, an application and a Data Access Agreement/Undertaking. No project account, application, approval, or accepted agreement exists in this work. NFHS requires a separate data request and states that derivative works require prior written permission.
2. **Project purpose and output rights.** Whether Trendspell’s use is non-commercial or commercial is not determined here. MoSPI describes product/service/report development from data as potentially commercial use. Permission to access a source does not establish that weighted aggregates can be committed to Git or redistributed; that must be confirmed for this project.
3. **Estimand and comparator contract.** The current Viewer is synthetic and not a probability sample of Indian residents or internet users. Phase 5.1 requires a declared population definition and can mechanically compare only supported fields. Before preparing counts, specify whether the first benchmark is all residents aged 18–25, a state/sector population, or a digital-access subgroup. Do not label any as the actual Trendspell viewer audience without evidence.
4. **Method details.** PLFS/CMS:T multipliers and designs are documented, but the exact release-specific estimator, records/visits, missingness, category codes, and variance handling must be verified from the actual complete release attachments before processing. Do not derive weights from field names alone.
5. **Current field limits.** Only `age` directly matches the recommended PLFS benchmark. State is partial and rural/urban does not map to Viewer city tiers. No Viewer fields exist for gender, education, work, internet access, or household conditions. Other synthetic behavior traits have no match.

## Implementation-ready data specification (gated, no values yet)

If authorization is obtained, the first proposal should be a PLFS person-level **age distribution among persons aged 18–25**, with geography only if separately justified and officially supported. It is not a calibration target until population-definition equivalence is reviewed.

### Required input package

- Official PLFS 2023–24 unit-level files, obtained through an approved MoSPI account and retained only in the approved access-controlled location.
- Exact release version, official data layout, readme, person/household questionnaire or instruction manuals, estimation procedure, updated instructions, and applicable access agreement.
- A permission record identifying purpose, authorized users, storage/retention limits, whether derived aggregates may be retained/shared, and any disclosure restrictions.
- Checksums, file inventory, retrieval date, software version, and a documented mapping of record keys, quarters/visits, person age, state/sector, strata/FSU and multiplier fields.

### Minimum derived output

Only if permission allows: source ID/release year; estimand and person denominator; geography and exact age category definitions; weighted count/share by single year of age 18–25; unweighted contributing sample counts and missingness; documented weight/estimator and survey design; uncertainty or a clearly stated limitation; source-to-target mapping; provenance/checksum/configuration. Avoid individual records and avoid publishing small cells if prohibited or disclosive.

The output could be serialized as the existing Phase 5.1 benchmark JSON only after confirming that the benchmark definition honestly identifies the reference population, allowed evidence class, units, counts/denominator, missingness, and source mapping. If the target cannot be represented honestly with the existing contract, keep a separate contextual report; do not silently reuse the Phase 1 target ID.

## Offline processing design after authorization

1. Store the approved source outside version control in an access-controlled local directory.
2. Validate release files against the official layouts and inspect missing/category codes, uniqueness, person/household joins, sample visit/quarter fields, and design variables.
3. Reproduce one suitable PLFS published estimate using the official annual method before deriving a new age table. Apply the approved annual weight and design procedure exactly as documented; no multiplier formula is specified in this proposal.
4. Generate only the approved weighted aggregate and a provenance manifest. Keep all processing local/offline; do not call a paid service or upload source records.
5. Confirm output redistribution permission before adding any derived file to the repository. If permission remains unclear, retain results only in the approved location and document the blocker.

## Next milestone

Obtain a written project-purpose and data-use determination from MoSPI, including derived-output sharing terms; then complete the PLFS file-level documentation/permission review. Separately define the exact benchmark population and verify that Phase 5.1 can represent it without claiming a match that the data do not establish. Only then decide whether to implement a local, narrow PLFS aggregate preparation script. CMS:T can be considered later for a separate digital-access context estimate. No Phase 5.4 or implementation work is started by this audit.
