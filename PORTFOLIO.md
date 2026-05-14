# Data analytics portfolio (local)

Use these folders as separate GitHub repos or sections on your site. Each project includes a README with objectives, methods, and how to run.

| Project | Focus | Stack |
|--------|--------|--------|
| [retail-sales-analytics](./retail-sales-analytics/) | Revenue trends, product & region KPIs | Python, pandas, matplotlib |
| [customer-churn-ml](./customer-churn-ml/) | Churn drivers, classification, evaluation | Python, pandas, scikit-learn |
| [ecommerce-sql-analytics](./ecommerce-sql-analytics/) | Business questions in SQL + summaries | SQLite, SQL, Python |
| [ab-test-conversion](./ab-test-conversion/) | Randomized experiment, rates, chi-square, CIs | Python, pandas, scipy, matplotlib |

**Tip for your portfolio site:** one paragraph per project (problem → approach → outcome), 1–2 screenshots from `outputs/`, and a link to the repo.

## Live demo (one URL for all projects)

The **Streamlit hub** in [`streamlit_portfolio/Home.py`](./streamlit_portfolio/Home.py) runs every pipeline in the browser. Deploy it with the root [`requirements.txt`](./requirements.txt) and the steps in [`DEPLOY.md`](./DEPLOY.md) (Streamlit Community Cloud or Docker). After deploy, add your public Streamlit URL here and on your résumé.

## How to attach these to your portfolio

1. **GitHub:** Create one public repo per folder (or a monorepo with clear per-project README links). Pin the two or three strongest repos on your profile.
2. **Personal site:** For each project, add a short case study: business question, data source (synthetic vs. public), methods, key metric or decision, and what you would do next.
3. **Artifacts:** After running each project, capture PNGs or PDFs from `outputs/` plus one table or metric line recruiters can skim in under ten seconds.
4. **COVID19 folder:** Optional starter scripts that pull external data (`COVID19/data/download_data.py`). Treat as advanced only if you document dependencies and runtime; the four projects above are self-contained and faster to demo.
