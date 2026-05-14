"""A/B test — synthetic experiment, stats, and chart."""

from __future__ import annotations

import sys
from pathlib import Path

_app_dir = Path(__file__).resolve().parent.parent
if str(_app_dir) not in sys.path:
    sys.path.insert(0, str(_app_dir))

import streamlit as st

from deps import REPO_ROOT, run_in_project

st.set_page_config(page_title="A/B conversion", layout="wide")
st.title("A/B conversion analysis")

project = "ab-test-conversion"
out = REPO_ROOT / project / "outputs"
md_path = out / "experiment_summary.md"

if st.button("Regenerate experiment & analysis", type="primary"):
    st.session_state.pop("ab_ran", None)

if "ab_ran" not in st.session_state:
    with st.spinner("Generating assignments…"):
        c1, o1, e1 = run_in_project(project, "src.generate_experiment")
    if c1 != 0:
        st.session_state.ab_ran = True
        st.session_state.ab_ok = False
        st.session_state.ab_err = e1
    else:
        with st.spinner("Running analysis…"):
            c2, o2, e2 = run_in_project(project, "src.run_analysis")
        st.session_state.ab_ran = True
        st.session_state.ab_ok = c2 == 0
        st.session_state.ab_err = e2 if c2 != 0 else ""
        st.session_state.ab_stdout = o1 + o2

if not st.session_state.get("ab_ok", True):
    st.error("Pipeline failed")
    st.code(st.session_state.get("ab_err", ""))
elif st.session_state.get("ab_ran"):
    st.success("Analysis ready.")
    if st.session_state.get("ab_stdout"):
        st.text(st.session_state["ab_stdout"])

img = out / "conversion_by_arm.png"
if img.exists():
    st.image(str(img), use_container_width=False)

if md_path.exists():
    st.markdown(md_path.read_text(encoding="utf-8"))
