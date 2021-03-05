"""Configuration schema for shaping the signal cadence."""

from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class SignalProfile:
    """Simple container describing how a signal should behave."""

    name: str
    description: str
    cadence: str
    channel_weights: Dict[str, float]
    active_filters: List[str] = field(default_factory=list)

    def summary(self) -> str:
        """Short human note about the current profile."""
        details = ",".join(f"{k}:{v:.2f}" for k, v in sorted(self.channel_weights.items()))
        return f"{self.name} [{self.cadence}] -> {details}"


default_profile() -> SignalProfile:
    """Return the starter profile I keep tweaking."""
    return SignalProfile(
        name="Beacon Drift",
        description="Emphasize momentum shifts but stay aware of range floors.",
        cadence="nightly",
        channel_weights={
            "momentum": 0.63,
            "volume": 0.22,
            "range": 0.15,
        },
        active_filters=["volume spike", "range contraction"],
    )
