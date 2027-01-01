# Audience Questionnaire and Player Outcome Specification — Version 0.3

**Status:** English cognitive-test draft; not approved for recruitment. The machine-readable [`instrument_spec.json`](instrument_spec.json) is the authoritative source for identifiers, exact prompts, option labels, order, response type, stage, required status, skip logic and scoring. This Markdown is the human-readable rendering. Run `node scripts/check_phase4_instrument_consistency.mjs` after edits. All custom items remain unvalidated; cognitive testing does not establish scale validity.

## Administration order

1. Approved participant information and affirmative consent; screen SCR01–SCR04.
2. Ask BASE01 for preferred study language, then SCR05 for comprehension of that selected language and BASE02 for other languages understood. Do not randomize a participant into a language they report not understanding.
3. Show the same fictional product card and fixed hypothetical offer to everyone. No creator familiarity or trust questions are asked for the unfamiliar fictional identity in this feasibility instrument.
4. Ask BASE26 and BASE27 before random assignment. `q_0` is not collected or derived here; it remains an external Phase 2 scenario input.
5. Randomize participant once to neutral control, educational, story-form or promotional condition. All four arms see the same research-prototype notice and the same product/offer. The control sees a neutral interval without creator message content.
6. Present the same action screen in every arm; record POST12 from player events, not a survey answer. Then administer post questions in JSON order. POST10 is first.
7. Optional separately consented follow-up is outside this cognitive/player-feasibility instrument. No purchase evidence is requested.

## Items

`Required` means the survey must obtain a valid response to proceed. “Prefer not to answer” is a valid nonresponse choice and must not be recoded. Multi-select “none” choices are exclusive. Text “other” entries are optional and must be separately reviewed for personal information.

### Screening and language

**SCR01. Are you 18 to 25 years old, inclusive?**  
Options: Yes; No; Prefer not to answer.  
Required: yes. Include only Yes; other responses exit before assignment.

**SCR02. Do you currently live in India?**  
Options: Yes; No; Prefer not to answer.  
Required: yes. Include only Yes; other responses exit before assignment.

**SCR03. In the past 30 days, have you used Instagram or YouTube?**  
Options (select all that apply): Instagram; YouTube; Neither; Prefer not to answer.  
Required: yes. “Neither” is exclusive. Include if Instagram or YouTube is selected; otherwise exit before assignment.

**SCR04. In the past 90 days, have you watched, read, or listened to content from a creator about beauty, skincare, or personal-care products?**  
Options: Yes; No; Not sure; Prefer not to answer.  
Required: yes. Proposed inclusion is Yes only; confirm the 90-day wording and eligibility interpretation in cognitive interviews.

**BASE01. Which language do you prefer for this study?**  
Options: Hindi; English; Tamil; Other (specify); No preference.  
Required: yes. The study language must be one the participant can understand; “Other” does not automatically qualify a participant for an untranslated version.

**SCR05. Do you understand the selected study language well enough to read these questions and understand the study content?**  
Options: Yes; No; Not sure.  
Required: yes. Include Yes only; ask after BASE01 and before assignment.

**BASE02. Which of these languages can you comfortably understand in creator content and study text?**  
Options (select all that apply): Hindi; English; Tamil; Other (specify); None of these.  
Required: yes. “None of these” is exclusive. This records language context; it is not evidence of measurement equivalence.

### Common product card and baseline outcomes

Show the same card to all arms before baseline: **Nira Gentle Cleanser (fictional research prototype), 100 mL, hypothetical price ₹299. No real item is sold; no ingredient, efficacy, safety, dermatologist, or user claim is being made.** This is a hypothetical research item, not a real offer or purchase opportunity.

**BASE26. Before random assignment, how likely are you to buy the displayed item within the next 30 days, if it were available at the price shown?**  
Response: integer 0–100 (step 1), where 0 = No chance and 100 = Certain; Not enough information; Prefer not to answer.  
Required: no. Preserve the integer response and nonresponse codes separately. This is baseline stated purchase likelihood. Do not divide by 100 automatically or map it to Phase 2 `q_0`.

**BASE27. Before random assignment, how much would you consider the displayed item for your own use?**  
Options: 1 Not at all; 2 A little; 3 Somewhat; 4 Quite a lot; 5 A great deal; Not enough information; Prefer not to answer.  
Required: no. Values 1–5 are ordered consideration responses. “Not enough information” is a distinct non-ordinal response state, not category 1 and not ordinary item nonresponse.

### Randomized exposure and common action opportunity

Randomization unit is the participant; assign once after BASE26/BASE27. Arms: neutral control, educational, first-person story-form, promotional. The three text scripts are exact packages, not isolated style manipulations. Full stimulus, notice, delivery and event rules are in [`exposure_protocol_and_stimuli.md`](exposure_protocol_and_stimuli.md).

Immediately after the assigned content or matched neutral interval, display the same action screen and functioning action opportunity in all arms. **POST12 is event-derived, not a question:** `any_qualifying_action = 1` if an open-information or save-to-study-list activation is logged; `0` only if the working action screen was available and the participant chose continue without action; `not_presented`/`technical_failure` if the opportunity was absent or invalid. Keep open and save events separately. Do not infer action from an unsubmitted response. The player event schema specifies event names and duplicate/invalid handling.

### Immediate post-exposure questionnaire

Present POST10 first, immediately after the common action screen. Do not put attention, trust or manipulation-check questions before it.

**POST12. Any qualifying action (event-derived; not a participant question).**  
Response: Boolean derived from the common action screen; 1 = open-information or save-to-study-list activation logged; 0 = functioning opportunity shown and continue-without-action selected; not_presented, technical_failure, or invalid_record otherwise.  
Required: no participant answer; event derivation is required for the engagement endpoint. Retain raw event/action records.

**POST10. After the assigned content or neutral interval, how much would you consider the displayed item for your own use?**  
Options: 1 Not at all; 2 A little; 3 Somewhat; 4 Quite a lot; 5 A great deal; Not enough information; Prefer not to answer.  
Required: no. Primary outcome is the response-state distribution. Categories 1–5 are ordinal; “Not enough information” is a separate nominal response state; “Prefer not to answer,” blank and technical nonpresentation are distinct missing/nonresponse states.

**POST11. At this point, how likely are you to buy the displayed item within the next 30 days, if it were available at the price shown?**  
Response: integer 0–100 (step 1), where 0 = No chance and 100 = Certain; Not enough information; Prefer not to answer.  
Required: no. This is post-exposure stated purchase intention, not actual purchase, not a calibrated probability, and not an individual causal `q_delta` observation. The item target and anchors match BASE26; only temporal framing changes.

**POST19. At the displayed price, how affordable does the item seem to you now?**  
Options: 1 Not at all affordable; 2 Slightly affordable; 3 Moderately affordable; 4 Very affordable; 5 Completely affordable; Not enough information; Prefer not to answer.  
Required: no. This is a post-exposure subjective offer-affordability rating, not Phase 2 `q_F`. There is no pre-exposure affordability item in this reduced instrument.

Ask the following only in the three content arms; store control as `not_presented`, not as a low rating. Keep each item separate; do not calculate a composite.

**POST02. This content was relevant to my skincare needs.**  
Options: 1 Strongly disagree; 2 Disagree; 3 Neither agree nor disagree; 4 Agree; 5 Strongly agree; Not enough information; Prefer not to answer.
Required: no. Ordinal perceived relevance.

**POST03. This content gave me information I could use.**  
Options: 1 Strongly disagree; 2 Disagree; 3 Neither agree nor disagree; 4 Agree; 5 Strongly agree; Not enough information; Prefer not to answer.
Required: no. Ordinal perceived usefulness, separate from relevance.

**POST04. This content matched what I was looking for.**  
Options: 1 Strongly disagree; 2 Disagree; 3 Neither agree nor disagree; 4 Agree; 5 Strongly agree; Not enough information; Prefer not to answer.
Required: no. Ordinal perceived match.

**POST05. The creator seemed knowledgeable about the topic.**  
Options: 1 Strongly disagree; 2 Disagree; 3 Neither agree nor disagree; 4 Agree; 5 Strongly agree; Not enough information; Prefer not to answer.
Required: no. Ordinal perceived expertise; not an administered Ohanian scale.

**POST06. The creator seemed sincere in this content.**  
Options: 1 Strongly disagree; 2 Disagree; 3 Neither agree nor disagree; 4 Agree; 5 Strongly agree; Not enough information; Prefer not to answer.
Required: no. Ordinal perceived sincerity. Do not label it a validated or comprehensive creator-trustworthiness measure.

**POST07. The message in this content seemed believable.**  
Options: 1 Strongly disagree; 2 Disagree; 3 Neither agree nor disagree; 4 Agree; 5 Strongly agree; Not enough information; Prefer not to answer.
Required: no. Ordinal perceived message believability.

The same research-prototype notice is displayed in all four arms in the same position and for the same interval. It is not a sponsorship disclosure or real endorsement.

**POST08. Did you notice the research-prototype notice shown during the assigned interval?**  
Options: Yes; No; Not sure; Prefer not to answer.
Required: no. Asked in all four arms because the notice is displayed in all four arms.

**POST09. How clear was the research-prototype notice?**  
Options: 1 Not at all clear; 2 Slightly clear; 3 Moderately clear; 4 Very clear; 5 Completely clear; I did not notice it; Prefer not to answer.
Required: no. “I did not notice it” is not a clarity score; retain as separate state.

**POST13. Which condition do you think you were assigned to?**  
Options: Neutral control; Educational; First-person story; Promotional; Not sure; Prefer not to answer.
Required: no. Manipulation/assignment-recall check only, not evidence of construct validity.

**POST01. How much attention did you feel you gave the content?**  
Options: 1 None; 2 A little; 3 Some; 4 A lot; 5 My full attention; Cannot say; Prefer not to answer.
Required: no. Ask content arms only; control is `not_presented`. Self-report is diagnostic and not QVE or cognitive attention.

### End-of-survey age band

**END01. Which age band are you in?**  
Options: 18–20; 21–23; 24–25; Prefer not to answer.  
Required: no. Ask after all outcomes to reduce demographic priming; screening already establishes the eligible range.

## Deliberately deferred or removed from this instrument version

- BASE03–05/05B (platform-day frequency, creator-content frequency, format and topic preferences): not required for the text-package ITT pilot; platform/format/topic slopes are not identified. SCR03/SCR04 provide eligibility. Revisit only for a prespecified later moderator or component study.
- BASE06–10 (creator seen/followed and three prior-trust items): the current creator is fictional/unfamiliar, so relational trust is not a meaningful baseline construct. Reintroduce only for a study with named creators and a defensible known/unfamiliar branch.
- BASE11–19 and BASE29–32 (involvement, research, price orientation, ad tolerance and social-action history): not needed to estimate the primary package effect; long recall/attitude blocks add burden and cue the hypotheses. Defer to dedicated, prespecified predictor/offer/sponsorship studies.
- BASE20–22 (brand experience): the pilot brand is fictional; no real-brand familiarity response is meaningful.
- BASE23–25 (geography, personal spending band, baseline age band): BASE24 is unnecessary financial data and does not measure category budget. BASE23 is not needed for the current randomization or estimand. END01 retains broad age description after outcomes.
- BASE28: removed; a pre-exposure affordability prompt is unnecessary for the fixed hypothetical offer and would prime price. POST19 remains a post-exposure descriptive rating.
- BASE33–36: removed; custom risk/value items are not needed for the primary package comparison. BASE36 (“worth considering”) overlaps the consideration outcome, and the pair primes price/value before exposure.
- POST14–18: deferred; post-treatment ratings of clarity, quality, entertainment, promotion irritation and usefulness are not randomized inputs and increase burden. POST03 already provides the one planned usefulness response; no component-causal effect is identified.

Retired identifiers remain unused in v0.3; do not recycle them for different questions. No purchase or receipt evidence is collected in this instrument.
