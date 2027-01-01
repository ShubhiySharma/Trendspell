# Skincare content strategy comparison

This is a synthetic model experiment using saved Phase 1 records, the existing provisional `test-example` parameter set, and explicit illustrative viewer inputs. It is not evidence of real-world causal effects, actual purchases, or national representativeness.

## Controlled design

All variants use creator `C001`, the same synthetic skincare product, the saved viewer snapshot, one platform/language, organic status, and identical exposure opportunity/intensity. Only the listed content fields differ from Educational.

- Educational: ingredient education and skin-barrier topics.
- Testimonial-style: product experience and routine-review topics; the model has no testimonial credibility feature, so this label does not add one.
- Promotional: budget-deal and product-promotion topics, stronger CTA and promotion irritation.

The parameter set is a test/teaching fixture, not an empirically calibrated estimate. Sensitivity ranges are omitted because no approved alternate parameter sets exist.

## Expected and sampled outcomes

Expected probability columns show analytic model expectations (the expected values are seed-independent). Sampled rate columns are averaged over all 20 replicates. Expected probabilities and sampled outcome rates are separate; intention is modeled intention, not conversion.

### all (n=150)

| Variant | Attention expected / sampled | Relevance expected | Trust expected | Affordability expected | Consideration expected / sampled | Engagement expected / sampled | Baseline intention expected | Exposure-attributed intention expected | Total intention expected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| educational | 0.4358 / 0.4563 | 0.4108 | 0.6684 | 0.2919 | 0.1777 / 0.1873 | 0.1272 / 0.1350 | 0.2000 | 0.0395 | 0.2395 |
| testimonial | 0.4358 / 0.4563 | 0.3947 | 0.6710 | 0.2919 | 0.1762 / 0.1853 | 0.1298 / 0.1387 | 0.2000 | 0.0390 | 0.2390 |
| promotional | 0.4358 / 0.4563 | 0.3737 | 0.6597 | 0.2919 | 0.1731 / 0.1800 | 0.1248 / 0.1313 | 0.2000 | 0.0379 | 0.2379 |

### price-sensitivity-high (n=46)

| Variant | Attention expected / sampled | Relevance expected | Trust expected | Affordability expected | Consideration expected / sampled | Engagement expected / sampled | Baseline intention expected | Exposure-attributed intention expected | Total intention expected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| educational | 0.4394 / 0.4663 | 0.4168 | 0.6740 | 0.2895 | 0.1793 / 0.2054 | 0.1301 / 0.1511 | 0.2000 | 0.0395 | 0.2395 |
| testimonial | 0.4394 / 0.4663 | 0.4005 | 0.6766 | 0.2895 | 0.1778 / 0.2033 | 0.1327 / 0.1522 | 0.2000 | 0.0390 | 0.2390 |
| promotional | 0.4394 / 0.4663 | 0.3795 | 0.6654 | 0.2895 | 0.1746 / 0.1967 | 0.1277 / 0.1467 | 0.2000 | 0.0379 | 0.2379 |

### price-sensitivity-complement (n=104)

| Variant | Attention expected / sampled | Relevance expected | Trust expected | Affordability expected | Consideration expected / sampled | Engagement expected / sampled | Baseline intention expected | Exposure-attributed intention expected | Total intention expected |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| educational | 0.4342 / 0.4519 | 0.4082 | 0.6658 | 0.2930 | 0.1769 / 0.1793 | 0.1260 / 0.1279 | 0.2000 | 0.0395 | 0.2395 |
| testimonial | 0.4342 / 0.4519 | 0.3921 | 0.6685 | 0.2930 | 0.1755 / 0.1774 | 0.1285 / 0.1327 | 0.2000 | 0.0390 | 0.2390 |
| promotional | 0.4342 / 0.4519 | 0.3710 | 0.6572 | 0.2930 | 0.1724 / 0.1726 | 0.1236 / 0.1245 | 0.2000 | 0.0379 | 0.2379 |

## Interpretation limits

## Pairwise estimator definitions

Expected probability contrasts compare analytic expected probabilities and remain separate from sampled outcomes. For a sampled metric, each arm's displayed point estimate is its mean sampled rate across all 20 replicates. Within each replicate, the treatment-minus-baseline rate difference uses the same viewer segment and paired CRN draws; the reported paired point estimate is the mean of those replicate-level differences. Its MCSE is the sample standard deviation of those paired differences divided by the square root of 20. No independent-arm standard errors are used.

For example, overall Educational → Testimonial-style sampled engagement is 13.50% → 13.87%, a paired mean difference of +0.37 percentage points; its paired MCSE is about 0.10 percentage points. The earlier replicate-0-only difference was +0.67 points and is not the reported estimator. MCSE describes simulation noise for these sampled outcomes, not coefficient uncertainty, empirical uncertainty, or a confidence interval. Small differences should be read descriptively under this one provisional parameter set.

Comparisons use the same synthetic viewers and stage-level common random draws. Viewer-specific baseline intention, platform match, category involvement, risk, familiarity, and social propensity were assigned explicit illustrative values as recorded in the snapshot source description.
