"""Portfolio hub — entrypoint for Streamlit (local or Streamlit Community Cloud)."""

from __future__ import annotations

import sys
from pathlib import Path

_app_dir = Path(__file__).resolve().parent
if str(_app_dir) not in sys.path:
    sys.path.insert(0, str(_app_dir))

import streamlit as st

st.set_page_config(
    page_title="Data analytics portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("Data analytics portfolio")
st.markdown(
    """
This hub runs the analytics pipelines from each project folder and shows the same artifacts
you would generate on the command line—now in the browser.

Use the **sidebar pages** to open each demo.

**Deploy your own copy:** follow **`DEPLOY.md`** in the repository root (GitHub + Streamlit Community Cloud, or Docker).
"""
)

st.divider()
st.subheader("Projects")
st.markdown(
    """
| Page | What runs |
|------|-----------|
| Retail sales | `python -m src.run_analysis` |
| Customer churn | `python -m src.train_and_evaluate` |
| E-commerce SQL | `python -m src.build_db` then `python -m src.run_report` |
| A/B conversion | `python -m src.generate_experiment` then `python -m src.run_analysis` |
"""
)
