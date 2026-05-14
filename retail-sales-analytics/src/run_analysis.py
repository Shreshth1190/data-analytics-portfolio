"""Retail KPI analysis: aggregates + charts for portfolio outputs."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from .generate_data import make_transactions

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def main() -> None:
    OUT.mkdir(exist_ok=True)
    df = make_transactions()

    df["order_month"] = df["order_date"].dt.to_period("M").dt.to_timestamp()

    monthly = df.groupby("order_month", as_index=False)["line_total_usd"].sum()
    by_region = df.groupby("region", as_index=False)["line_total_usd"].sum().sort_values(
        "line_total_usd", ascending=False
    )
    by_category = (
        df.groupby("category", as_index=False)["line_total_usd"]
        .sum()
        .sort_values("line_total_usd", ascending=False)
    )

    summary_path = OUT / "summary_metrics.csv"
    pd.concat(
        [
            monthly.assign(metric="monthly_revenue"),
            by_region.assign(metric="revenue_by_region"),
            by_category.assign(metric="revenue_by_category"),
        ],
        ignore_index=True,
    ).to_csv(summary_path, index=False)

    # --- Charts ---
    plt.style.use("seaborn-v0_8-whitegrid")

    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(monthly["order_month"], monthly["line_total_usd"], marker="o", color="#2563eb")
    ax.set_title("Monthly revenue (sample data)")
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue (USD)")
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(OUT / "monthly_revenue.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.barh(by_region["region"], by_region["line_total_usd"], color="#0d9488")
    ax.invert_yaxis()
    ax.set_title("Revenue by region")
    ax.set_xlabel("Revenue (USD)")
    fig.tight_layout()
    fig.savefig(OUT / "revenue_by_region.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(by_category["category"], by_category["line_total_usd"], color="#7c3aed")
    ax.set_title("Revenue by category")
    ax.set_ylabel("Revenue (USD)")
    plt.xticks(rotation=25, ha="right")
    fig.tight_layout()
    fig.savefig(OUT / "revenue_by_category.png", dpi=150)
    plt.close(fig)

    print("Wrote charts to:", OUT.resolve())
    print("Wrote table:", summary_path.resolve())
    print("\nTop-line numbers (sample):")
    print(f"  Total revenue: ${df['line_total_usd'].sum():,.0f}")
    print(f"  Orders: {len(df):,}")
    print(f"  Avg order value: ${df['line_total_usd'].mean():.2f}")


if __name__ == "__main__":
    main()
