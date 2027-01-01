import math
from decimal import Decimal, localcontext

from ..models.behavioural import BehaviouralFeatures, BehaviouralProbabilities
from ..models.scenario import BehaviouralSimulationInputs
from .parameters import ScenarioParameters


def sigmoid(value: float) -> float:
    """Overflow-safe logistic link."""
    if value >= 0.0:
        tail = math.exp(-value) if value < 746.0 else 0.0
        return 1.0 / (1.0 + tail)
    head = math.exp(value) if value > -746.0 else 0.0
    return head / (1.0 + head)


def _log1p_ratio(numerator: float, denominator: float) -> float:
    """Compute log(1 + numerator / denominator) without overflowing the ratio."""
    if numerator < 0.0 or denominator <= 0.0:
        raise ValueError("log1p ratio requires numerator >= 0 and denominator > 0")
    if numerator == 0.0:
        return 0.0
    if numerator <= denominator:
        return math.log1p(numerator / denominator)
    return math.log(numerator) - math.log(denominator) + math.log1p(denominator / numerator)


def _linear_predictor(terms: tuple[tuple[float, float], ...]) -> float:
    """Sum coefficient-feature products safely, including opposing large terms."""
    products = [coefficient * feature for coefficient, feature in terms]
    if all(math.isfinite(product) for product in products):
        try:
            return math.fsum(products)
        except OverflowError:
            pass
    with localcontext() as context:
        context.prec = 3000
        total = sum(
            Decimal.from_float(coefficient) * Decimal.from_float(feature)
            for coefficient, feature in terms
        )
    try:
        return float(total)
    except OverflowError:
        return math.inf if total > 0 else -math.inf


def calculate_probabilities(
    inputs: BehaviouralSimulationInputs,
    features: BehaviouralFeatures,
    parameters: ScenarioParameters,
) -> BehaviouralProbabilities:
    viewer = inputs.viewer
    content = inputs.content
    f = features
    p = parameters

    eta_a = _linear_predictor(
        (
            (p.beta_a0, 1.0),
            (p.beta_ap, f.platform_match),
            (p.beta_af, f.format_match),
            (p.beta_ae, viewer.ad_tolerance),
            (-p.beta_as, float(content.sponsored) * (1.0 - viewer.ad_tolerance)),
            (p.beta_ax, f.exposure_intensity),
        )
    )
    q_a = sigmoid(eta_a) if content.exposure_opportunity else 0.0

    q_r = sigmoid(_linear_predictor(((p.beta_r0, 1.0), (p.beta_rr, f.relevance_raw))))
    q_t = sigmoid(
        _linear_predictor(
            (
                (p.beta_t0, 1.0),
                (p.beta_tc, viewer_creator_credibility(inputs)),
                (p.beta_tv, viewer.creator_trust),
                (p.beta_tf, f.creator_product_fit),
                (p.beta_td, f.disclosure_clarity),
                (p.beta_ts, float(content.sponsored)),
                (p.beta_tsd, float(content.sponsored) * f.disclosure_clarity),
                (p.beta_tq, f.item_clarity),
            )
        )
    )

    if f.net_price_inr == 0.0:
        q_f = 1.0
    else:
        eta_f = _linear_predictor(
            (
                (p.beta_f0, 1.0),
                (p.beta_fb, _log1p_ratio(f.category_budget_inr, p.budget_reference_inr)),
                (-p.beta_fp, _log1p_ratio(f.net_price_inr, p.price_reference_inr)),
                (
                    -p.beta_fs,
                    viewer.price_sensitivity
                    * _log1p_ratio(
                        f.net_price_inr,
                        max(f.category_budget_inr, p.budget_floor_inr),
                    ),
                ),
                (p.beta_fd, f.discount_fraction),
            )
        )
        q_f = sigmoid(eta_f)

    eta_c = _linear_predictor(
        (
            (p.beta_c0, 1.0), (p.beta_cr, q_r), (p.beta_ct, q_t),
            (p.beta_cf, q_f), (p.beta_ci, f.involvement),
            (p.beta_cb, f.brand_familiarity),
            (p.beta_ch, f.purchase_research_habit),
            (-p.beta_ck, f.perceived_risk), (p.beta_cv, f.product_value),
        )
    )
    q_c_given_a = sigmoid(eta_c)
    q_c = q_a * q_c_given_a

    eta_delta = _linear_predictor(
        (
            (p.beta_delta0, 1.0),
            (p.beta_delta_r, q_r),
            (p.beta_delta_t, q_t),
            (p.beta_delta_f, q_f),
            (p.beta_delta_v, f.product_value),
            (p.beta_delta_b, f.brand_familiarity),
            (p.beta_delta_i, f.involvement),
            (-p.beta_delta_k, f.perceived_risk),
            (
                -p.beta_delta_s,
                viewer.price_sensitivity
                * _log1p_ratio(
                    f.net_price_inr,
                    max(f.category_budget_inr, p.budget_floor_inr),
                ),
            ),
        )
    )
    q_delta = sigmoid(eta_delta)
    q_attributed = q_a * q_c_given_a * (1.0 - inputs.q_0) * q_delta
    q_total = inputs.q_0 + q_attributed

    eta_e = _linear_predictor(
        (
            (p.beta_e0, 1.0),
            (p.beta_ef, f.format_match),
            (p.beta_eu, f.usefulness),
            (p.beta_eq, f.quality),
            (p.beta_eh, f.entertainment),
            (p.beta_es, f.social_engagement_propensity),
            (p.beta_ec, f.call_to_action),
            (-p.beta_ep, float(content.sponsored) * f.promotion_irritation),
        )
    )
    q_e_given_a = sigmoid(eta_e)
    q_e = q_a * q_e_given_a

    return BehaviouralProbabilities(
        attention=q_a,
        relevance=q_r,
        trust=q_t,
        affordability=q_f,
        consideration_given_attention=q_c_given_a,
        consideration=q_c,
        attributed_intention_given_consideration=q_delta,
        exposure_attributed_intention=q_attributed,
        total_intention=q_total,
        engagement_given_attention=q_e_given_a,
        engagement=q_e,
    )


def viewer_creator_credibility(inputs: BehaviouralSimulationInputs) -> float:
    return inputs.creator.credibility_score
