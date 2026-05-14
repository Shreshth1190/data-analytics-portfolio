"""Synthetic retail transactions for portfolio demos (deterministic)."""

from __future__ import annotations

import numpy as np
import pandas as pd

RNG = np.random.default_rng(42)

REGIONS = ("North", "South", "East", "West")
CATEGORIES = ("Electronics", "Apparel", "Home", "Sports")


def make_transactions(n_orders: int = 8000) -> pd.DataFrame:
    start = pd.Timestamp("2023-01-01")
    end = pd.Timestamp("2024-12-31")
    days = (end - start).days

    order_dates = start + pd.to_timedelta(RNG.integers(0, days + 1, size=n_orders), unit="D")
    regions = RNG.choice(REGIONS, size=n_orders)
    categories = RNG.choice(CATEGORIES, size=n_orders)
    base = RNG.lognormal(mean=3.4, sigma=0.55, size=n_orders)
    region_factor = {r: 0.85 + 0.08 * i for i, r in enumerate(REGIONS)}
    mult = np.vectorize(region_factor.get)(regions)
    line_total = np.clip(base * mult * RNG.uniform(0.85, 1.15, size=n_orders), 5, 500)

    return pd.DataFrame(
        {
            "order_id": np.arange(1, n_orders + 1),
            "order_date": order_dates,
            "region": regions,
            "category": categories,
            "line_total_usd": np.round(line_total, 2),
        }
    )


if __name__ == "__main__":
    df = make_transactions()
    print(df.head())
    print(df.describe())
