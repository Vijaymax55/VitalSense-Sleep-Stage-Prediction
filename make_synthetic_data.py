"""Generate SYNTHETIC TEST DATA for the demo notebook.

This is random, computer-generated data. It is not a recording of any person
and must not be used to judge how accurate the real model is.
"""
from pathlib import Path

import numpy as np
import pandas as pd

RATE_HZ = 10
START = pd.Timestamp("2024-01-05 00:00:00")
# (stage, minutes, heart rate in Hz, breathing rate in Hz, amplitude, noise)
STAGES = [
    ("Awake", 6, 1.25, 0.30, 700, 260),
    ("Core", 14, 1.05, 0.25, 480, 120),
    ("Deep", 12, 0.90, 0.20, 300, 60),
    ("Core", 10, 1.05, 0.25, 480, 120),
    ("REM", 10, 1.15, 0.28, 600, 180),
    ("Core", 8, 1.05, 0.25, 480, 120),
]


def main():
    rng = np.random.default_rng(5)
    out = Path(__file__).parent / "sample_data"
    out.mkdir(exist_ok=True)
    frames, labels, t0 = [], [], START
    for stage, minutes, heart, breath, amp, noise in STAGES:
        n = minutes * 60 * RATE_HZ
        t = np.arange(n) / RATE_HZ
        wave = np.sin(2 * np.pi * heart * t) + 0.5 * np.sin(2 * np.pi * breath * t)
        times = t0 + pd.to_timedelta(t, unit="s")
        frame = pd.DataFrame({"Timestamp": times.strftime("%H:%M:%S.%f")})
        for ch, gain in enumerate((1.0, 0.9, 0.7, 0.5), start=1):
            signal = 1000 + gain * amp * wave + rng.normal(0, noise, n)
            frame[f"Channel{ch}"] = signal.clip(0).round().astype(int)
        frames.append(frame)
        end = t0 + pd.Timedelta(minutes=minutes)
        labels.append({"Start": t0, "End": end - pd.Timedelta(seconds=1), "Value": stage,
                       "Source": "SYNTHETIC", "Duration (hr)": round(minutes / 60, 3)})
        t0 = end
    pd.concat(frames).to_csv(out / "piezo_SYNTHETIC_2024-01-05.csv", index=False)
    pd.DataFrame(labels).to_csv(out / "sleep_stages_SYNTHETIC_2024-01-05.csv", index=False)


if __name__ == "__main__":
    main()
