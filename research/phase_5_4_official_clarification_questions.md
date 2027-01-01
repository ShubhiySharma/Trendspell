# Phase 5.4 — official PLFS clarification questions

**Prepared:** 31 December 2026  
**Status:** Draft only; not sent. No application or email has been submitted.

## Questions for MoSPI

Route these through the official Microdata Portal’s PLFS data-access/application channel or the contact MoSPI identifies for the dataset. The published GSDD feedback address is for policy feedback; this document does not assume it is the correct application authority.

### Project classification and applicant

1. May a student or individual researcher apply as an individual for PLFS 2023–24 Category B access, or must the application be submitted/endorsed by a university or research institution? What student, supervisor, and institutional details are required?
2. For a prototype that uses weighted PLFS aggregates to compare an age distribution in a synthetic population and may later be incorporated into a product/service, should the current use be classified as non-commercial research or commercial product development under GSDD 2026?
3. If an application is approved as non-commercial, does any later productization or other commercial use require a new commercial application and paid access? Is reuse of earlier derived results for that future use also restricted?

### Processing and storage

4. Does the approved applicant have permission to process the downloaded unit-level PLFS data locally on a password-protected device, without uploading it to third-party/cloud/AI services?
5. What exact storage, backup, authorized-user, access-control, retention, renewal, and secure-deletion/return requirements apply to the PLFS files after approval or project completion?
6. May approved collaborators or a supervisor access the files, and what must be recorded or added to the application/undertaking for each person?

### Derived aggregates and publication

7. May the applicant retain derived, non-identifying weighted aggregate category counts and denominators after processing the approved data? If yes, may these be retained in a private project repository or public source-code repository?
8. May the proposed aggregate age distribution be published/shared in a report, thesis, paper, presentation, or public software documentation? Is prior MoSPI review/approval required?
9. Are there minimum cell-size, rounding, suppression, or disclosure-control rules for aggregate tables? Do any rules differ for State/UT or rural/urban age cells?
10. Does the GSDD restriction on sharing “data” include all derived aggregate statistics, benchmark JSON, code, and intermediate weighted tables? Which derived outputs may be shared, with whom, and under what conditions?
11. Is there a required PLFS citation/acknowledgement format, release citation, or wording that must accompany published aggregates?
12. Are there any PLFS-specific data-use terms, derivative-work restrictions, or publication conditions in addition to GSDD 2026 and Annex-I?

### Method clarification

13. For an all-India age distribution among persons aged 18–25, should the authorized processor use `mult_perv1` on first-visit person records, aggregate age indicators within households and use `mult_hhv1`, or apply another specific Appendix D method? Please identify the correct annual estimator and the treatment of rural quarters and the four urban first-visit panels.
14. Are there official rules for age nonresponse/sentinel codes or `perv1` age records coded outside a plausible range? Which denominator treatment is expected for unreported age?
15. Are all-India, rural/urban and State/UT age distributions valid survey domains for this release? What reliability/RSE or small-cell guidance should be applied to the 18–25 subset?

## Draft clarification email (unsent)

**To:** MoSPI Microdata Portal / PLFS data-access authority (route to the responsible PLFS data custodian)  
**Subject:** Clarification request: PLFS 2023–24 use classification and derived aggregate permissions

Dear MoSPI Data Access Authority,

I am preparing an application to use the PLFS 2023–24 unit-level release (catalog ID `DDI-IND-CSO-PLFS-2023-24`) for a narrowly scoped age-distribution benchmark. The proposed statistic would estimate the annual weighted distribution by completed single year of age among persons aged 18–25 in the PLFS-covered population, with rural/urban estimates considered only if reliable. The result would be described as a contextual population reference and not as an estimate of Instagram/YouTube users or social-media viewers.

Before applying or accessing any unit-level data, could you clarify whether an individual student/researcher may apply directly or must apply through an academic institution; how a project with possible future product use should be classified under GSDD 2026; and whether approval for non-commercial research may later support any commercial use?

Could you also confirm the approved local processing and storage conditions, retention/deletion requirements, the correct first-visit annual weighting procedure for this person-age estimand, and whether derived weighted aggregates may be retained, published, or shared (including in a public report or repository)? Please advise any cell-suppression/RSE rules and the required PLFS citation format. I will not access or process unit-level records until the applicable application and permission conditions are clear.

Thank you,  
[Applicant name]  
[Institution or affiliation, if applicable]  
[Contact details]

## Official sources reviewed — 2026-12-31

- [MoSPI GSDD 2026 Gazette notification](https://mospi.gov.in/uploads/acts_and_policies/acts_and_policies1778231030122_a1a3ee77-e36d-4895-8da5-b294751cbb1a_272304_(1).pdf) — application form, purpose, applicant type, access agreement, and terms.
- [MoSPI GSDD FAQ](https://mospi.gov.in/faq) — category and commercial-use summary.
- [PLFS catalog and access page](https://microdata.gov.in/NADA/index.php/catalog/213) — release and registered-access route.
