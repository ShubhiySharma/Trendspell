# Trendspell Phase 4.4 — Pilot Protocol (Draft)

**Status:** proposed, not conducted. This protocol contains no participant observations, pilot estimates, reliability results or validation claims. The active English instrument is v0.3; the questionnaire and JSON consistency check must pass before participant-facing testing. Recruitment requires institutional ethics/privacy review and completion of all gates below.

## 1. Purpose

Check comprehension, burden, instrument operation, random assignment, stimulus differentiation, event logging, outcome variation and data completeness before a main study. The pilot is not designed to calibrate 47 coefficients or claim population effects. The instrument package is [`phase_4_3_measurement_instruments.md`](phase_4_3_measurement_instruments.md) and [`instruments/`](instruments/).

## 2. Stage A: cognitive interviews

**Proposed participants:** 5–8 adults per intended language version (Hindi, English, Tamil), ages 18–25, eligible by the study criteria. Purposively vary platform use and familiarity; this is a comprehension sample, not a representative sample.

**Procedure:** after approved consent, conduct a short think-aloud/retrospective probe session on eligibility, language, trust, price, consideration, intention and consent text. Ask what each question means, what time period they used, how they chose a response, whether options fit, and what felt sensitive/unclear. For translated versions, use independent bilingual review and cognitive debriefing; record changes and rationale. Do not collect real purchase evidence.

**Deliverable:** issue log by item/language, severity, proposed revision and disposition. Do not use cognitive interview comments as prevalence estimates or as scale validation.

## 3. Stage B: questionnaire/player pilot

**Planning range:** 60–90 total after cognitive revision. Allocate across language versions only to check feasibility; do not represent the cells as powered for invariance. Use a research-player preview with fictional prototypes where necessary. Recruit eligible adults through approved convenience channels; record source. No price/affordability calibration from a fictional offer.

**Objectives:** completion time and dropout; missing/not-applicable rates; item range/floor/ceiling; survey branch and screen-reader/mobile usability; product-card comprehension; event capture failure; separation of baseline and post measures; exact versions and timestamps.

**Procedure:** approved consent → screen → language selection/eligibility → common fictional product card → BASE26/BASE27 → one randomized condition (control or one of three exact script packages) → common action screen/event logging → POST10 first, then remaining post items → debrief. Retain all assigned and non-rendered/interrupted records. This is not the later main audience study.

## 4. Stage C: randomized exposure feasibility pilot

**Planning range:** 120–180 total, subject to ethics approval, recruitment feasibility and Stage B revisions. Proposed 1:1:1:1 assignment to neutral no-content control, educational, first-person-story-form prototype and promotional-form prototype. Each content item is explicitly fictional; story-form is not testimonial evidence. Keep product card, price, format, presentation and disclaimer fixed; control receives a matched-duration neutral screen and the same action opportunity. At this size, cells are feasibility-only (about 30–45 each), not powered efficacy tests.

**Purpose:** verify allocation concealment, assignment balance, render success, action opportunity, event rates, manipulation-check response, item completion, adverse feedback and timing. Show one neutral creator identity before baseline trust items; then collect baseline product intention and randomize style. Pilot contrasts are feasibility estimates with wide uncertainty; they are not confirmatory effectiveness claims. Do not use observed pilot contrasts to choose a winning arm and then report a confirmatory p-value from the same pilot.

**Measurement convention:** participant is randomized once, after baseline. POST10 is recorded as five ordered ratings plus a separate “Not enough information” response state. Pilot reporting is descriptive by assigned arm; no binary cut point is used. POST11 is post-exposure stated intention, not `q_0`, `q_delta` or purchase. QVE is the versioned text-card visibility proxy among successful content renders, not cognitive attention. POST12 is event-derived from the common functioning action screen. Content-only ratings are `not_presented` in control; the study notice appears in all arms. Preserve all assignment, failure and missingness states.

## 5. Eligibility, recruitment and consent

Include adults 18–25 residing in India who used Instagram or YouTube in the prior 30 days, viewed beauty/skincare/personal-care creator content in the predeclared 90-day period, understand the study language, and provide approved consent. Exclude under-18s. Do not exclude after randomization for non-attention, failed render or negative response; record technical/ineligibility facts and apply prespecified estimands. The participant information and consent draft is not approved for use; complete legal entity, contacts, compensation, privacy, retention and ethics fields first.

Recruit across more than one source where possible, without claiming representativeness. Compensation must not depend on action, purchase or favorable responses. Follow-up, transaction evidence and eye-tracking require separate consent and approved procedures.

## 6. Data quality and safety checks

Before fielding, freeze the item list, instrument version, event definitions, randomization code/list, exclusions, missing codes and data dictionary. Monitor only operational indicators during recruitment (consent, eligibility, allocation, rendering, severe technical failures, completion), not arm outcome differences for adaptive stopping unless a reviewed sequential design is adopted.

Flag duplicate IDs, impossible event ordering, assignment mismatch, render errors, abandoned forms, implausibly rapid completion and straight-line patterns for review. Preserve raw data and flags. Exclusion must follow a prespecified rule applied without regard to treatment outcome. Missing values remain missing with reasons. Test that every assignment has equal action opportunity and that action absence is distinguishable from no opportunity.

## 7. Stop / revise criteria

Pause and review if consent is not understood, a privacy/security event occurs, stimulus wording implies a real endorsement or product result, a condition lacks equal opportunity, assignment cannot be reconstructed, event logging is materially incomplete, translation reverses meaning, or a high rate of “not enough information” makes the target unusable. Numerical thresholds for operational tolerances must be set before recruitment based on player testing; this draft does not invent pass rates.

## 8. What the pilot will not do

It will not estimate/declare calibrated coefficients, estimate real conversion, claim national representation, validate every scale, validate platform algorithms, use invented participant data, conduct public purchase tracking, or establish causal testimonial credibility. `q_0` remains an external Phase 2 scenario input; `q_delta` is a simulated conditional transition probability, not an observed individual causal effect. No analysis results are supplied because no study has run.

## 9. Prerequisites checklist

- Ethics approval and approved consent / participant information.
- Data controller/contact, storage, access, retention, deletion and compensation finalized.
- Translations reviewed and cognitively tested.
- Scale rights/version checked; custom items labeled unvalidated.
- Stimulus claims, disclosure, creator/asset rights and fictional status approved.
- Player event schema and thresholds frozen; randomization reproducibility verified.
- Primary pilot feasibility questions and stop rules preregistered.
- Data dictionary, secure access and incident contact ready.
