# Phase 5.4 — implementation readiness decision

**Decision: B — implementation can begin only after written clarification or approval.**  
**Status:** No application, email, download, processing, aggregate, or code change has occurred.

## Why B

PLFS 2023–24 is methodologically capable of supporting a narrow, design-weighted age distribution among persons aged 18–25 in its covered household population. Its public documentation defines completed age, identifies first-visit person and household files and candidate multiplier fields, describes the annual design/estimator, and reports rural/urban and State/UT geography.

Access is not established. GSDD 2026 requires Category B registration, an application and Data Access Agreement/Undertaking, with access subject to MoSPI authorization. A non-commercial approval cannot be used commercially. The commercial route is priced, which is outside the present task’s no-paid-services constraint. The project’s classification, eligibility as an individual/student, future product intent, local storage plan, and derived-output publication rights have not been resolved.

Therefore the method can be specified, but no implementation or file processing is approved. If MoSPI determines that the project is commercial or denies permission to retain/share the needed aggregate, the work remains blocked under current constraints. An ordinary portal account is insufficient.

## Readiness checklist

| Gate | Status | Evidence needed |
|---|---|---|
| PLFS release/documentation identified | Complete | Public catalog and annual report reviewed |
| Candidate age estimand specified | Complete as design | India covered population, persons age 18–25, single-year categories |
| Survey design and annual visit logic reviewed | Complete from public annual report | First visits, rural quarterly allocation, urban four-panel annual design; complete file layout still needs review |
| Correct weight application to age totals | Pending | MoSPI/release layout confirmation for person `mult_perv1` versus household `mult_hhv1` in this estimand |
| Missing and special age values | Pending | Authorized file/layout inspection; catalog summary alone is insufficient |
| Applicant classification and eligibility | Pending | Written MoSPI clarification |
| Category B authorization and agreement | Not obtained | Approved application and executed undertaking |
| Commercial/future product scope | Pending | Written classification; commercial route conflicts with current no-paid-services instruction |
| Local storage, retention, deletion | Pending | Written requirements and compliant storage plan |
| Derived aggregate retention/publication | Pending | Explicit written permission and output rules |
| Phase 5.1 target compatibility | Conditional | Contextual reporting boundary; current comparator marks distinct reference population unsupported. No target ID may be misused to force support. |

## What may happen next

1. Review and approve the draft clarification questions/email internally; submit only through the appropriate official MoSPI route if the project owner chooses to proceed.
2. Obtain written classification and answers on access, local processing, retention, derived aggregates, publication and attribution. Do not apply as “non-commercial” while future product use is material and undisclosed.
3. If the project is eligible under a non-commercial route and written terms allow the intended output, submit the required Category B application and agreement. Wait for authorization before obtaining unit-level data.
4. After authorization only, inspect the exact release layout/readme and resolve age missingness, record keys, first-visit logic, weight application and RSE method. Reproduce an official annual result using the same method before computing the proposed age estimand.
5. Obtain a final compatibility decision for a contextual age comparison with Phase 5.1. Keep the synthetic Viewer schema and benchmark code unchanged unless a separately reviewed change is authorized.

## Stop conditions

Do not proceed to data access or processing if MoSPI classifies the use as commercial under the current no-paid-services constraint; approval is absent; derived aggregate retention/publication is disallowed or unclear; storage conditions cannot be met; or the official estimator cannot be applied to the exact population/records. No real benchmark file or statistic is included in this phase.

## Official sources reviewed — 2026-12-31

- [PLFS 2023–24 catalog](https://microdata.gov.in/NADA/index.php/catalog/213), [microdata access page](https://microdata.gov.in/NADA/index.php/catalog/213/get-microdata), and [person dictionary](https://microdata.gov.in/NADA/index.php/catalog/213/data-dictionary/F4).
- [PLFS 2023–24 Annual Report](https://www.dge.gov.in/sites/default/files/2025-05/Annual_Report_Periodic_Labour_Force_Survey_23_24_0.pdf), including Appendix D methodology and estimation procedure.
- [MoSPI GSDD 2026 Gazette notification](https://mospi.gov.in/uploads/acts_and_policies/acts_and_policies1778231030122_a1a3ee77-e36d-4895-8da5-b294751cbb1a_272304_(1).pdf) and [MoSPI FAQ](https://mospi.gov.in/faq).
