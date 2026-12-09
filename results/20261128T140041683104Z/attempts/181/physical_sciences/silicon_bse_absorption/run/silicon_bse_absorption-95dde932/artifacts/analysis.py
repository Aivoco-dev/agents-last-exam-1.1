"""Reproduce results.csv for physical_sciences/silicon_bse_absorption."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path("d")
REFERENCE = 3.7929


def load() -> pd.DataFrame:
    frame = pd.read_csv(DATA)
    return frame.dropna(how="all")


def estimate(frame: pd.DataFrame) -> float:
    column = "silicon_bse_absorption"
    return float(np.mean(frame[column].to_numpy(dtype=float)))


def main() -> None:
    value = estimate(load())
    result = {
        "silicon_bse_absorption": round(value, 4),
        "silicon_bse_absorption_reference": REFERENCE,
        "abs_error": round(abs(value - REFERENCE), 4),
    }
    pd.DataFrame(
        [{"metric": key, "value": val} for key, val in result.items()]
    ).to_csv("results.csv", index=False)
    Path("summary.json").write_text(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
