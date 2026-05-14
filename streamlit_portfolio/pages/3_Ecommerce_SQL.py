"""E-commerce — build SQLite and render SQL report."""

from __future__ import annotations

import sys
from pathlib import Path

_app_dir = Path(__file__).resolve().parent.parent
if str(_app_dir) not in sys.path:
    sys.path.insert(0, str(_app_dir))

import streamlit as st

from deps import REPO_ROOT, run_in_project

st.set_page_config(page_title="E-commerce SQL analytics", layout="wide")
st.title("E-commerce SQL analytics")

project = "ecommerce-sql-analytics"
out = REPO_ROOT / project / "outputs"
md_path = out / "query_results.md"

if st.button("Rebuild database & report", type="primary"):
    st.session_state.pop("sql_ran", None)

if "sql_ran" not in st.session_state:
    with st.spinner("Building SQLite database…"):
        c1, o1, e1 = run_in_project(project, "src.build_db")
    if c1 != 0:
        st.session_state.sql_ran = True
        st.session_state.sql_ok = False
        st.session_state.sql_err = e1
    else:
        with st.spinner("Running SQL report…"):
            c2, o2, e2 = run_in_project(project, "src.run_report")
        st.session_state.sql_ran = True
        st.session_state.sql_ok = c2 == 0
        st.session_state.sql_err = e2 if c2 != 0 else ""
        st.session_state.sql_stdout = o1 + o2

if not st.session_state.get("sql_ok", True):
    st.error("Step failed")
    st.code(st.session_state.get("sql_err", ""))
elif st.session_state.get("sql_ran"):
    st.success("Database and report ready.")
    if st.session_state.get("sql_stdout"):
        st.text(st.session_state["sql_stdout"])

if md_path.exists():
    st.markdown(md_path.read_text(encoding="utf-8"))
else:
    st.info("Run **Rebuild database & report** to generate `query_results.md`.")
