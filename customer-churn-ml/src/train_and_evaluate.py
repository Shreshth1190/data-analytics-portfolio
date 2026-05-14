"""Train a simple churn model and write portfolio-ready outputs."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay, RocCurveDisplay, accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split

from .generate_data import make_customers

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
FEATURES = ["tenure_months", "monthly_charges_usd", "support_tickets_90d", "product_add_ons"]


def main() -> None:
    OUT.mkdir(exist_ok=True)
    df = make_customers()

    X = df[FEATURES]
    y = df["churned"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    model = LogisticRegression(max_iter=200, random_state=42)
    model.fit(X_train, y_train)
    proba = model.predict_proba(X_test)[:, 1]
    pred = (proba >= 0.5).astype(int)

    acc = accuracy_score(y_test, pred)
    auc = roc_auc_score(y_test, proba)

    coef_df = pd.DataFrame(
        {"feature": FEATURES, "coefficient": model.coef_.ravel()}
    ).sort_values("coefficient", key=np.abs, ascending=False)
    coef_path = OUT / "feature_coefficients.csv"
    coef_df.to_csv(coef_path, index=False)

    metrics_path = OUT / "metrics.txt"
    metrics_path.write_text(
        f"Accuracy (test): {acc:.3f}\nROC-AUC (test): {auc:.3f}\n",
        encoding="utf-8",
    )

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(5, 4))
    ConfusionMatrixDisplay.from_predictions(y_test, pred, ax=ax, colorbar=False)
    ax.set_title("Churn — confusion matrix (test)")
    fig.tight_layout()
    fig.savefig(OUT / "confusion_matrix.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(5, 4))
    RocCurveDisplay.from_predictions(y_test, proba, ax=ax)
    ax.set_title("Churn — ROC curve (test)")
    fig.tight_layout()
    fig.savefig(OUT / "roc_curve.png", dpi=150)
    plt.close(fig)

    print("Saved:", coef_path.resolve(), metrics_path.resolve())
    print(f"Test accuracy={acc:.3f}, ROC-AUC={auc:.3f}")


if __name__ == "__main__":
    main()
