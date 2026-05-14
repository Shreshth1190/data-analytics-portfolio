# Put the portfolio hub on the internet

This repository is wired so all four analytics projects can be explored from one **Streamlit** app in `streamlit_portfolio/`. The app runs each project’s existing `python -m src…` entrypoints and displays the generated charts and reports.

I cannot log into your GitHub or Streamlit account from here; use one of the options below after you push this folder to GitHub.

## Option A — Streamlit Community Cloud (free, simplest)

1. Create a **public** GitHub repository and push the entire `Projects` tree (this monorepo), including `requirements.txt` at the root and the `streamlit_portfolio/` folder.
2. Sign in at [https://streamlit.io/cloud](https://streamlit.io/cloud) with GitHub.
3. **New app** → pick the repo → branch `main` (or your default).
4. Set **Main file path** to: `streamlit_portfolio/Home.py`
5. Leave **App URL** as offered, or choose a subdomain. Deploy.

Streamlit Cloud installs dependencies from the **repository root** `requirements.txt` by default. This repo includes that file for the hub.

**Note:** The app writes PNG/CSV/Markdown files under each project’s `outputs/` (and SQLite under `ecommerce-sql-analytics/data/`). On Cloud, the filesystem is ephemeral between restarts, which is fine for a demo: each visit rebuilds artifacts when you open a page or click regenerate.

## Option B — Docker (Fly.io, Render, Railway, your VPS)

From the repository root (where this `DEPLOY.md` lives):

```bash
docker build -t portfolio-hub .
docker run -p 8501:8501 portfolio-hub
```

Then open `http://localhost:8501`.

Use the same image on any host that supports containers; map port **8501** and set the platform’s public HTTP routing to that port.

## Option C — Local share (temporary link)

For a quick demo without GitHub:

```bash
pip install -r requirements.txt
streamlit run streamlit_portfolio/Home.py
```

Use [Streamlit’s tunnel](https://docs.streamlit.io/) or your own reverse proxy if you need a public URL temporarily.

## Checklist before going public

- Remove or redact anything you do not want public under `COVID19/` or other folders.
- Confirm `outputs/` do not contain real data (these demos use synthetic generators).
- Add your live Streamlit URL to `PORTFOLIO.md` or your personal site once deployed.
