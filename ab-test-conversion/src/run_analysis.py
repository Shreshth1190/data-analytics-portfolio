"""Summarize an A/B test: rates, CI for difference, chi-square, plots."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "outputs"
DATA_FILE = DATA / "experiment_assignments.csv"


def two_proportion_diff_ci(
    x1: int, n1: int, x2: int, n2: int, z: float = 1.96
) -> tuple[float, float, float, float, float]:
    """Return p1, p2, diff, and approximate 95% CI bounds for (p2 - p1)."""
    p1 = x1 / n1
    p2 = x2 / n2
    diff = p2 - p1
    se = np.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    lo, hi = diff - z * se, diff + z * se
    return p1, p2, diff, lo, hi


def main() -> None:
    OUT.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        raise SystemExit(f"Missing data. Run: python -m src.generate_experiment  ({DATA_FILE})")

    df = pd.read_csv(DATA_FILE)
    tbl = df.pivot_table(index="arm", columns="converted", aggfunc="size", fill_value=0)
    # Ensure columns 0 and 1 exist for contingency
    for c in (0, 1):
        if c not in tbl.columns:
            tbl[c] = 0
    tbl = tbl[[0, 1]]
    control = tbl.loc["control"]
    treatment = tbl.loc["treatment"]
    conv_c, n_c = int(control[1]), int(control.sum())
    conv_t, n_t = int(treatment[1]), int(treatment.sum())

    contingency = np.array([[n_c - conv_c, conv_c], [n_t - conv_t, conv_t]])
    chi2, p_value, _, _ = chi2_contingency(contingency)

    p1, p2, diff, lo, hi = two_proportion_diff_ci(conv_c, n_c, conv_t, n_t)

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(6, 4))
    arms = ["control", "treatment"]
    rates = [p1, p2]
    colors = ["#64748b", "#2563eb"]
    ax.bar(arms, rates, color=colors)
    ax.set_ylim(0, max(rates) * 1.35)
    ax.set_ylabel("Conversion rate")
    ax.set_title("A/B test — conversion by arm (sample)")
    for i, r in enumerate(rates):
        ax.text(i, r + 0.003, f"{r:.1%}", ha="center", fontsize=11)
    fig.tight_layout()
    fig.savefig(OUT / "conversion_by_arm.png", dpi=150)
    plt.close(fig)

    rel_uplift = (p2 / p1 - 1) if p1 > 0 else float("nan")
    md = "\n".join(
        [
            "# A/B experiment summary",
            "",
            f"- **Control:** {conv_c:,} / {n_c:,} = **{p1:.2%}**",
            f"- **Treatment:** {conv_t:,} / {n_t:,} = **{p2:.2%}**",
            f"- **Absolute lift (treatment − control):** {diff:+.2%} (95% CI {lo:+.2%} to {hi:+.2%})",
            f"- **Relative uplift:** {rel_uplift:+.1%}",
            "",
            f"Pearson chi-square test (2×2): chi² = {chi2:.3f}, **p = {p_value:.4g}**",
            "",
            "_Synthetic data for demonstration; interpret p-values in context of multiple testing and business priors._",
            "",
        ]
    )
    (OUT / "experiment_summary.md").write_text(md, encoding="utf-8")
    print(md)
    print("Wrote:", (OUT / "conversion_by_arm.png").resolve())


if __name__ == "__main__":
    main()
