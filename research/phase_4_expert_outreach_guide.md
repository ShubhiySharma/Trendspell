# Trendspell Phase 4 — External Expert Outreach Guide

**Purpose:** help the project team identify appropriate independent reviewers and request a bounded review of the current Phase 4 proposal. This guide does not name or imply support from any expert or institution. No participant data or empirical calibration exists.

## 1. Review roles to seek

| Reviewer type | Useful academic/professional background | Review focus | Suggested deliverable |
|---|---|---|---|
| Behavioural/consumer research expert | Consumer psychology, advertising, influencer marketing, persuasion, decision science, behavioral science | Construct definitions, package interpretation, consideration/intention distinctions, demand effects, overclaim risks | Annotated brief/questions and prioritized construct/design comments |
| Survey measurement specialist | Survey methodology, psychometrics, cognitive interviewing, questionnaire design | Item wording, response processes, category interpretation, order/priming, custom versus published items, missing responses | Item-level review and proposed cognitive probes |
| Experimental design/statistical reviewer | Biostatistics, social/behavioral statistics, randomized trials, ordinal outcomes, missing-data methods | POST10 estimand/model, baseline adjustment, contrasts/multiplicity, MAR/MNAR plan, sample-size/precision plan, clusters | Written analysis recommendation and unresolved assumptions list |
| Research ethics / human-subjects reviewer | Institutional ethics committee/IRB experience, research governance, participant protection | Whether and how cognitive interviews/pilot require review, consent content, risk, withdrawal, compensation, recruitment | Institution-specific determination or checklist of required submission materials; not assumed in advance |
| Privacy / data-governance specialist | Research privacy, information security, data protection, records management | Data minimization, event metadata, linkage, storage, access, retention/deletion, withdrawal feasibility | Data-flow and privacy review comments |
| Language / cross-cultural measurement expert | Hindi/English/Tamil language expertise, translation methodology, cross-cultural survey measurement | Translation/reconciliation workflow, item/stimulus equivalence, accessibility, pooling limits | Translation/adaptation review plan; no equivalence claim without evidence |
| Study-player instrumentation / usability reviewer | Human-computer interaction, web accessibility, event instrumentation, usability testing | Event definitions, QVE derivation/reproducibility, accessible operation, failure-state capture | Player QA requirements; this is not a substitute for behavioural/ethics review |

One person need not cover multiple specialties. Separate independent views are particularly useful for statistics, consent/privacy and measurement validity.

## 2. How to approach reviewers

1. Identify reviewers through relevant university departments, research centers, professional societies, institutional research offices or independent consulting practices. Use public professional contact channels and follow each organization’s inquiry process. Do not imply that a university, society or ethics committee endorses Trendspell.
2. Send a short, tailored request naming the specific expertise sought, review scope, expected effort, requested format and deadline flexibility. Ask whether the person is available and whether they have conflicts or limits on their role.
3. **Do not imply that substantive review is expected for free.** Ask whether the reviewer offers paid consultation and request a fee/scope estimate. If the project has no budget, say so directly and ask whether they would be willing to offer a limited voluntary comments-only review; make clear that declining has no consequence and do not expect detailed consulting, repeated meetings or formal approval.
4. Agree in writing on compensation (if any), scope, number of review rounds, confidentiality/data handling, attribution/anonymity preference, deliverables and what the review does not certify. Do not solicit an institutional ethics decision from an individual who lacks authority to make it.
5. Provide the status and contradiction registers so stale passages are not mistaken for current instructions. Ask reviewers to cite document/version/section and distinguish required changes from suggestions.
6. Record recommendations and project dispositions in an internal review log. Attribute feedback only with permission. Do not change the instrument, methodology or participant-facing materials without a documented decision and version update.

## 3. Suggested initial introduction

> Trendspell is a Python-based research and simulation project that models synthetic creators and audiences. We are preparing a narrowly scoped, four-arm randomized study using fictional creator-content packages to assess immediate consideration and the feasibility of our measures and study-player logging. The current English instrument is a draft; the study is not nationally representative, does not measure actual purchase, and is not intended to identify individual causal effects. No participant data have been collected and no behavioural coefficients have been empirically calibrated. We are seeking an independent review of **[specific area]**, especially **[two or three targeted questions]**. Would you be available to discuss a bounded review, and if so what scope, timeline and fee would be appropriate? We do not represent this request as seeking or presuming formal institutional approval.

## 4. What to share

### Initial package

- `phase_4_external_review_brief.md`
- `phase_4_document_status_register.md`
- `phase_4_document_contradiction_register.md`
- `phase_4_reviewer_questions.md`
- `phase_4_review_feedback_template.md`

### Role-specific source documents

- **Measurement/behavioural reviewer:** `phase_4_measurement_decision_register.md`, `instruments/instrument_spec.json` v0.3-draft, `instruments/baseline_questionnaire.md`, `instruments/exposure_protocol_and_stimuli.md`.
- **Statistician:** `phase_4_5_main_study_protocol.md` (especially Section 8 and its open-decision Sections 1–2), `phase_4_5_data_dictionary.md`, `phase_4_4_pilot_validation_plan.md`, `phase_4_6_calibration_methodology.md`.
- **Ethics/privacy reviewer:** `instruments/participant_information_and_consent.md`, `instruments/exposure_protocol_and_stimuli.md` Section 8, `phase_4_5_data_collection_plan.md`, and `phase_4_ethics_preparation_checklist.md`.
- **Language/accessibility reviewer:** active questionnaire JSON/Markdown, stimuli and intended translation plan. Hindi/Tamil versions do not currently exist.
- **Technical instrumentation reviewer:** exposure protocol Section 8 and the current proposed event schema; no Phase 4 study player has been implemented.

Offer older research documents as supporting context when useful, not as current operational instructions. Do not send unrelated generated audience records or experiment artifacts unless a reviewer’s scoped question requires them and a suitable data-sharing basis exists.

## 5. Review request boundaries

Ask reviewers to evaluate the materials and recommend changes within their expertise. Do not ask them to certify that the study is valid, powered, ethical, representative or ready to recruit. Ask institutional officials for determinations through the institution’s actual process. Ask a statistician to state assumptions and what evidence is needed; do not present the older pilot planning range as an adequate sample size. No reviewer should be asked to infer empirical coefficients from synthetic records.

## 6. Project status to include in outreach

- Phase 1–3 software exists; Phase 4 documentation is at internal draft/review-preparation stage.
- The four-arm design and active instrument are proposals, not an approved final protocol.
- The instrument is English-only v0.3-draft; some custom measures are unvalidated.
- Consent, privacy/retention and institutional review remain incomplete.
- No participants have been recruited, no participant data collected, and no coefficients empirically calibrated.
- External review does not itself grant ethics approval or authorize recruitment.
