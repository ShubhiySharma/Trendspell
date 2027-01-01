"""Streaming per-segment metrics with explicit denominators."""

from dataclasses import dataclass

from ..models.behavioural import IndividualBehaviouralResponse
from ..models.experiment_results import ExperimentMetrics


@dataclass
class MetricsAccumulator:
    n: int = 0
    q_a: float = 0.0
    q_a_q_r: float = 0.0
    q_a_q_t: float = 0.0
    q_f: float = 0.0
    q_c: float = 0.0
    q_e: float = 0.0
    q_0: float = 0.0
    q_attr: float = 0.0
    q_total: float = 0.0
    sampled_attention: int = 0
    sampled_consideration: int = 0
    sampled_engagement: int = 0
    sampled_baseline: int = 0
    sampled_attributed: int = 0
    sampled_total: int = 0

    def add(self, response: IndividualBehaviouralResponse) -> None:
        p = response.probabilities
        self.n += 1
        self.q_a += p.attention
        self.q_a_q_r += p.attention * p.relevance
        self.q_a_q_t += p.attention * p.trust
        self.q_f += p.affordability
        self.q_c += p.consideration
        self.q_e += p.engagement
        self.q_0 += response.baseline_intention_probability
        self.q_attr += p.exposure_attributed_intention
        self.q_total += p.total_intention
        self.sampled_attention += response.attention
        self.sampled_consideration += response.consideration
        self.sampled_engagement += response.engagement
        self.sampled_baseline += response.baseline_intention
        self.sampled_attributed += response.exposure_attributed_intention
        self.sampled_total += response.total_intention

    def finish(self) -> ExperimentMetrics:
        n = self.n
        if n == 0:
            return ExperimentMetrics(
                viewer_count=0, expected_attentive_count=0.0,
                attention_probability_expected=0.0, attention_rate_sampled=0.0,
                relevance_probability_expected=None, trust_probability_expected=None,
                affordability_probability_expected=0.0,
                consideration_probability_expected=0.0, consideration_rate_sampled=0.0,
                engagement_probability_expected=0.0, engagement_rate_sampled=0.0,
                baseline_intention_probability_expected=0.0, baseline_intention_rate_sampled=0.0,
                exposure_attributed_intention_probability_expected=0.0,
                exposure_attributed_intention_rate_sampled=0.0,
                total_intention_probability_expected=0.0, total_intention_rate_sampled=0.0,
            )
        return ExperimentMetrics(
            viewer_count=n,
            expected_attentive_count=self.q_a,
            attention_probability_expected=self.q_a / n,
            attention_rate_sampled=self.sampled_attention / n,
            relevance_probability_expected=self.q_a_q_r / self.q_a if self.q_a else None,
            trust_probability_expected=self.q_a_q_t / self.q_a if self.q_a else None,
            affordability_probability_expected=self.q_f / n,
            consideration_probability_expected=self.q_c / n,
            consideration_rate_sampled=self.sampled_consideration / n,
            engagement_probability_expected=self.q_e / n,
            engagement_rate_sampled=self.sampled_engagement / n,
            baseline_intention_probability_expected=self.q_0 / n,
            baseline_intention_rate_sampled=self.sampled_baseline / n,
            exposure_attributed_intention_probability_expected=self.q_attr / n,
            exposure_attributed_intention_rate_sampled=self.sampled_attributed / n,
            total_intention_probability_expected=self.q_total / n,
            total_intention_rate_sampled=self.sampled_total / n,
        )
