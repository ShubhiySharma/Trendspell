# Phase 6.1 — Indian behavioural evidence audit

**Status:** Research audit complete; no model calibration or training performed.  
**Evidence checked:** 31 December 2026 (web pages and repository records); Phase 2 source and existing local Phase 4 audit inspected.  
**Scope:** Publicly described Indian consumer, influencer, social-media and beauty evidence that may inform the existing Trendspell behavioural simulator. This is not a systematic review with exhaustive database coverage.

## Executive finding

There is a meaningful but uneven body of India-specific research on influencer credibility, trust, social discovery and stated purchase intention, including studies focused on Gen Z and beauty. The strongest coverage is for **self-reported trust/credibility and stated intention** in narrow samples. There is far less directly compatible evidence for the simulator’s conditional probability outcomes, and this audit found no openly accessible Indian person-by-content event data that jointly measure exposure opportunity, attention, consideration, exact offers, and behavioral engagement or purchase.

Some real respondent-level files are publicly listed: the local Zenodo beauty-influencer file (202 responses), and the Mendeley Instagram influencer dataset (391 responses). Their accessible landing pages provide weak provenance and missing codebooks or file listings; the first has already been inspected locally under the prior Phase 4 audit. They are useful for construct and instrument exploration, not Phase 2 coefficient estimation. Several published reports provide aggregate results but no reusable respondent-level file. The Mendeley four-wave panel is a metadata-only listing in the current accessible page state (empty file listing), despite its description of wave data.

**No current Phase 2 beta, relevance weight, spend share, or price/budget constant is estimable from the audited sources.** Published associations can inform construct definitions and hypotheses. They cannot be substituted for conditional logits, causal exposure increments, or observed purchase behavior.

## Existing model inspected

Phase 2 uses conditional logistic probabilities with manually supplied parameters marked provisional. It samples binary attention, consideration and engagement branches; relevance and trust are continuous probabilities. No coefficient was empirically fitted. The complete equations and parameter inventory remain in [`phase_2_behavioural_model.md`](phase_2_behavioural_model.md) and [`phase_4_behavioural_calibration_research.md`](phase_4_behavioural_calibration_research.md).

| Stage | Implemented quantity and inputs | Evidence needed for direct support | Main mismatch today |
|---|---|---|---|
| Attention | Exposure-opportunity gate, then logistic function of platform/format match, ad tolerance, sponsored irritation and exposure intensity; sampled event. Inputs are viewer/content/scenario level. | Defined eligible impression and view/attention outcome, including non-attenders, opportunity denominator, platform/format, dose and sponsorship; preferably randomized content or exposure contrasts. | No Indian open dataset located with compatible individual exposure and attention events. “Follows creator,” self-reported exposure and aggregate view counts are not the same outcome. |
| Relevance | Weighted `topic_need_match`, language, format and usefulness composite passed through a logistic link; continuous `q_R`. Viewer×content features. | Item-level, viewer-specific relevance response plus independently coded/matched topic, language, format and usefulness; validated scale or criterion. | Informativeness or content quality is adjacent, not the same feature composite or conditional probability. No weights are identified. |
| Trust | Continuous `q_T` from creator credibility, prior viewer trust, creator-product fit, disclosure clarity/sponsorship interaction and item clarity. Viewer×creator/item. | Trust in a named creator and in a particular recommendation/content item, measured separately before/after exposure; variation in disclosure, fit and clarity. | Many studies measure general influencer/source credibility or broad trust, not message-specific conditional trust. |
| Affordability | Free offers set `q_F=1`; otherwise logistic function of synthetic monthly discretionary budget, category spend share, net price, discount, price sensitivity and price/budget ratio. Viewer×product. | Linked individual/category budget or validated affordability proxy, exact INR item/offer prices and discount, and affordability or choice outcome over price variation. | Household consumption/earnings and stated price sensitivity alone do not identify individual category budget or this response function. No compatible joint dataset found. |
| Consideration | Conditional on attention; logistic predictors include `q_R`, `q_T`, `q_F`, involvement, familiarity, research habit, risk and product value. Sampled event. | Explicit consideration outcome for a specified product after known exposure, with measured predictors and non-attenders/selection addressed. | Survey purchase intention, brand attitude and search behavior are not an observed consideration event. |
| Purchase intention | External baseline `q_0` plus exposure-attributed `q_delta` for attended/considered baseline non-intenders; conditional logistic inputs include trust/relevance/affordability and product context. | Product-specific pre-exposure baseline and defined post-exposure intention horizon, treatment/control or credible attribution, plus matched consideration and covariates. Purchase must remain a separate outcome. | Cross-sectional intention cannot identify `q_0` or exposure-attributed `q_delta`; intention is not transaction. |
| Engagement | Conditional logistic response among attentive viewers using format, usefulness, quality, entertainment, social propensity, CTA and sponsored-promotion irritation; binary event. | Defined observable action (e.g., click/save/comment), window, opportunity/impression denominator and content attributes; action types kept distinct. | Self-reported engagement and survey agreement are not logged action. Public counts lack person-level denominators and exposure assignment. |

Feature levels are mixed: Phase 1 viewer traits (language, interests, synthetic budget, creator trust, ad tolerance, shopping/research habits, format preferences); creator fields (credibility and category fit); content/item fields (format, language, topic, exposure, sponsorship/disclosure, usefulness/clarity/quality/entertainment/CTA); product fields (category, list/net price, discount, value); and viewer×product scenario features (involvement, risk, familiarity, social propensity and `q_0`). `creator.authenticity_score` exists upstream but is not an explicit Phase 2 predictor. Feature presence in synthetic data is not empirical evidence.

## Evidence landscape

### Academic research

Recent India-focused studies report associations among influencer expertise/credibility, trust, content perceptions and stated purchase intention. A 2026 cross-sectional SEM study reports 370 Gen Z respondents from Tier-1 Indian metros; expertise relates to trust, trust/perception relate to purchase intention, and engagement was not a significant purchase-intention mediator in that study. It is useful for construct hypotheses, but its urban cohort, survey design and intention endpoint do not establish causal effects or broad national behavior. The article says raw data are available from authors on request, which is not the same as a public download ([Frontiers article and data statement](https://www.frontiersin.org/journals/communication/articles/10.3389/fcomm.2026.1830223/full)).

Other studies include a 2026 North India online survey of 102 Gen Z women who had seen beauty influencer endorsements, a 2025 India Gen Z cross-sectional credibility/brand-attitude study, and a 2024 beauty-vlogger study. These point to relevant constructs but remain population-, product- and design-specific. Their exact samples, methods and data access are recorded in the companion inventory; where pages or full text did not expose a detail, it is marked unverified rather than inferred.

### Industry and public reports

The 2024 PwC India Voice of the Consumer report reports a survey base of 1,000 and aggregate social-media discovery, engagement, purchase and influencer-persuasion responses. These are self-reports and aggregate summaries, not a public microdata file or observed platform logs ([report](https://www.pwc.in/assets/pdfs/voice-of-the-consumer-survey-2024india-perspective.pdf)). PwC’s *How India shops online* reports beauty-related influencer and urban/rest-of-India aggregates with bases of 176 and 153; it gives useful context on usage, discovery, trust and discounts, but not a model-ready dataset ([report](https://www.pwc.in/assets/pdfs/how-india-shops-online/download-the-report.pdf)). Google/Kantar’s *Connected Beauty* reports an India beauty-buyer survey of n=1,740, ages 18–45, NCCS A/B, weekly internet users and recent beauty purchasers, collected Q3 2019. It is relevant to online research and YouTube/beauty journeys, but it is old, restricted/proprietary and not representative of all Indian 18–25-year-olds ([report](https://images.assettype.com/afaqs/2020-11/2c394fb6-6972-41c5-91c5-15869fca144b/Google_WPP_KANTAR___Connected_Beauty_Consumer_Report__1__compressed__1_.pdf)).

Quest Sampling advertises an online survey of 1,600 active female cosmetics users aged 18–45 across Tier 1–3 cities and reports price, brand, influencer and purchase topics. The public case page does not expose respondent rows, full questionnaire, detailed sampling/weighting, dates, or reuse terms, so treat as commissioned research summaries rather than an accessible dataset ([case study](https://questsampling.com/the-beauty-shift-study-india-edition/)).

### Dataset conclusion

Public repositories contain a small number of relevant survey files/listings, but discovery should not be confused with access or suitability. The locally audited Zenodo file is the clearest inspectable record. Mendeley listings for four-wave fashion/beauty panel and 391-response Instagram study expose descriptions/sample count but no named files in the retrieved page state. The 391 count is verified as a record claim, but its country, variables and respondent rows are not verified. A listing’s “Download All” control alone is not evidence that a file is publicly obtainable. No dataset found provides compatible exposure, event, offer and individual outcome linkage across the seven stages.

## Model-evidence disposition

The evidence-to-model document gives the complete row-level mapping. Short result:

* **Strongest construct evidence:** creator/source credibility, trust, perceived content value and stated purchase intention, mostly self-reported and cross-sectional.
* **Some contextual evidence:** beauty discovery/research, social channels, online shopping and price/brand considerations, generally reported as aggregate industry survey results.
* **Weak or absent direct evidence:** attention event, exact relevance composite, message-specific trust probability, affordable response under known INR price/budget, conditional consideration, causal intention increment and action-based engagement.
* **Evaluation readiness:** studies could evaluate qualitative construct alignment and directional patterns only after an independent comparison is specified. None can validate the full simulator or its predicted event probabilities as currently documented.

## Access and interpretation rules applied

All source facts are distinguished from author-reported metadata and Trendspell interpretation. No restricted microdata were accessed. No researcher was contacted. Open license labels do not establish consent provenance or compatibility with every downstream use. Demographic/geographic coverage is not inferred from an author’s affiliation. Self-reported engagement, intention, creator trust and actual events remain separate outcomes. International evidence is not treated as Indian evidence; Indian Tier-1/urban results are not generalized to all Indian regions or platforms.

## Sources reviewed

See [`phase_6_1_dataset_inventory.md`](phase_6_1_dataset_inventory.md) and [`phase_6_1_evidence_quality_assessment.md`](phase_6_1_evidence_quality_assessment.md) for source-by-source details and direct source links. Web-access dates are 2026-12-31. Existing local Zenodo files were inspected in the earlier documented Phase 4.1 audit.
