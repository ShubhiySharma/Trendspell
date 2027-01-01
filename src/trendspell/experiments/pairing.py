"""Stable stage uniforms for common-random-number paired comparisons."""

import hashlib
import json

from ..behavioural.decisions import BEHAVIOURAL_STAGES


RANDOMIZATION_POLICY_VERSION = "crn-v1"


def stage_uniform(
    experiment_id: str,
    replicate_id: str | int,
    viewer_id: str,
    stage_name: str,
    policy_version: str = RANDOMIZATION_POLICY_VERSION,
) -> float:
    if stage_name not in BEHAVIOURAL_STAGES:
        raise ValueError(f"unknown behavioural stage: {stage_name}")
    payload = json.dumps(
        [experiment_id, str(replicate_id), viewer_id, stage_name, policy_version],
        ensure_ascii=False,
        separators=(",", ":"),
    ).encode("utf-8")
    integer = int.from_bytes(hashlib.sha256(payload).digest()[:8], "big")
    return integer / 2**64


def stage_uniforms(
    experiment_id: str,
    replicate_id: str | int,
    viewer_id: str,
    policy_version: str = RANDOMIZATION_POLICY_VERSION,
) -> dict[str, float]:
    return {
        stage: stage_uniform(experiment_id, replicate_id, viewer_id, stage, policy_version)
        for stage in BEHAVIOURAL_STAGES
    }
