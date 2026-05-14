"""Customer churn — model metrics and plots."""

from __future__ import annotations

import sys
from pathlib import Path

_app_dir = Path(__file__).resolve().parent.parent
if str(_app_dir) not in sys.path:
    sys.path.insert(0, str(_app_dir))

import pandas as pd
import streamlit as st

from deps import REPO_ROOT, run_in_project

st.set_page_config(page_title="Customer churn ML", layout="wide")
st.title("Customer churn — classification")

project = "customer-churn-ml"
out = REPO_ROOT / project / "outputs"

if st.button("Regenerate outputs", type="primary"):
    st.session_state.pop("churn_ran", None)

if "churn_ran" not in st.session_state:
    with st.spinner("Training and evaluating model…"):
        code, stdout, stderr = run_in_project(project, "src.train_and_evaluate")
    st.session_state.churn_ran = True
    st.session_state.churn_code = code
    st.session_state.churn_stdout = stdout
    st.session_state.churn_stderr = stderr

if st.session_state.get("churn_code", 0) != 0:
    st.error("Pipeline failed")
    st.code(st.session_state.get("churn_stderr", ""))
else:
    st.success("Pipeline finished.")
    if st.session_state.get("churn_stdout"):
        st.text(st.session_state["churn_stdout"])

metrics_path = out / "metrics.txt"
if metrics_path.exists():
    st.subheader("Test metrics")
    st.text(metrics_path.read_text(encoding="utf-8"))

c1, c2 = st.columns(2)
with c1:
    p = out / "confusion_matrix.png"
    if p.exists():
        st.image(str(p), use_container_width=True)
with c2:
    p = out / "roc_curve.png"
    if p.exists():
        st.image(str(p), use_container_width=True)

coef = out / "feature_coefficients.csv"
if coef.exists():
    st.subheader("Logistic regression coefficients")
    st.dataframe(pd.read_csv(coef), use_container_width=True)
