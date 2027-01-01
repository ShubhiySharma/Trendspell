# Trendspell Phase 4 — Ethics and Privacy Preparation Checklist

**Status:** preparation aid only. It is not an ethics application, legal opinion, privacy impact assessment or approval. The responsible institution must decide applicable requirements and approve participant-facing procedures before participant contact. No participants have been recruited or studied.

## How to use

- **Project preparation** identifies information the team can assemble without deciding institutional policy.
- **Institutional confirmation required** marks matters only the responsible institution/review body, privacy/security officers or authorized legal reviewer can determine or approve.
- Record owner, status, evidence and decision date in the institution’s approved system. Do not mark a gate complete based only on this checklist.

## 1. Institutional review and governance

### Project preparation

- [ ] Identify the responsible organization, principal investigator, study team, data custodian and any external service providers.
- [ ] Prepare a concise protocol, active instrument version, four-arm stimulus package, participant flow, event schema, data dictionary, risk summary and analysis outline.
- [ ] State that the current design is a proposed four-arm randomized study, not a completed or approved study; identify the current source-document conflicts.
- [ ] Make an inventory of all data flows: consent, screening, questionnaire answers, assignment, player events, support/contact, compensation and any optional follow-up.
- [ ] Describe the study’s purpose, likely burden, potential benefits (including no direct benefit), foreseeable risks and non-goals.

### Institutional confirmation required

- [ ] Determine whether expert consultation, cognitive interviews, technical usability testing, the questionnaire/player pilot and a later randomized exposure study require separate or staged ethics review/determinations.
- [ ] Determine which committee, office or authorized person has jurisdiction and what submissions, approvals or exemptions are required. Do not infer exemption.
- [ ] Confirm investigator qualifications/training, supervision, institutional sponsorship, conflict-of-interest disclosure and required reporting/renewal procedures.
- [ ] Confirm whether any external vendor, cloud service, cross-border processing or data-sharing arrangement requires additional review or contract terms.
- [ ] Record the actual institutional decision and its conditions before any participant is contacted.

## 2. Participant eligibility and recruitment

### Project preparation

- [ ] Align eligibility screens with the active v0.3 JSON: adult 18–25, India residence, qualifying platform use in the prior 30 days, recent beauty/skincare/personal-care creator-content exposure, and comprehension of the administered language.
- [ ] Specify what happens for each screen response, including “prefer not,” not sure, ineligible and incomplete responses; no assignment occurs for ineligible participants.
- [ ] Draft neutral recruitment wording, recruitment channels, screening flow and a plan to avoid collecting unnecessary identifiers.
- [ ] Describe how students or people in dependent relationships can decline without instructor/employer influence.
- [ ] Define compensation amount, payment timing, partial payment on withdrawal and separation of payment details from study responses, subject to institutional determination.

### Institutional confirmation required

- [ ] Approve eligibility criteria, recruitment sources, recruitment messages, compensation and safeguards against undue influence.
- [ ] Confirm whether the age range and India-residence requirement trigger any additional review or local requirements.
- [ ] Confirm which recruitment channels, gatekeepers and incentives are permitted and who may access eligibility data.
- [ ] Confirm inclusion/accessibility accommodations and whether recruitment may proceed only in approved language versions.

## 3. Informed consent

### Project preparation

- [ ] Explain that one of four arms is assigned at random: neutral control, educational, first-person story-form or promotional text.
- [ ] Explain the fictional product, hypothetical offer, fictional messages and that no real endorsement, sale or product benefit is represented.
- [ ] Describe baseline and post-exposure questions, approximate completion time after usability testing, event timestamps, assignment/load/render/visibility/action/interruption records and QVE in plain language.
- [ ] State that QVE is a browser-visible exposure proxy and does not establish that a participant read, understood or mentally attended to content.
- [ ] Explain voluntary participation, stopping, permitted nonresponse, withdrawal route/cutoff, what can be removed and what cannot be removed after irreversible anonymization/aggregation.
- [ ] Make follow-up consent separate and optional; current instrument does not request receipts, purchase evidence, social handles or account access.
- [ ] Provide complete study, independent participant-rights and privacy contacts once approved.

### Institutional confirmation required

- [ ] Review readability, disclosure sufficiency, consent mode, affirmative-consent evidence, language versions and the timing of consent relative to screening and assignment.
- [ ] Approve study identity, risk/benefit language, compensation, contacts, complaint route, withdrawal cutoff and follow-up wording.
- [ ] Decide what consent is required for timestamped event logging, linkage, recording during cognitive interviews and any later follow-up.
- [ ] Ensure no consent text promises anonymity/deletion beyond what systems can deliver and no placeholder remains in participant-facing material.

## 4. Data minimization and personal information

### Project preparation

- [ ] List each field, purpose, source, collection time, required/optional status, access roles and proposed deletion date.
- [ ] Separate direct contact/payment details from pseudonymous responses and event records; document any linkage key and who holds it.
- [ ] Inspect survey, web hosting, analytics, error monitoring, server and payment tooling for automatic IP, URL, cookie, browser/device, location or account metadata.
- [ ] Disable unneeded telemetry and identifiers; avoid full URLs or free text where identifiers could be entered.
- [ ] Limit reported geographic/age/language categories to what is necessary; assess re-identification from combinations and small cells.
- [ ] Do not collect social handles, credentials, precise income, transaction/receipt data or health information in the current instrument.

### Institutional confirmation required

- [ ] Determine lawful/approved collection basis, data-controller/custodian roles, participant rights and required notices under rules applicable at collection time.
- [ ] Approve field-level necessity, vendor terms, hosting location/jurisdiction, cross-border access and any data-sharing/publication plan.
- [ ] Decide whether an institutional privacy impact/risk assessment or data-protection review is required.
- [ ] Approve any collection of sensitive or financial information if a later protocol adds it; the current project should not assume such approval.

## 5. Retention, deletion and withdrawal

### Project preparation

- [ ] Propose a retention schedule by data class: consent records, contact/payment details, linkage key, raw player logs, questionnaire data, QA files, recordings/transcripts and analysis outputs.
- [ ] Specify deletion or de-identification method for primary stores, backups, exports, vendor copies and linkage keys.
- [ ] Design a participant-facing withdrawal process using a code or other workable method and identify the last date at which records can be located and removed.
- [ ] Separate withdrawal from stopping the session; record partial completion and avoid treating a skipped response as a withdrawal request.
- [ ] Define how withdrawal requests, deletion actions and exceptions are logged without retaining unnecessary identifiers.

### Institutional confirmation required

- [ ] Set and approve retention periods, destruction dates, archive requirements and any legal/institutional exceptions.
- [ ] Confirm which data can be withdrawn at each stage and what happens after irreversible de-identification, aggregation or analysis.
- [ ] Approve deletion across logs/backups/linkage records and the actual response to participant requests.
- [ ] Approve whether and how consent records must be retained separately from study data.

## 6. Data security and access

### Project preparation

- [ ] Map data from collection through transfer, storage, analysis, backup and deletion.
- [ ] Propose least-privilege access, multifactor authentication, encryption in transit/at rest, access logging, secure export and incident response.
- [ ] Keep test data synthetic and clearly segregated from participant data; prohibit copying data into personal messaging or unapproved AI services.
- [ ] Define pseudonymous ID generation, collision handling, assignment/event access and key storage.
- [ ] Set a process to report suspected breach, lost device, misdirected export or unauthorized access.

### Institutional confirmation required

- [ ] Approve the actual systems, service accounts, storage region, backups, personnel access and security controls.
- [ ] Confirm incident response, notification/escalation duties, retention of audit logs and approved secure deletion procedures.
- [ ] Confirm any vendor security review, data-processing agreement and staff training requirements.

## 7. Researcher responsibilities

### Project preparation

- [ ] Assign named roles for consent, eligibility, randomization, participant support, event QA, data access, adverse-event handling and deletion requests.
- [ ] Prepare neutral scripts and train staff not to reassign participants, pressure action, explain hypotheses selectively or promise outcomes.
- [ ] Define accessibility support, interruption handling, technical-failure escalation and stopping rules for distress or safety issues.
- [ ] Maintain a version-controlled protocol/instrument/stimulus log and document deviations before analysis.

### Institutional confirmation required

- [ ] Confirm required ethics/data-protection training, delegation, supervision and approvals for each team member.
- [ ] Approve reporting of protocol deviations, complaints, adverse events and unexpected privacy incidents.
- [ ] Confirm who can authorize protocol changes and whether amendments require prior review.

## 8. Study-player event logging

### Project preparation

- [ ] Preserve the proposed events: assignment, load start/success/failure, render start/success/failure, visibility eligibility/ratio changes/end, QVE qualification, interruption, action screen, participant action, session end and invalid record.
- [ ] Include pseudonymous participant and assignment IDs, arm, stimulus/version/hash, player version, event ID/sequence and client monotonic/wall plus server-received timestamps as specified.
- [ ] Derive duration from monotonic time; preserve raw intervals and derivation version; deduplicate exact repeats and flag conflicting payloads/impossible order.
- [ ] Treat failed/invalid render and missing logs as missing exposure opportunities, not QVE=0; control QVE is not applicable, not zero.
- [ ] Minimize automatic metadata and verify the participant notice explains the event types and purpose.

### Institutional confirmation required

- [ ] Approve the granularity, retention and linkage of timestamps and event fields and whether each item is necessary/proportionate.
- [ ] Confirm required notice/consent for browser state, visibility and action logging and review any automatically captured server metadata.
- [ ] Require technical QA of all failure paths and reproducibility of derived QVE/action status before a randomized pilot.
- [ ] Confirm the player does not collect unapproved identifiers or make external-platform calls.

## 9. Translation and accessibility

### Project preparation

- [ ] Treat active v0.3 as English-only; do not field unreviewed Hindi/Tamil/other versions.
- [ ] If additional languages are proposed, prepare source-version control, independent translation/reconciliation, reviewer qualifications, item/stimulus alignment and cognitive-testing plans.
- [ ] Check readable layout, screen-reader labels, keyboard operation, color/contrast, mobile rendering and nonvisual alternatives for QVE-related content.
- [ ] Keep an accessible alternative only if it preserves a documented, interpretable exposure condition; record it rather than silently pooling.

### Institutional confirmation required

- [ ] Approve languages, translation process, accessible consent and accommodations.
- [ ] Decide what evidence is required before pooling versions or making language comparisons; self-reported comprehension is not measurement equivalence.
- [ ] Review accessibility-related changes to the player and event definitions.

## 10. Potential participant risks and mitigations

Potential issues to assess include privacy risk from linked timestamps and responses; discomfort answering purchase/spending/product-opinion questions; perceived pressure from recruitment or compensation; fatigue or frustration from the player; misunderstanding fictional content as a real offer/endorsement/product advice; and distress or accessibility exclusion. The current design does not request product use or purchase. No risk level is assigned here.

### Project preparation

- [ ] For each risk, state who may be affected, likely severity, mitigation, residual risk, stop/support route and whether it is different for cognitive interviews versus randomized exposure.
- [ ] Test that fictional labels and no-real-offer statements are visible and understandable without making the research notice a hidden manipulation.
- [ ] Keep compensation independent of action, purchase and favorable answers.
- [ ] Prepare a participant support/complaint path and technical stop procedure.

### Institutional confirmation required

- [ ] Assess and approve risk classification, safeguards, participant support, compensation and stop criteria.
- [ ] Determine whether product/beauty context or any later real product, creator or purchase evidence introduces additional risks.
- [ ] Confirm that participant-facing risk/benefit language accurately matches the final system and data flow.

## 11. Minimum pre-contact gate

Do not contact or enroll participants until the responsible institution has determined applicable review requirements and granted any required approval; the active instrument/stimulus versions and known contradictions are dispositioned; consent has no unresolved placeholder; recruitment, compensation, privacy/security, retention/deletion and withdrawal are institutionally approved; and the exact activity (cognitive interview, player test or randomized pilot) is covered by the applicable decision. This checklist does not itself satisfy any gate.
