# Phase 6.1 — Evidence gap analysis

**Status:** Research-only assessment, 31 December 2026. Existing equations and parameters remain unchanged.

| Gap | What is missing and why it matters | Evidence that could address it | Public evidence outlook / future participant research |
|---|---|---|---|
| Attention event and denominator | No India source links eligible exposures to a defined attention/view event. Without opportunity and non-attenders, an attention probability is not identified. | Privacy-safe impression/view logs or randomized exposure study with platform/format and watch/hold definitions. | Public open person-level logs seem unlikely; platform aggregate reports are not enough. A future authorized study or partner data may be needed. No recruitment now. |
| Feature-valid relevance | Topic, language, format and usefulness are generated inputs; current evidence mostly uses generic content quality/informativeness. | Item-level content coding plus respondent-specific need/relevance ratings across languages, formats and topics. | Some public surveys may supply construct items, but exact linked fields are rare. Original measures likely needed for direct mapping. |
| Trust decomposition | Creator credibility, prior viewer trust and trust in a particular sponsored recommendation are conflated in available studies. Disclosure and creator-product fit lack linked variation. | Repeated/crossed named creator and product stimuli; baseline creator trust and item-specific credibility/trust; explicit disclosure conditions. | Published constructs can inform design. Direct coefficient data unlikely without new study or suitable proprietary data. |
| Affordability function | Synthetic monthly discretionary budget and category spend share lack empirical linkage to item-level price/discount and affordability response. | Exact INR price and net price, category budget proxy, purchase/choice or affordability response across experimentally varied prices and discounts. | Household spending surveys are contextual, not individual category purchase willingness. Original linked data likely needed. |
| Consideration outcome | `consideration` is a distinct sampled branch but most sources measure intention, attitudes or research behaviors. | Defined product-level “considered” outcome after exposure with attention status and predictors. | Could be measured in an appropriately designed future study; not available in reviewed open datasets. |
| Baseline and attributable intention | External `q_0` and conditional `q_delta` require pre/post product-specific measures and a comparison strategy. Cross-sectional intention cannot separate baseline from exposure increment. | Pre-registered baseline/post intention horizon and randomized content/no-content or defensible matched comparison. | Existing studies support construct vocabulary only. Original designed data likely necessary for attribution. |
| Engagement endpoint | Model’s Bernoulli event is unspecified as one action, while real platform engagement has different actions and windows. | Separate defined click/save/comment/share outcomes, eligible viewer denominator, platform, exposure and timing. | Public post counts are weak ecological evidence. Direct logs or future authorized study likely required. |
| Population and heterogeneity | Evidence clusters in online, urban, active beauty/influencer users; little compatible rural, regional-language, socioeconomic and age 18–25 coverage. | Multi-region/urban-rural sampling, language equivalence and design weights; creator/platform/category strata. | Official access/digital-use reports can contextualize but not resolve behavior. Representative participant data may be needed for generalization. |
| Platform and format effects | Short- vs long-form, platform, language and content style are often reported broadly or separately. | Within-person or randomized comparable stimuli across platforms/formats/languages, with platform-specific outcome definitions. | Open public data unlikely to provide controlled comparable exposure. |
| Actual purchase and product quality | Self-report intent cannot represent transaction; perceived product effectiveness and risk are product-specific. | Linked purchase with product/SKU, amount, return/cancellation and time window; separate claims, quality and safety perceptions. | Public survey summaries offer context; actual linked outcome likely requires authorized partner or original study. |
| Parameter uncertainty and external validation | No compatible dataset, cross-validation sample or independent prediction target. Provisional coefficients are unvalidated. | New dataset split by participant and creator/content, pre-specified metrics and calibration checks; independent holdout. | Not resolvable from published aggregate path coefficients. |

## Variables with weak or missing support

Weakly supported by adjacent Indian constructs: `creator_credibility`, `creator_trust`, `usefulness`, `content_quality`, `entertainment`, exposure frequency, broad purchase intention, and price sensitivity as a survey concept. Even these lack direct mappings to exact feature scales and conditional outcomes.

Currently unsupported as direct empirical quantities: platform/format-match attention effects; `topic_need_match`; viewer-specific language/format match effects; disclosure clarity × sponsorship; creator-product fit; item clarity conditional trust; synthetic monthly discretionary budget and `spend_share`; price/budget response curve and reference constants; conditional consideration; baseline `q_0` probability and exposure-attributed `q_delta`; and binary engagement probability conditional on opportunity. The absence of direct evidence does not show that an effect is zero; it shows that the current numeric setting is provisional.

## Minimum evidence needed before any coefficient estimation

1. A written estimand and outcome definition for one stage, plus the applicable audience and time horizon.
2. Observations at the unit required by the model (viewer×content, viewer×creator, or viewer×product), with IDs/cluster structure and exposure/opportunity information.
3. Actual item wording/coding, treatment assignment, data collection dates, missingness, sampling and population coverage.
4. Enough independent creators, content items, products, price/disclosure conditions and outcome events to identify effects beyond respondent count.
5. Legal/ethical data-use and release terms established before processing. Phase 4 dependencies remain separately gated.

## What this audit does not initiate

It does not recommend or start participant recruitment, contact researchers, request restricted data, or access PLFS/MoSPI microdata. It does not authorize Phase 4 external activities. It does not treat simulated viewers, literature coefficients or synthetic scenarios as empirical observations.
