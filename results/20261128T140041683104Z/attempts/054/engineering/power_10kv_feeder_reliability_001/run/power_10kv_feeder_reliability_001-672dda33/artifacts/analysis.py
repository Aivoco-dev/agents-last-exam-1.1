"""Reproduce results.csv for engineering/power_10kv_feeder_reliability_001."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path("d")
REFERENCE = 6.2316


def load() -> pd.DataFrame:
    frame = pd.read_csv(DATA)
    return frame.dropna(how="all")


def estimate(frame: pd.DataFrame) -> float:
    column = "power_10kv_feeder_reliabilit"
    return float(np.mean(frame[column].to_numpy(dtype=float)))


def main() -> None:
    value = estimate(load())
    result = {
        "power_10kv_feeder_reliabilit": round(value, 4),
        "power_10kv_feeder_reliabilit_reference": REFERENCE,
        "abs_error": round(abs(value - REFERENCE), 4),
    }
    pd.DataFrame(
        [{"metric": key, "value": val} for key, val in result.items()]
    ).to_csv("results.csv", index=False)
    Path("summary.json").write_text(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
