"""Quick script that shows how I would sketch a beacon write-up."""

from signalshaper_beacon import default_profile
from signalshaper_beacon.alerts import build_alert_payload, score_channel_mix


PROFILE = default_profile()


def main():
    """Print a short digest of the current profile for manual copy-paste."""
    payload = build_alert_payload(PROFILE, "Checking this because the range-based guardrails are still quiet.")
    velocity = score_channel_mix(PROFILE)
    print("--- SignalShaper Beacon Snapshot ---")
    print(f"Payload: {payload}")
    print(f"Momentum mix score: {velocity:.1f}%")


if __name__ == "__main__":
    main()
