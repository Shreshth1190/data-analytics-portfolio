"""Retail sales KPIs and charts."""

from __future__ import annotations

import sys
from pathlib import Path

_app_dir = Path(__file__).resolve().parent.parent
if str(_app_dir) not in sys.path:
    sys.path.insert(0, str(_app_dir))

import streamlit as st

from deps import REPO_ROOT, run_in_project

st.set_page_config(page_title="Retail sales analytics", layout="wide")
st.title("Retail sales analytics")

project = "retail-sales-analytics"
out = REPO_ROOT / project / "outputs"

if st.button("Regenerate outputs", type="primary"):
    st.session_state.pop("retail_ran", None)

if "retail_ran" not in st.session_state:
    with st.spinner("Running retail pipeline…"):
        code, stdout, stderr = run_in_project(project, "src.run_analysis")
    st.session_state.retail_ran = True
    st.session_state.retail_code = code
    st.session_state.retail_stdout = stdout
    st.session_state.retail_stderr = stderr

if st.session_state.get("retail_code", 0) != 0:
    st.error("Pipeline failed")
    st.code(st.session_state.get("retail_stderr", ""))
else:
    st.success("Pipeline finished.")
    if st.session_state.get("retail_stdout"):
        st.text(st.session_state["retail_stdout"])

cols = st.columns(3)
paths = [
    out / "monthly_revenue.png",
    out / "revenue_by_region.png",
    out / "revenue_by_category.png",
]
labels = ["Monthly revenue", "Revenue by region", "Revenue by category"]
for col, path, label in zip(cols, paths, labels):
    with col:
        st.subheader(label)
        if path.exists():
            st.image(str(path), use_container_width=True)
        else:
            st.info("Run the pipeline first.")

summary = out / "summary_metrics.csv"
if summary.exists():
    import pandas as pd

    st.subheader("Summary export")
    st.dataframe(pd.read_csv(summary), use_container_width=True)
