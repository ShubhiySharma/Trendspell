import math
import random

import pytest
from pydantic import ValidationError

from trendspell.behavioural import (
    ScenarioParameters,
    aggregate_responses,
    calculate_probabilities,
    prepare_features,
    simulate_population,
    simulate_viewer,
)
from trendspell.behavioural.decisions import _stage_seed
from trendspell.models.behavioural import BehaviouralFeatures
from trendspell.models.content import ContentItem, Product
from trendspell.models.creator import Creator
from trendspell.models.experiment import (
    ExperimentDefinition,
    ScenarioVariant,
    SegmentDefinition,
    SUPPORTED_FEATURE_MAPPING_VERSION,
    ViewerInputRecord,
    ViewerInputSnapshot,
)
from trendspell.models.scenario import BehaviouralSimulationInputs
from trendspell.models.viewer import Viewer
from trendspell.experiments.pairing import stage_uniform, stage_uniforms
from trendspell.experiments.runner import run_experiment
from trendspell.experiments.segments import segment_member_ids
from trendspell.experiments.sensitivity import run_sensitivity
from trendspell.experiments.comparisons import contrast as make_contrast
from trendspell.experiments.definitions import validate_experiment_definition
from trendspell.experiments.resolution import resolve_inputs


def make_parameters(**updates) -> ScenarioParameters:
    values = {
        "parameter_set_id": "test-example",
        "model_version": "test-v1",
        "spend_share": 0.10,
        "budget_reference_inr": 1.0,
        "price_reference_inr": 1.0,
        "budget_floor_inr": 1.0,
        "relevance_weight_topic": 0.4,
        "relevance_weight_language": 0.2,
        "relevance_weight_format": 0.2,
        "relevance_weight_usefulness": 0.2,
        "beta_a0": -1.0,
        "beta_ap": 0.5,
        "beta_af": 0.5,
        "beta_ae": 0.2,
        "beta_as": 0.3,
        "beta_ax": 0.0,
        "beta_r0": -1.0,
        "beta_rr": 2.0,
        "beta_t0": -1.0,
        "beta_tc": 1.0,
        "beta_tv": 0.8,
        "beta_tf": 0.4,
        "beta_td": 0.2,
        "beta_ts": -0.2,
        "beta_tsd": 0.1,
        "beta_tq": 0.3,
        "beta_f0": 0.0,
        "beta_fb": 0.2,
        "beta_fp": 0.3,
        "beta_fs": 0.2,
        "beta_fd": 0.2,
        "beta_c0": -2.0,
        "beta_cr": 1.0,
        "beta_ct": 0.8,
        "beta_cf": 0.5,
        "beta_ci": 0.4,
        "beta_cb": 0.2,
        "beta_ch": 0.2,
        "beta_ck": 0.3,
        "beta_cv": 0.3,
        "beta_delta0": -2.0,
        "beta_delta_r": 0.5,
        "beta_delta_t": 0.5,
        "beta_delta_f": 0.5,
        "beta_delta_v": 0.5,
        "beta_delta_b": 0.2,
        "beta_delta_i": 0.3,
        "beta_delta_k": 0.5,
        "beta_delta_s": 0.1,
        "beta_e0": -2.0,
        "beta_ef": 0.4,
        "beta_eu": 0.3,
        "beta_eq": 0.4,
        "beta_eh": 0.2,
        "beta_es": 0.2,
        "beta_ec": 0.3,
        "beta_ep": 0.4,
    }
    values.update(updates)
    return ScenarioParameters(**values)


def make_viewer(viewer_id: str = "V001") -> Viewer:
    return Viewer(
        viewer_id=viewer_id,
        age=21,
        state_or_region="Pune, Maharashtra",
        city_type="Tier 1",
        preferred_language="English",
        understood_languages=["English", "Hindi"],
        interests=["Skincare", "Beauty", "Wellness"],
        monthly_discretionary_budget=4000.0,
        price_sensitivity=0.6,
        creator_trust=0.6,
        ad_tolerance=0.6,
        shopping_frequency="Monthly",
        product_preferences=["Skincare"],
        purchase_research_habit="Medium",
        discount_responsiveness=0.5,
        content_format_preferences=["Reels"],
    )


def make_creator() -> Creator:
    return Creator(
        creator_id="C001",
        niche="Skincare",
        sub_niche="Daily care",
        platform="Instagram",
        follower_range="Micro",
        content_languages=["English"],
        primary_language="English",
        content_style="Educational",
        content_formats=["Reels"],
        sponsorship_frequency="Occasional",
        audience_age_range=(18, 25),
        audience_location_type="Mixed",
        audience_interests=["Skincare"],
        credibility_score=0.7,
        authenticity_score=0.8,
        brand_category_fit={"Skincare": 0.8},
    )


def make_content(exposure_opportunity: bool = True) -> ContentItem:
    return ContentItem(
        content_id="X001",
        format="Reels",
        languages=["English"],
        topic_terms=["Skincare", "Beauty"],
        exposure_opportunity=exposure_opportunity,
        exposure_intensity=0.5,
        sponsored=True,
        disclosure_clarity=0.8,
        usefulness=0.7,
        clarity=0.8,
        quality=0.8,
        entertainment=0.6,
        call_to_action=0.7,
        promotion_irritation=0.3,
    )


def make_product(**updates) -> Product:
    values = {
        "product_id": "P001",
        "brand_id": "B001",
        "category": "Skincare",
        "price_inr": 1000.0,
        "discount_inr": 100.0,
        "product_value": 0.7,
    }
    values.update(updates)
    return Product(**values)


def make_inputs(
    viewer_id: str = "V001",
    exposure_opportunity: bool = True,
    q_0: float = 0.2,
    product: Product | None = None,
) -> BehaviouralSimulationInputs:
    return BehaviouralSimulationInputs(
        scenario_id="scenario-1",
        viewer=make_viewer(viewer_id),
        creator=make_creator(),
        content=make_content(exposure_opportunity),
        product=product or make_product(),
        platform_match=0.9,
        category_involvement=0.7,
        perceived_risk=0.4,
        brand_familiarity=0.3,
        social_engagement_propensity=0.5,
        q_0=q_0,
    )


def worked_features() -> BehaviouralFeatures:
    return BehaviouralFeatures(
        topic_need_match=0.8,
        language_match=1.0,
        format_match=0.8,
        relevance_raw=0.82,
        platform_match=0.9,
        exposure_intensity=0.5,
        creator_product_fit=0.8,
        disclosure_clarity=0.8,
        item_clarity=0.8,
        usefulness=0.7,
        quality=0.8,
        entertainment=0.6,
        involvement=0.7,
        brand_familiarity=0.3,
        purchase_research_habit=0.5,
        perceived_risk=0.4,
        product_value=0.7,
        social_engagement_propensity=0.5,
        call_to_action=0.7,
        promotion_irritation=0.3,
        category_budget_inr=400.0,
        net_price_inr=900.0,
        discount_fraction=0.1,
        price_budget_ratio=2.25,
    )


def test_probabilities_are_bounded_and_match_worked_example() -> None:
    parameters = make_parameters()
    inputs = make_inputs()
    probabilities = calculate_probabilities(inputs, worked_features(), parameters)
    for value in probabilities.model_dump().values():
        assert 0.0 <= value <= 1.0
    assert probabilities.attention == pytest.approx(0.462570, abs=1e-5)
    assert probabilities.relevance == pytest.approx(0.654753, abs=1e-5)
    assert probabilities.trust == pytest.approx(0.685680, abs=1e-5)
    assert probabilities.affordability == pytest.approx(0.276, abs=0.002)
    assert probabilities.consideration_given_attention == pytest.approx(0.467886, abs=1e-5)
    assert probabilities.attributed_intention_given_consideration == pytest.approx(
        0.300, abs=0.002
    )
    assert probabilities.engagement_given_attention == pytest.approx(0.301535, abs=1e-5)
    assert probabilities.total_intention == pytest.approx(0.252, abs=0.002)


def test_invalid_product_and_baseline_intention_are_rejected() -> None:
    with pytest.raises(ValidationError):
        make_product(price_inr=10.0, discount_inr=11.0)
    with pytest.raises(ValidationError):
        make_product(price_inr=-1.0, discount_inr=0.0)
    with pytest.raises(ValidationError):
        make_inputs(q_0=1.01)
    with pytest.raises(ValidationError):
        make_parameters(budget_reference_inr=0.0)
    with pytest.raises(ValidationError):
        make_parameters(price_reference_inr=0.0)
    with pytest.raises(ValidationError):
        make_parameters(budget_floor_inr=0.0)
    with pytest.raises(ValidationError):
        make_parameters(spend_share=1.01)
    with pytest.raises(ValidationError):
        make_parameters(relevance_weight_topic=0.8)
    parameter_values = make_parameters().model_dump()
    del parameter_values["beta_a0"]
    with pytest.raises(ValidationError):
        ScenarioParameters(**parameter_values)
    with pytest.raises(ValidationError):
        make_parameters(provisional=False)
    input_values = make_inputs().model_dump()
    del input_values["q_0"]
    with pytest.raises(ValidationError):
        BehaviouralSimulationInputs(**input_values)


def test_zero_price_is_fully_affordable_and_zero_budget_is_safe() -> None:
    parameters = make_parameters(spend_share=0.0)
    zero_price = make_inputs(product=make_product(price_inr=0.0, discount_inr=0.0))
    zero_price_probabilities = calculate_probabilities(
        zero_price, prepare_features(zero_price, parameters), parameters
    )
    assert zero_price_probabilities.affordability == 1.0

    positive_price = make_inputs(product=make_product(price_inr=100.0, discount_inr=0.0))
    positive_price_features = prepare_features(positive_price, parameters)
    assert positive_price_features.category_budget_inr == 0.0
    assert math.isfinite(positive_price_features.price_budget_ratio)
    positive_price_probabilities = calculate_probabilities(
        positive_price, positive_price_features, parameters
    )
    assert 0.0 <= positive_price_probabilities.affordability <= 1.0

    fully_discounted = make_inputs(
        product=make_product(price_inr=100.0, discount_inr=100.0)
    )
    fully_discounted_probabilities = calculate_probabilities(
        fully_discounted, prepare_features(fully_discounted, parameters), parameters
    )
    assert fully_discounted_probabilities.affordability == 1.0


def test_affordability_logarithms_remain_finite_for_tiny_positive_references() -> None:
    inputs = make_inputs(product=make_product(price_inr=100.0, discount_inr=0.0))
    parameters = make_parameters(
        budget_reference_inr=1e-320,
        price_reference_inr=1e-320,
        budget_floor_inr=1e-320,
    )
    features = prepare_features(inputs, parameters)
    probabilities = calculate_probabilities(inputs, features, parameters)
    assert math.isfinite(features.price_budget_ratio)
    assert 0.0 <= probabilities.affordability <= 1.0
    assert 0.0 <= probabilities.total_intention <= 1.0


def test_opposing_large_linear_predictor_terms_do_not_create_nan() -> None:
    viewer = make_viewer().model_copy(
        update={"monthly_discretionary_budget": 1000.0}
    )
    inputs = make_inputs(product=make_product(price_inr=100.0, discount_inr=0.0)).model_copy(
        update={"viewer": viewer}
    )
    parameters = make_parameters(
        spend_share=0.1, budget_reference_inr=1.0, price_reference_inr=1.0,
        beta_fb=1e308, beta_fp=1e308,
    )
    probabilities = calculate_probabilities(
        inputs, prepare_features(inputs, parameters), parameters
    )
    assert 0.0 <= probabilities.affordability <= 1.0
    assert all(
        math.isfinite(value)
        for value in probabilities.model_dump().values()
    )


def test_unrepresentable_price_budget_ratio_fails_explicitly() -> None:
    inputs = make_inputs(product=make_product(price_inr=1e308, discount_inr=0.0)).model_copy(
        update={"viewer": make_viewer().model_copy(update={"monthly_discretionary_budget": 0.0})}
    )
    parameters = make_parameters(spend_share=0.0, budget_floor_inr=5e-324)
    with pytest.raises(ValueError, match="exceeds finite floating-point range"):
        prepare_features(inputs, parameters)


def test_attention_structurally_gates_consideration_and_engagement() -> None:
    inputs = make_inputs(exposure_opportunity=False, q_0=0.4)
    response = simulate_viewer(inputs, make_parameters(), seed=11)
    assert response.probabilities.attention == 0.0
    assert response.probabilities.consideration == 0.0
    assert response.probabilities.engagement == 0.0
    assert not response.attention
    assert not response.consideration
    assert not response.engagement
    assert response.probabilities.total_intention == pytest.approx(0.4)


def test_consideration_gates_attributed_intention_and_preserves_baseline() -> None:
    inputs = make_inputs(q_0=1.0)
    response = simulate_viewer(inputs, make_parameters(beta_c0=-1000.0), seed=11)
    assert response.baseline_intention
    assert response.probabilities.exposure_attributed_intention == 0.0
    assert response.total_intention
    assert response.probabilities.total_intention == 1.0

    no_consideration = simulate_viewer(
        make_inputs(q_0=0.0), make_parameters(beta_c0=-1000.0), seed=11
    )
    assert not no_consideration.consideration
    assert not no_consideration.exposure_attributed_intention
    assert no_consideration.probabilities.total_intention == 0.0


def test_engagement_can_occur_without_consideration() -> None:
    response = simulate_viewer(
        make_inputs(q_0=0.0),
        make_parameters(beta_a0=1000.0, beta_c0=-1000.0, beta_e0=1000.0),
        seed=11,
    )
    assert response.attention
    assert not response.consideration
    assert response.engagement


def test_seed_is_repeatable_and_independent_of_viewer_order() -> None:
    parameters = make_parameters()
    first = make_inputs("V001")
    second = make_inputs("V002")
    forward = simulate_population([first, second], parameters, seed=2026)
    reverse = simulate_population([second, first], parameters, seed=2026)
    forward_by_id = {response.viewer_id: response for response in forward}
    reverse_by_id = {response.viewer_id: response for response in reverse}
    assert forward_by_id == reverse_by_id
    assert simulate_viewer(first, parameters, seed=2026) == forward_by_id["V001"]


def test_stage_uniforms_pair_treatment_variants_and_preserve_default_path() -> None:
    parameters = make_parameters(beta_a0=1000.0, beta_c0=1000.0, beta_e0=1000.0)
    inputs = make_inputs(q_0=0.0)
    uniforms = {
        "attention": 0.2,
        "consideration": 0.3,
        "engagement": 0.4,
        "baseline-intention": 0.5,
        "attributed-intention": 0.6,
    }
    paired_a = simulate_viewer(inputs, parameters, seed=22, stage_uniforms=uniforms)
    variant_inputs = inputs.model_copy(update={"scenario_id": "variant-b"})
    paired_b = simulate_viewer(
        variant_inputs, parameters, seed=999, stage_uniforms=uniforms
    )
    assert (paired_a.attention, paired_a.consideration, paired_a.engagement) == (
        paired_b.attention,
        paired_b.consideration,
        paired_b.engagement,
    )
    default = simulate_viewer(inputs, parameters, seed=22)
    assert default == simulate_viewer(inputs, parameters, seed=22, stage_uniforms=None)


@pytest.mark.parametrize("bad_uniform", [-0.01, 1.0, math.nan, math.inf])
def test_stage_uniforms_reject_invalid_values(bad_uniform: float) -> None:
    uniforms = {
        "attention": bad_uniform,
        "consideration": 0.2,
        "engagement": 0.3,
        "baseline-intention": 0.4,
        "attributed-intention": 0.5,
    }
    with pytest.raises(ValueError, match="finite and in \\[0, 1\\)"):
        simulate_viewer(make_inputs(), make_parameters(), seed=1, stage_uniforms=uniforms)


def test_non_string_stage_uniform_keys_and_boolean_uniforms_are_rejected() -> None:
    uniforms = {
        "attention": 0.1,
        "consideration": 0.2,
        "engagement": 0.3,
        "baseline-intention": 0.4,
        "attributed-intention": 0.5,
        1: 0.6,
    }
    with pytest.raises(ValueError, match="keys must be stage-name strings"):
        simulate_viewer(make_inputs(), make_parameters(), seed=1, stage_uniforms=uniforms)
    uniforms.pop(1)
    uniforms["attention"] = True
    with pytest.raises(ValueError, match="finite and in \\[0, 1\\)"):
        simulate_viewer(make_inputs(), make_parameters(), seed=1, stage_uniforms=uniforms)


def test_omitted_stage_uniforms_keep_legacy_hash_seed_decisions() -> None:
    inputs, parameters, seed = make_inputs(q_0=0.37), make_parameters(), 811
    response = simulate_viewer(inputs, parameters, seed)
    p = response.probabilities
    ids = (
        seed, inputs.scenario_id, inputs.viewer.viewer_id,
        inputs.creator.creator_id, inputs.content.content_id, inputs.product.product_id,
    )

    def legacy_draw(probability: float, stage: str) -> bool:
        return random.Random(_stage_seed(*ids, stage)).random() < probability

    attention = legacy_draw(p.attention, "attention")
    consideration = attention and legacy_draw(p.consideration_given_attention, "consideration")
    engagement = attention and legacy_draw(p.engagement_given_attention, "engagement")
    baseline = legacy_draw(inputs.q_0, "baseline-intention")
    attributed = (
        attention and consideration and not baseline
        and legacy_draw(p.attributed_intention_given_consideration, "attributed-intention")
    )
    assert (response.attention, response.consideration, response.engagement) == (
        attention, consideration, engagement
    )
    assert response.baseline_intention == baseline
    assert response.exposure_attributed_intention == attributed


def test_aggregation_separates_expected_probabilities_and_sample_rates() -> None:
    parameters = make_parameters()
    responses = simulate_population(
        [make_inputs("V001"), make_inputs("V002")], parameters, seed=4
    )
    summary = aggregate_responses(responses)
    assert summary.viewer_count == 2
    total_attention_probability = sum(r.probabilities.attention for r in responses)
    expected_attentive_relevance = sum(
        r.probabilities.attention * r.probabilities.relevance for r in responses
    ) / total_attention_probability
    assert summary.average_relevance_probability == pytest.approx(
        expected_attentive_relevance
    )
    assert summary.baseline_intention_probability_expected == pytest.approx(0.2)
    assert 0.0 <= summary.total_intention_probability_expected <= 1.0


def test_empty_aggregation_returns_zero_summaries() -> None:
    summary = aggregate_responses([])
    assert summary.viewer_count == 0
    assert summary.attention_rate_sampled == 0.0
    assert summary.average_relevance_probability == 0.0
    assert summary.total_intention_probability_expected == 0.0


def test_missing_creator_product_fit_is_rejected() -> None:
    inputs = make_inputs()
    creator = inputs.creator.model_copy(update={"brand_category_fit": {}})
    inputs = inputs.model_copy(update={"creator": creator})
    with pytest.raises(ValueError, match="brand_category_fit is missing"):
        prepare_features(inputs, make_parameters())


def test_blank_topic_terms_are_rejected() -> None:
    with pytest.raises(ValidationError):
        make_content().__class__(
            **{**make_content().model_dump(), "topic_terms": ["   "]}
        )


def make_viewer_record(viewer_id: str, *, price_sensitivity: float) -> ViewerInputRecord:
    viewer = make_viewer(viewer_id).model_copy(
        update={"price_sensitivity": price_sensitivity}
    )
    return ViewerInputRecord.from_inputs(
        viewer,
        platform_match=0.8,
        category_involvement=0.7,
        perceived_risk=0.2,
        brand_familiarity=0.3,
        social_engagement_propensity=0.6,
        q_0=0.2,
    )


def make_experiment(*, replicate_count: int = 2) -> ExperimentDefinition:
    snapshot = ViewerInputSnapshot(
        snapshot_id="snapshot-v1",
        snapshot_version=1,
        feature_mapping_version=SUPPORTED_FEATURE_MAPPING_VERSION,
        source_description="test fixture from explicit Phase 1 viewer records",
        records=(
            make_viewer_record("V001", price_sensitivity=0.8),
            make_viewer_record("V002", price_sensitivity=0.2),
        ),
    )
    baseline = ScenarioVariant(
        variant_id="A", label="Reels", creator=make_creator(),
        content=make_content(), product=make_product(),
    )
    treatment = ScenarioVariant(
        variant_id="B", label="Long form", creator=make_creator(),
        content=make_content().__class__(
            **{**make_content().model_dump(), "format": "Long-form video"}
        ),
        product=make_product(), declared_changed_fields=("content.format",),
    )
    high = SegmentDefinition(
        segment_id="high-price-sensitivity", label="High price sensitivity",
        field="price_sensitivity", operator="ge", value=0.7, version="segment-v1",
    )
    low = high.model_copy(update={
        "segment_id": "lower-price-sensitivity", "label": "Below threshold", "negate": True
    })
    return ExperimentDefinition(
        experiment_id="exp-format", version="1", viewer_snapshot=snapshot,
        variants=(baseline, treatment), parameter_set_id="test-example",
        master_seed=101, replicate_count=replicate_count, baseline_variant_id="A",
        randomization_policy_version="crn-v1",
        segments=(high, low), small_segment_threshold=2,
    )


def test_snapshot_is_versioned_complete_and_immutable() -> None:
    record = make_viewer_record("V001", price_sensitivity=0.6)
    snapshot = ViewerInputSnapshot(
        snapshot_id="s1", snapshot_version=1,
        feature_mapping_version=SUPPORTED_FEATURE_MAPPING_VERSION, source_description="test",
        records=(record,),
    )
    original = snapshot.records[0].viewer.interests.copy()
    resolved_copy = snapshot.records[0].viewer
    resolved_copy.interests.append("Mutated outside snapshot")
    assert snapshot.records[0].viewer.interests == original
    assert len(snapshot.content_hash) == 64
    reordered = ViewerInputSnapshot(
        snapshot_id="s1", snapshot_version=1,
        feature_mapping_version=SUPPORTED_FEATURE_MAPPING_VERSION,
        source_description="test", records=tuple(reversed(snapshot.records)),
    )
    assert reordered.content_hash == snapshot.content_hash
    with pytest.raises(ValidationError):
        ViewerInputSnapshot(
            snapshot_id="s2", snapshot_version=2,
            feature_mapping_version=SUPPORTED_FEATURE_MAPPING_VERSION,
            source_description="unsupported", records=(record,),
        )
    with pytest.raises(ValidationError):
        ViewerInputRecord(
            viewer_id="V001", viewer_json=make_viewer().model_dump_json(),
            platform_match=0.5, category_involvement=0.5, perceived_risk=0.5,
            brand_familiarity=0.5, social_engagement_propensity=0.5,
        )


def test_crn_keys_are_variant_independent_but_viewer_stage_and_replicate_specific() -> None:
    draws = stage_uniforms("experiment", "seed:3", "V001")
    assert draws == stage_uniforms("experiment", "seed:3", "V001")
    assert draws["attention"] == stage_uniform(
        "experiment", "seed:3", "V001", "attention"
    )
    assert draws != stage_uniforms("experiment", "seed:3", "V002")
    assert draws != stage_uniforms("experiment", "seed:4", "V001")
    assert len(set(draws.values())) == len(draws)
    assert stage_uniform("experiment", "seed:3", "V001", "attention") != stage_uniform(
        "experiment", "seed:3", "V001", "engagement"
    )


def test_segments_and_complements_are_disjoint_and_include_all_viewers() -> None:
    experiment = make_experiment()
    high, low = experiment.segments
    records = experiment.viewer_snapshot.records
    high_ids = segment_member_ids(high, records)
    low_ids = segment_member_ids(low, records)
    all_ids = {record.viewer_id for record in records}
    assert high_ids.isdisjoint(low_ids)
    assert high_ids | low_ids == all_ids
    assert len(high_ids) == len(low_ids) == 1
    empty = high.model_copy(update={"value": 2.0})
    assert segment_member_ids(empty, records) == frozenset()
    interests = SegmentDefinition(
        segment_id="beauty-interest", label="Beauty interest", field="interests",
        operator="contains_any", value=("beauty",), version="segment-v1",
    )
    assert segment_member_ids(interests, records) == all_ids
    all_interests = interests.model_copy(
        update={"operator": "contains_all", "value": ("skincare", "wellness")}
    )
    assert segment_member_ids(all_interests, records) == all_ids


def test_experiment_run_is_paired_deterministic_and_reports_correct_denominators() -> None:
    experiment = make_experiment(replicate_count=3)
    parameters = make_parameters(beta_a0=1000.0, beta_c0=1000.0, beta_e0=1000.0)
    # Parameter-set identity is explicit; no coefficients are supplied by Phase 3.
    experiment = experiment.model_copy(update={"parameter_set_id": parameters.parameter_set_id})
    first = run_experiment(experiment, parameters)
    second = run_experiment(experiment, parameters)
    assert first == second
    reversed_experiment = experiment.model_copy(update={"variants": tuple(reversed(experiment.variants))})
    reversed_result = run_experiment(reversed_experiment, parameters)
    first_by_variant = {
        (item.variant_id, item.replicate_id): item.metrics
        for item in next(s for s in first.segments if s.segment_id == "all").variants
    }
    reverse_by_variant = {
        (item.variant_id, item.replicate_id): item.metrics
        for item in next(s for s in reversed_result.segments if s.segment_id == "all").variants
    }
    assert first_by_variant == reverse_by_variant
    all_result = next(segment for segment in first.segments if segment.segment_id == "all")
    assert len(all_result.variants) == 6
    a = all_result.variants[0].metrics
    b = all_result.variants[3].metrics
    assert a.viewer_count == 2
    assert a.expected_attentive_count == pytest.approx(2.0)
    assert a.attention_rate_sampled == 1.0
    assert a.consideration_rate_sampled == 1.0
    assert a.engagement_rate_sampled == 1.0
    assert a.consideration_probability_expected == pytest.approx(1.0)
    contrast = first.contrasts["all:A->B"]
    attention = next(item for item in contrast if item.metric == "attention_probability_expected")
    assert attention.denominator_viewer_count == 2
    relevance = next(item for item in contrast if item.metric == "relevance_probability_expected")
    assert relevance.denominator_kind == "expected_attention"
    assert relevance.baseline_expected_attentive_count == pytest.approx(2.0)
    assert relevance.treatment_expected_attentive_count == pytest.approx(2.0)
    assert attention.percentage_point_difference == pytest.approx(
        100.0 * (attention.treatment - attention.baseline)
    )
    assert b.viewer_count == 2
    assert any(segment.empty for segment in first.segments) is False
    sampled_attention = next(item for item in contrast if item.metric == "attention_rate_sampled")
    assert sampled_attention.sampled_paired_difference_mcse is not None
    assert all(segment.small_segment for segment in first.segments if segment.segment_id != "all")
    high_segment = next(segment for segment in first.segments if segment.segment_id == "high-price-sensitivity")
    assert high_segment.selected_population_count == 2
    assert high_segment.member_count == 1
    assert high_segment.excluded_count == 1
    assert "content.format='Reels' -> 'Long-form video'" in first.explanation
    assert "content.quality" in first.explanation


def test_viewer_order_does_not_change_hash_or_aggregate_results() -> None:
    experiment = make_experiment(replicate_count=3)
    parameters = make_parameters()
    original = run_experiment(experiment, parameters)
    reordered_snapshot = experiment.viewer_snapshot.model_copy(
        update={"records": tuple(reversed(experiment.viewer_snapshot.records))}
    )
    reordered_experiment = experiment.model_copy(update={"viewer_snapshot": reordered_snapshot})
    reordered = run_experiment(reordered_experiment, parameters)
    assert original.viewer_snapshot_hash == reordered.viewer_snapshot_hash
    assert original.contrasts == reordered.contrasts
    for segment_id in ("all", *(segment.segment_id for segment in experiment.segments)):
        left = next(segment for segment in original.segments if segment.segment_id == segment_id)
        right = next(segment for segment in reordered.segments if segment.segment_id == segment_id)
        assert left == right


def test_mcse_matches_replicate_level_mean_of_paired_viewer_differences() -> None:
    experiment = make_experiment(replicate_count=7)
    parameters = make_parameters()
    result = run_experiment(experiment, parameters)
    replicate_differences = []
    baseline = next(v for v in experiment.variants if v.variant_id == "A")
    treatment = next(v for v in experiment.variants if v.variant_id == "B")
    records = sorted(experiment.viewer_snapshot.records, key=lambda record: record.viewer_id)
    for replicate_id in range(experiment.replicate_count):
        viewer_differences = []
        shared_seed_key = f"{experiment.master_seed}:{replicate_id}"
        for record in records:
            uniforms = stage_uniforms(
                experiment.experiment_id, shared_seed_key, record.viewer_id,
                experiment.randomization_policy_version,
            )
            a = simulate_viewer(
                resolve_inputs(experiment.experiment_id, record, baseline),
                parameters, experiment.master_seed, stage_uniforms=uniforms,
            )
            b = simulate_viewer(
                resolve_inputs(experiment.experiment_id, record, treatment),
                parameters, experiment.master_seed, stage_uniforms=uniforms,
            )
            viewer_differences.append(int(b.engagement) - int(a.engagement))
        replicate_differences.append(sum(viewer_differences) / len(viewer_differences))
    center = sum(replicate_differences) / len(replicate_differences)
    expected_mcse = math.sqrt(
        sum((value - center) ** 2 for value in replicate_differences)
        / (len(replicate_differences) - 1)
        / len(replicate_differences)
    )
    reported = next(
        contrast for contrast in result.contrasts["all:A->B"]
        if contrast.metric == "engagement_rate_sampled"
    )
    assert reported.sampled_paired_difference_mcse == pytest.approx(expected_mcse)


def test_snapshot_and_variant_json_round_trip_preserves_inputs_and_hashes() -> None:
    experiment = make_experiment()
    snapshot_round_trip = ViewerInputSnapshot.model_validate_json(
        experiment.viewer_snapshot.model_dump_json()
    )
    variant = experiment.variants[0]
    variant_round_trip = ScenarioVariant.model_validate_json(variant.model_dump_json())
    assert snapshot_round_trip.content_hash == experiment.viewer_snapshot.content_hash
    assert variant_round_trip.creator == variant.creator
    assert variant_round_trip.content == variant.content
    assert variant_round_trip.product == variant.product


def test_zero_baseline_relative_change_is_explicitly_undefined() -> None:
    result = make_contrast("attention_probability_expected", 0.0, 0.2, 4)
    assert result.absolute_difference == pytest.approx(0.2)
    assert result.percentage_point_difference == pytest.approx(20.0)
    assert result.relative_change_percent is None
    assert result.relative_change_undefined_reason == "baseline metric is zero"


def test_relative_change_overflow_is_reported_as_undefined() -> None:
    result = make_contrast("attention_probability_expected", 5e-324, 1.0, 1)
    assert result.relative_change_percent is None
    assert result.relative_change_undefined_reason == (
        "relative change exceeds finite floating-point range"
    )


def test_streaming_phase3_metrics_match_batch_phase2_aggregation() -> None:
    experiment = make_experiment(replicate_count=2)
    parameters = make_parameters(beta_a0=5.0)
    result = run_experiment(experiment, parameters)
    variant = experiment.variants[0]
    responses = []
    for record in experiment.viewer_snapshot.records:
        uniforms = stage_uniforms(
            experiment.experiment_id, f"{experiment.master_seed}:0", record.viewer_id,
            experiment.randomization_policy_version,
        )
        responses.append(
            simulate_viewer(
                resolve_inputs(experiment.experiment_id, record, variant), parameters,
                experiment.master_seed, stage_uniforms=uniforms,
            )
        )
    batch = aggregate_responses(responses)
    streamed = next(
        item.metrics for item in next(s for s in result.segments if s.segment_id == "all").variants
        if item.variant_id == variant.variant_id and item.replicate_id == 0
    )
    assert streamed.viewer_count == batch.viewer_count
    assert streamed.attention_probability_expected == pytest.approx(batch.attention_probability_expected)
    assert streamed.attention_rate_sampled == pytest.approx(batch.attention_rate_sampled)
    assert streamed.relevance_probability_expected == pytest.approx(batch.average_relevance_probability)
    assert streamed.trust_probability_expected == pytest.approx(batch.average_trust_probability)
    assert streamed.consideration_probability_expected == pytest.approx(batch.consideration_probability_expected)
    assert streamed.engagement_rate_sampled == pytest.approx(batch.engagement_rate_sampled)
    assert streamed.total_intention_probability_expected == pytest.approx(batch.total_intention_probability_expected)


def test_empty_population_runs_with_zero_unconditional_metrics_and_null_conditionals() -> None:
    experiment = make_experiment(replicate_count=2)
    empty_snapshot = ViewerInputSnapshot(
        snapshot_id="empty", snapshot_version=1,
        feature_mapping_version=SUPPORTED_FEATURE_MAPPING_VERSION,
        source_description="explicit empty test population", records=(),
    )
    experiment = experiment.model_copy(update={"viewer_snapshot": empty_snapshot})
    result = run_experiment(experiment, make_parameters())
    all_result = next(segment for segment in result.segments if segment.segment_id == "all")
    assert all_result.empty and all_result.member_count == 0
    assert all_result.variants[0].metrics.attention_probability_expected == 0.0
    assert all_result.variants[0].metrics.relevance_probability_expected is None
    assert all_result.variants[0].metrics.trust_probability_expected is None


def test_declared_controlled_fields_must_match_effective_variant_changes() -> None:
    experiment = make_experiment()
    treatment = experiment.variants[1].model_copy(update={"declared_changed_fields": ()})
    invalid = experiment.model_copy(update={"variants": (experiment.variants[0], treatment)})
    with pytest.raises(ValueError, match="declares changed fields"):
        validate_experiment_definition(invalid)


def test_scenario_variant_snapshots_are_isolated_from_mutable_source_entities() -> None:
    creator, content, product = make_creator(), make_content(), make_product()
    variant = ScenarioVariant(
        variant_id="snapshot-test", label="Frozen inputs", creator=creator,
        content=content, product=product,
    )
    creator.brand_category_fit["Skincare"] = 0.0
    content.usefulness = 0.0
    product.price_inr = 99999.0
    assert variant.creator.brand_category_fit["Skincare"] == pytest.approx(0.8)
    assert variant.content.usefulness == pytest.approx(0.7)
    assert variant.product.price_inr == pytest.approx(1000.0)


def test_snapshot_rejects_nonfinite_phase1_budget_and_incompatible_mapping_version() -> None:
    viewer = make_viewer().model_copy(
        update={"monthly_discretionary_budget": math.inf}
    )
    with pytest.raises(ValidationError, match="must be finite"):
        ViewerInputRecord.from_inputs(
            viewer, platform_match=0.5, category_involvement=0.5,
            perceived_risk=0.5, brand_familiarity=0.5,
            social_engagement_propensity=0.5, q_0=0.5,
        )
    with pytest.raises(ValidationError):
        ViewerInputSnapshot(
            snapshot_id="bad-map", feature_mapping_version="unsupported-map-v9",
            source_description="test", records=(),
        )


def test_categorical_segment_rejects_ordered_operator() -> None:
    with pytest.raises(ValidationError, match="only valid for numeric"):
        SegmentDefinition(
            segment_id="bad", label="bad", field="city_type", operator="ge",
            value=1, version="1",
        )


def test_snapshot_version_is_required_and_full_segment_id_is_reserved() -> None:
    record = make_viewer_record("V001", price_sensitivity=0.5)
    with pytest.raises(ValidationError, match="snapshot_version"):
        ViewerInputSnapshot(
            snapshot_id="missing-version", feature_mapping_version=SUPPORTED_FEATURE_MAPPING_VERSION,
            source_description="test", records=(record,),
        )
    experiment = make_experiment()
    with pytest.raises(ValidationError, match="reserved"):
        ExperimentDefinition.model_validate(
            {
                **experiment.model_dump(),
                "segments": ({**experiment.segments[0].model_dump(), "segment_id": "all"},),
            }
        )


def test_runner_rejects_unsupported_mapping_even_after_model_copy() -> None:
    experiment = make_experiment()
    bad_snapshot = experiment.viewer_snapshot.model_copy(
        update={"feature_mapping_version": "future-map"}
    )
    malformed = experiment.model_copy(update={"viewer_snapshot": bad_snapshot})
    with pytest.raises(ValueError, match="unsupported viewer-input feature mapping"):
        run_experiment(malformed, make_parameters())


def test_parameter_hash_tracks_exact_values_and_invalid_mutation_is_rejected() -> None:
    experiment = make_experiment(replicate_count=1)
    first_parameters = make_parameters()
    first_result = run_experiment(experiment, first_parameters)
    changed_parameters = make_parameters(beta_c0=first_parameters.beta_c0 + 0.1)
    changed_result = run_experiment(experiment, changed_parameters)
    assert first_result.parameter_set_id == changed_result.parameter_set_id
    assert first_result.parameter_hash != changed_result.parameter_hash
    first_parameters.beta_c0 = math.inf
    with pytest.raises(ValidationError):
        run_experiment(experiment, first_parameters)


def test_product_variant_requires_explicit_per_viewer_baseline_intention() -> None:
    experiment = make_experiment()
    source = experiment.variants[1]
    treatment = ScenarioVariant(
        variant_id=source.variant_id, label=source.label, creator=source.creator,
        content=source.content, product=make_product(product_id="P002"),
        declared_changed_fields=("content.format", "product.product_id"),
    )
    invalid = experiment.model_copy(update={"variants": (experiment.variants[0], treatment)})
    with pytest.raises(ValueError, match="must supply q_0"):
        validate_experiment_definition(invalid)


def test_empty_segments_and_sensitivity_parameter_sets() -> None:
    experiment = make_experiment(replicate_count=1)
    impossible = experiment.segments[0].model_copy(update={"value": 2.0})
    experiment = experiment.model_copy(update={"segments": (impossible,)})
    base = make_parameters(parameter_set_id="base-set")
    alternate = make_parameters(parameter_set_id="alternate-set", beta_e0=1.5)
    experiment = experiment.model_copy(update={"parameter_set_id": "base-set"})
    analysis = run_sensitivity(
        experiment, {"base-set": base, "alternate-set": alternate}
    )
    assert set(analysis.runs) == {"base-set", "alternate-set"}
    empty = next(segment for segment in analysis.runs["base-set"].segments if segment.segment_id == impossible.segment_id)
    assert empty.empty and empty.member_count == 0
    assert empty.variants[0].metrics.relevance_probability_expected is None
    assert analysis.runs["base-set"].parameter_provisional
    assert analysis.comparisons
    assert "not empirical confidence intervals" in analysis.interpretation
