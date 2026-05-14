"""Run analytical SQL and write a markdown summary for portfolios."""

from __future__ import annotations

import re
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DB_PATH = DATA / "ecommerce.db"
OUT = ROOT / "outputs"
QUERIES_FILE = ROOT / "queries.sql"


def _parse_queries(sql_text: str) -> dict[str, str]:
    pattern = re.compile(r"--\s*===\s*([a-zA-Z0-9_]+)\s*===\s*(.*?);", re.S)
    return {name: body.strip() for name, body in pattern.findall(sql_text)}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    if not DB_PATH.exists():
        raise SystemExit(f"Missing database. Run: python -m src.build_db  ({DB_PATH})")

    sql_text = QUERIES_FILE.read_text(encoding="utf-8")
    queries = _parse_queries(sql_text)
    if not queries:
        raise SystemExit("No queries parsed from queries.sql (check -- === markers).")

    con = sqlite3.connect(DB_PATH)
    try:
        parts = ["# SQL analytics report\n", f"Database: `{DB_PATH.name}`\n"]
        for name, q in queries.items():
            df = pd.read_sql_query(q, con)
            parts.append(f"\n## {name}\n\n```\n")
            parts.append(df.to_string(index=False))
            parts.append("\n```\n")
        report = "".join(parts)
    finally:
        con.close()

    out_path = OUT / "query_results.md"
    out_path.write_text(report, encoding="utf-8")
    print("Wrote", out_path.resolve())


if __name__ == "__main__":
    main()
