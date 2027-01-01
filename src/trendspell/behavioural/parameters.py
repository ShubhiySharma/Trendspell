from typing import Literal

from pydantic import BaseModel, Field, model_validator


class ScenarioParameters(BaseModel):
    """Explicit provisional coefficients; no behavioural defaults are provided."""

    model_config = {"extra": "forbid", "allow_inf_nan": False}

    parameter_set_id: str = Field(min_length=1)
    model_version: str = Field(min_length=1)
    provisional: Literal[True] = True
    spend_share: float = Field(ge=0.0, le=1.0)
    budget_reference_inr: float = Field(gt=0.0)
    price_reference_inr: float = Field(gt=0.0)
    budget_floor_inr: float = Field(gt=0.0)
    relevance_weight_topic: float = Field(ge=0.0)
    relevance_weight_language: float = Field(ge=0.0)
    relevance_weight_format: float = Field(ge=0.0)
    relevance_weight_usefulness: float = Field(ge=0.0)
    beta_a0: float
    beta_ap: float
    beta_af: float
    beta_ae: float
    beta_as: float
    beta_ax: float
    beta_r0: float
    beta_rr: float
    beta_t0: float
    beta_tc: float
    beta_tv: float
    beta_tf: float
    beta_td: float
    beta_ts: float
    beta_tsd: float
    beta_tq: float
    beta_f0: float
    beta_fb: float
    beta_fp: float
    beta_fs: float
    beta_fd: float
    beta_c0: float
    beta_cr: float
    beta_ct: float
    beta_cf: float
    beta_ci: float
    beta_cb: float
    beta_ch: float
    beta_ck: float
    beta_cv: float
    beta_delta0: float
    beta_delta_r: float
    beta_delta_t: float
    beta_delta_f: float
    beta_delta_v: float
    beta_delta_b: float
    beta_delta_i: float
    beta_delta_k: float
    beta_delta_s: float
    beta_e0: float
    beta_ef: float
    beta_eu: float
    beta_eq: float
    beta_eh: float
    beta_es: float
    beta_ec: float
    beta_ep: float

    @model_validator(mode="after")
    def weights_sum_to_one(self) -> "ScenarioParameters":
        total = (
            self.relevance_weight_topic
            + self.relevance_weight_language
            + self.relevance_weight_format
            + self.relevance_weight_usefulness
        )
        if abs(total - 1.0) > 1e-9:
            raise ValueError("relevance feature weights must sum to 1")
        return self
