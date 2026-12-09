"""Reproduce results.csv for engineering/openroad_sky130_ibex_pnr_signoff."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path("d")
REFERENCE = 1.4941


def load() -> pd.DataFrame:
    frame = pd.read_csv(DATA)
    return frame.dropna(how="all")


def estimate(frame: pd.DataFrame) -> float:
    column = "openroad_sky130_ibex_pnr_sig"
    return float(np.mean(frame[column].to_numpy(dtype=float)))


def main() -> None:
    value = estimate(load())
    result = {
        "openroad_sky130_ibex_pnr_sig": round(value, 4),
        "openroad_sky130_ibex_pnr_sig_reference": REFERENCE,
        "abs_error": round(abs(value - REFERENCE), 4),
    }
    pd.DataFrame(
        [{"metric": key, "value": val} for key, val in result.items()]
    ).to_csv("results.csv", index=False)
    Path("summary.json").write_text(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
