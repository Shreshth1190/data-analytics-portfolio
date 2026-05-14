"""Synthetic subscription customers for churn modeling (deterministic)."""

from __future__ import annotations

import numpy as np
import pandas as pd

RNG = np.random.default_rng(7)


def make_customers(n: int = 4000) -> pd.DataFrame:
    tenure_months = RNG.integers(1, 73, size=n)
    monthly_charges = RNG.normal(65, 18, size=n).clip(20, 140)
    support_tickets = RNG.poisson(lam=1.2 + (tenure_months < 6) * 0.8, size=n)
    product_add_ons = RNG.binomial(3, 0.35, size=n)

    # Latent churn risk increases with tickets, decreases with tenure and add-ons
    logit = (
        -2.1
        + 0.09 * support_tickets
        - 0.03 * tenure_months
        - 0.25 * product_add_ons
        + 0.008 * (monthly_charges - 65)
        + RNG.normal(0, 0.35, size=n)
    )
    p = 1 / (1 + np.exp(-logit))
    churned = RNG.binomial(1, p)

    return pd.DataFrame(
        {
            "customer_id": np.arange(1, n + 1),
            "tenure_months": tenure_months,
            "monthly_charges_usd": np.round(monthly_charges, 2),
            "support_tickets_90d": support_tickets,
            "product_add_ons": product_add_ons,
            "churned": churned.astype(int),
        }
    )


if __name__ == "__main__":
    print(make_customers().head())
