"""Helpers for turning signal profiles into alert-ready snippets."""

from typing import Dict
from .config import SignalProfile


def build_alert_payload(profile: SignalProfile, rationale: str) -> Dict[str, str]:
    """Make a blunt payload that captures why this profile is interesting right now."""
    return {
        "title": profile.name,
        "cadence": profile.cadence,
        "summary": profile.summary(),
        "rationale": rationale,
    }


def score_channel_mix(profile: SignalProfile) -> float:
    """Crude weighted score to remind me if a profile feels too momentum-heavy."""
    weights = profile.channel_weights
    total = sum(weights.values())
    momentum = weights.get("momentum", 0.0)
    if not total:
        return 0.0
    return (momentum / total) * 100
