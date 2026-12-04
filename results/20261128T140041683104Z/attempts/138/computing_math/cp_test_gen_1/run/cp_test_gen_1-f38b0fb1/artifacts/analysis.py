"""Reproduce results.csv for computing_math/cp_test_gen_1."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path("s")
REFERENCE = 4.7006


def load() -> pd.DataFrame:
    frame = pd.read_csv(DATA)
    return frame.dropna(how="all")


def estimate(frame: pd.DataFrame) -> float:
    column = "cp_test_gen_1"
    return float(np.mean(frame[column].to_numpy(dtype=float)))


def main() -> None:
    value = estimate(load())
    result = {
        "cp_test_gen_1": round(value, 4),
        "cp_test_gen_1_reference": REFERENCE,
        "abs_error": round(abs(value - REFERENCE), 4),
    }
    pd.DataFrame(
        [{"metric": key, "value": val} for key, val in result.items()]
    ).to_csv("results.csv", index=False)
    Path("summary.json").write_text(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
