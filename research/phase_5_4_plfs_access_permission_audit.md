# Phase 5.4 — PLFS 2023–24 access and permission audit

**Review date:** 31 December 2026  
**Decision context:** No account, application, agreement, authorization, or unit-level file was accessed in this review.

## Findings at a glance

| Question | Published rule / verified fact | Status for Trendspell |
|---|---|---|
| Dataset classification | MoSPI GSDD 2026 Category B includes anonymized unit-level NSS data. | PLFS is an NSS unit-level release and the catalog requires login. Category B treatment is the applicable published route. |
| Registration | One-time Microdata Portal registration is required for Category B. | No account was used here. |
| Application and authorization | Annex-I application and Data Access Agreement/Undertaking are required. The GSDD says access is provided after MoSPI authorization. | Not applied for; no authorization. Registration by itself is not permission. |
| Individual vs institutional application | The Annex-I form has applicant type “Individual/Organization” and an organization section “if applicable.” | An individual can submit an application, but the document does not promise approval to a student or establish whether this project should apply individually or through an institution. Clarify. |
| Non-commercial use | Category B access is free for non-commercial use, including study/research. Access is restricted to the stated purpose; data obtained for non-commercial use must not be used commercially. | Whether the current project qualifies as non-commercial is unresolved. A possible future product/commercial use must be disclosed and classified before access. |
| Commercial or future commercial use | Commercial use includes activities primarily intended for profit, including development, marketing, or sale of products, services, or reports derived directly or indirectly from the data. It requires a detailed proposal, agreement, MoSPI authorization, and payment under MoSPI’s pricing policy. | The brief prohibits paid services. If MoSPI classifies the intended use as commercial, processing cannot proceed under the current constraints. A non-commercial approval cannot be repurposed later for commercial use. |
| Storage and local processing | The undertaking requires adequate safeguards such as password protection and secure storage, prevents unauthorized access, and requires immediate reporting of unauthorized disclosure. | No rule reviewed expressly prohibits local processing. A specific storage location, device, backup, retention, and deletion plan should be confirmed before access. |
| Sharing records | The undertaking restricts access to the applicant and authorized personnel in the applicable case, and says data must not be shared with any person/organization without prior MoSPI approval (with a limited educational-institution clause for academic purposes and confidentiality). | Do not share or place microdata in Git, cloud tools, or general workspace directories. Project-specific authorized-user scope is not established. |
| Derived aggregates and publication | The undertaking requires publications/reports using the data to cite the source. It does not clearly state whether derived weighted tables may be retained, committed, published, or shared, or whether prior review is required. | Unresolved. Written clarification is required before exporting any derived aggregate beyond an authorized controlled environment. |
| Redistribution / derivative works | No general license for redistribution was found in the reviewed PLFS catalog/GSDD materials. The access undertaking restricts sharing the data and use to the approved purpose. | Do not redistribute raw files. Do not infer that an aggregate is automatically shareable. Clarify derived-output scope. |
| Attribution | The Annex-I undertaking requires books, articles, papers, theses, reports, and publications using the requested data to identify/cite the data source in accordance with established practice. | Citation wording/reference format should be requested and included in any approved output. |
| Retention period | No clear retention period or explicit deletion deadline was identified in the reviewed GSDD text. | Unresolved; ask MoSPI what end-of-project retention, renewal, return, and secure-deletion rules apply to PLFS Category B data. |

## Published process, separated from interpretation

The official PLFS 2023–24 access page says users must be logged in and may register for a free account. The revised GSDD 2026 is more specific: Category B non-commercial use requires one-time registration, an Application for Registered Access Data (Annex-I), and compliance with the Data Access Agreement/Undertaking. Applications are submitted through the Microdata Portal, and access is subject to MoSPI authorization. The GSDD states that Category B is free for non-commercial research and that commercial access is priced. It defines commercial use broadly enough to include developing products/services/reports from data.

The Annex-I undertaking says data are for the stated purpose; non-commercial data may not be used for commercial purposes; security measures must be applied; source attribution is required for publications; and data sharing is prohibited absent MoSPI’s prior approval, subject to the stated education-institution provision. The GSDD does not specify a clear blanket “derived aggregates may be published” permission. The absence of an explicit prohibition on aggregate publication is not permission.

## Project disposition

**No PLFS access or use permission is established.** The public path makes an application possible; it does not establish that the Trendspell project, an individual student/researcher, or a future commercial use is approved. The exact access plan and whether the result will be published, stored in the repository, or used in a product are material to the decision. The clarification list and unsent draft are in `research/phase_5_4_official_clarification_questions.md`.

## Official sources reviewed — 2026-12-31

- [PLFS 2023–24 catalog](https://microdata.gov.in/NADA/index.php/catalog/213) — release ID, metadata, files.
- [PLFS Get Microdata page](https://microdata.gov.in/NADA/index.php/catalog/213/get-microdata) — logged-in access / register route.
- [MoSPI Revised Guidelines for Statistical Data Dissemination (GSDD) 2026, Gazette notification](https://mospi.gov.in/uploads/acts_and_policies/acts_and_policies1778231030122_a1a3ee77-e36d-4895-8da5-b294751cbb1a_272304_(1).pdf) — Category B, non-commercial and commercial applications, Annex-I undertaking.
- [MoSPI GSDD FAQ](https://mospi.gov.in/faq) — current plain-language access categories and commercial-use description.
