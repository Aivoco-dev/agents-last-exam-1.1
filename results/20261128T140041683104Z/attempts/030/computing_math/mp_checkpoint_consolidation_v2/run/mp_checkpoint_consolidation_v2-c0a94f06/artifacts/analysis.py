"""Reproduce results.csv for computing_math/mp_checkpoint_consolidation_v2."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path("s")
REFERENCE = 5.1179


def load() -> pd.DataFrame:
    frame = pd.read_csv(DATA)
    return frame.dropna(how="all")


def estimate(frame: pd.DataFrame) -> float:
    column = "mp_checkpoint_consolidation_"
    return float(np.mean(frame[column].to_numpy(dtype=float)))


def main() -> None:
    value = estimate(load())
    result = {
        "mp_checkpoint_consolidation_": round(value, 4),
        "mp_checkpoint_consolidation__reference": REFERENCE,
        "abs_error": round(abs(value - REFERENCE), 4),
    }
    pd.DataFrame(
        [{"metric": key, "value": val} for key, val in result.items()]
    ).to_csv("results.csv", index=False)
    Path("summary.json").write_text(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
