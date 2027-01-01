# Trendspell Phase 4 — Document Contradiction Register

**Purpose:** make known cross-document conflicts visible for external review and governance. This register records rather than silently repairs historical text. “Current intended position” means the latest position documented in the repository; it is not evidence of expert, ethics or institutional approval.

## 1. Three-arm versus four-arm design

| Field | Record |
|---|---|
| Affected documents | `phase_4_2_real_audience_study_design.md` Executive recommendation, Objectives/Questions and earlier design/sample sections (older three-style/testimonial framing); `phase_4_external_review_readiness.md` historical findings; `phase_4_external_review_brief.md` Sections 3–4; `phase_4_measurement_decision_register.md` randomized content conditions; `instruments/instrument_spec.json` `randomization.arms`; `instruments/exposure_protocol_and_stimuli.md` Sections 2, 4 and 7. |
| Conflict | Earlier material discusses three content styles and at points uses “testimonial-style”; current active proposal specifies four arms, adding a neutral no-creator-message control and using a first-person story-form fictional script. |
| Latest documented intended position | **Four arms:** neutral control, educational package, first-person story-form package and promotional package. JSON v0.3 and the exposure protocol specify this set. The first-person script is not a testimonial. The estimand is assignment to each whole package, not a general style effect. |
| Status | **Historical wording is superseded for the current proposed instrument/design.** There is no documented unresolved choice between three and four arms for this current package. However, Phase 4.2 still contains stale text and should not be read as current design instructions. No approved final protocol exists. |
| Required before external review | Tell reviewers that Phase 4.2 is historical and the active proposal is four-arm; ask them to review whether the four-arm design is defensible, not to assume the old three-arm wording remains operative. |

## 2. Earlier POST10 “decisions required” text versus later analysis proposal

| Field | Record |
|---|---|
| Affected documents | `phase_4_5_main_study_protocol.md` Sections 1–2 and Section 8; `phase_4_external_review_readiness.md` findings H9/H10 and “Statistical decisions required”; `phase_4_measurement_decision_register.md` POST10 row; `instruments/instrument_spec.json` POST10 scoring; `instruments/exposure_protocol_and_stimuli.md` Section 7; `phase_4_external_review_brief.md` Sections 5–6. |
| Conflict | Earlier protocol text says the primary estimand/model and missing-outcome approach still need selection. Later Section 8 and the measurement decision register specify a six-state POST10 response distribution, adjusted multinomial model, BASE27/block adjustment, three package-versus-control contrasts with Holm adjustment, MAR imputation and MNAR sensitivity. |
| Latest documented intended position | The later text is the **current analysis proposal**: POST10 ratings 1–5 plus “Not enough information” as a separate nominal state; adjusted multinomial model and marginal category-probability contrasts; three package-versus-control comparisons with Holm adjustment; MAR multiple imputation and MNAR pattern-mixture/tipping-point sensitivity. |
| Unresolved research/statistical decisions | The primary contrast family/estimand has not been frozen in a preregistration; the smallest meaningful difference and sample-size/precision target are not selected; imputation model details and MNAR shift grid are not approved; the ordinal secondary-model diagnostic/fallback and secondary multiplicity hierarchy need statistical review. Thus the later proposal clarifies direction but does not fully close the decision. |
| Required before external review | Label Section 8 as a proposal that supersedes the earlier open wording for review purposes, while asking the statistician to recommend the final estimand, missingness procedure, sensitivity grid, multiplicity hierarchy and sample-size plan. Do not call it finalized or powered. |

## 3. Creator familiarity/trust baseline in exposure protocol versus active instrument

| Field | Record |
|---|---|
| Affected documents | `instruments/exposure_protocol_and_stimuli.md` Section 3, procedure Step 2; `instruments/baseline_questionnaire.md` v0.3 administration order and active item list; `instruments/instrument_spec.json` v0.3 items/deferred groups; `phase_4_measurement_decision_register.md` Trust and Questionnaire priming rows; `phase_4_external_review_brief.md` Section 10. |
| Conflict | Exposure protocol v0.2 said to complete a pre-style creator familiarity/trust baseline. Active v0.3 omits BASE08–10 and those items are not in the authoritative JSON item list. |
| Documented disposition | **Resolved as a stale procedure instruction.** Exposure protocol v0.2.1 removes the instruction and now says not to administer creator familiarity/trust items with instrument v0.3. The active instrument was not changed. BASE08–10 remain deferred; the fictional identity remains as specified by the stimulus protocol. |
| Rationale and boundary | The JSON is authoritative for active questionnaire items; the v0.3 questionnaire and decision register consistently mark BASE08–10 deferred. Keeping a procedure step that requests absent items would create an unversioned, inconsistent instrument. This is a documentation correction, not evidence that relational trust is unimportant or that a future real-creator study should omit it. |
| Remaining uncertainty / review | External reviewers may still advise whether familiarity or trust is needed for a later design. If added, it requires an instrument version change, rationale, item/scoring review and consistent updates before any participant use. Current v0.3 player programming should follow the corrected procedure. |
| Required before external review | Tell reviewers the source-document conflict was corrected in protocol v0.2.1 without changing instrument v0.3; invite substantive comment on future creator familiarity/trust measurement separately from this resolved document mismatch. |

## 4. Related governance caveats

These are not additional design contradictions, but constrain interpretation:

- The consent draft contains institution-specific placeholders and is explicitly not approved for recruitment. The institution must determine review requirements and finalize contacts, compensation, privacy/security, retention/deletion and withdrawal mechanics.
- The 120–180 figure is an older feasibility-pilot planning range only; no main-study sample size or power/precision justification is established. Older 600–900 ranges are budgeting scenarios, not a justified sample size.
- The instrument checker verifies selected document consistency only. It does not establish scientific validity, measurement equivalence, statistical adequacy, player performance or ethics approval.
- Phase 4.6 is methodology/planning material; model-validation and statistical-calibration reports are not conducted. No participant observations or empirically calibrated coefficients exist.

## Disposition rule

When a conflict concerns exact active instrument items, JSON v0.3 controls until a reviewed version change is made. For current measurement meaning, use the decision register. For stimuli/QVE, use exposure protocol v0.2.1; the creator-baseline mismatch is recorded as corrected, while future relational-trust measurement remains an open substantive question. For analysis, use main protocol Section 8 as the latest proposal, not a final preregistration. A future approved protocol or instrument release must update this register and preserve earlier decisions in the document history.
