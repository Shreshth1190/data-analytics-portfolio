"""Shared paths and subprocess helpers for the portfolio Streamlit app."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

# This file lives in streamlit_portfolio/; repo root is one level up (sibling project folders).
REPO_ROOT = Path(__file__).resolve().parent.parent


def run_in_project(project_dir: str, module: str) -> tuple[int, str, str]:
    """Run ``python -m <module>`` with cwd set to ``REPO_ROOT / project_dir``."""
    cwd = REPO_ROOT / project_dir
    proc = subprocess.run(
        [sys.executable, "-m", module],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.returncode, proc.stdout or "", proc.stderr or ""
