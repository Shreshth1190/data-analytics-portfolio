# E-commerce SQL analytics

**Goal:** Answer common business questions with SQL on a small SQLite database, then summarize in Python.

**What you will find**

- `schema.sql` — star-ish schema (orders, customers, products)
- `queries.sql` — documented analytical queries (revenue, cohort-style counts, product mix)
- `src/build_db.py` — loads synthetic CSVs into SQLite
- `src/run_report.py` — executes queries and writes `outputs/query_results.md`

**Skills demonstrated:** relational modeling, window-style thinking in SQL, joining facts to dimensions, translating questions into queries.

## Setup

```bash
cd ecommerce-sql-analytics
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python -m src.build_db
python -m src.run_report
```

Open `outputs/query_results.md` after the report step.

## Extension ideas

- dbt models on top of the same schema
- Metabase or Superset pointed at `data/ecommerce.db`
