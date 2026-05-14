# Customer churn — classification & insights

**Goal:** Predict churn from subscription-style behavior and quantify which features matter most for the model.

**What you will find**

- Synthetic but realistic customer-month panel (deterministic seed)
- Train/test split, logistic regression, confusion matrix, ROC curve (PNG)
- Coefficient table exported for “what drives churn” narrative

**Skills demonstrated:** supervised learning, proper evaluation split, interpretation of linear model weights, communication-ready artifacts.

## Setup

```bash
cd customer-churn-ml
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python -m src.train_and_evaluate
```

Artifacts: `outputs/metrics.txt`, `outputs/confusion_matrix.png`, `outputs/roc_curve.png`, `outputs/feature_coefficients.csv`.

## Extension ideas

- Calibration curve, threshold tuning for business cost
- Replace synthetic data with Kaggle Telco churn or your own warehouse export
