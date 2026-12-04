"""Reproduce results.csv for engineering/humanoid_wbc_policy_evaluation."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path("d")
REFERENCE = 7.9706


def load() -> pd.DataFrame:
    frame = pd.read_csv(DATA)
    return frame.dropna(how="all")


def estimate(frame: pd.DataFrame) -> float:
    column = "humanoid_wbc_policy_evaluati"
    return float(np.mean(frame[column].to_numpy(dtype=float)))


def main() -> None:
    value = estimate(load())
    result = {
        "humanoid_wbc_policy_evaluati": round(value, 4),
        "humanoid_wbc_policy_evaluati_reference": REFERENCE,
        "abs_error": round(abs(value - REFERENCE), 4),
    }
    pd.DataFrame(
        [{"metric": key, "value": val} for key, val in result.items()]
    ).to_csv("results.csv", index=False)
    Path("summary.json").write_text(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
