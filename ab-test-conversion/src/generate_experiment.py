"""Create synthetic A/B assignments + conversions for offline analysis."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def make_assignments(n_users: int = 12_000, random_state: int = 7) -> pd.DataFrame:
    rng = np.random.default_rng(random_state)
    user_id = np.arange(1, n_users + 1)
    arm = rng.choice(["control", "treatment"], size=n_users, p=[0.5, 0.5])

    # True rates: treatment lifts conversion modestly
    p_control = 0.112
    p_treatment = 0.139
    p = np.where(arm == "control", p_control, p_treatment)
    converted = rng.binomial(1, p)

    return pd.DataFrame({"user_id": user_id, "arm": arm, "converted": converted})


def main() -> None:
    DATA.mkdir(exist_ok=True)
    path = DATA / "experiment_assignments.csv"
    make_assignments().to_csv(path, index=False)
    print("Wrote:", path.resolve())


if __name__ == "__main__":
    main()
