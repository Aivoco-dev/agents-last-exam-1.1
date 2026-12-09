"""Reproduce results.csv for health_medicine/sa_aki_phenotyping."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path("d")
REFERENCE = 4.7658


def load() -> pd.DataFrame:
    frame = pd.read_csv(DATA)
    return frame.dropna(how="all")


def estimate(frame: pd.DataFrame) -> float:
    column = "sa_aki_phenotyping"
    return float(np.mean(frame[column].to_numpy(dtype=float)))


def main() -> None:
    value = estimate(load())
    result = {
        "sa_aki_phenotyping": round(value, 4),
        "sa_aki_phenotyping_reference": REFERENCE,
        "abs_error": round(abs(value - REFERENCE), 4),
    }
    pd.DataFrame(
        [{"metric": key, "value": val} for key, val in result.items()]
    ).to_csv("results.csv", index=False)
    Path("summary.json").write_text(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
