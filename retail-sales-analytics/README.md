# Retail sales analytics

**Goal:** Turn transactional sales into executive-ready KPIs and charts.

**What you will find**

- Reproducible sample data (fixed random seed) resembling store-level transactions
- Monthly revenue trend, revenue by region, and top products
- Figures written to `outputs/` for screenshots on a portfolio or deck

**Skills demonstrated:** exploratory analysis, aggregation, time series slicing, visualization, clear narrative in code comments.

## Setup

```bash
cd retail-sales-analytics
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python -m src.run_analysis
```

Open `outputs/` for PNG charts.

## Extension ideas

- RFM segments for customers
- Streamlit or Power BI layer on the same aggregates
- Replace sample generator with your own CSV schema
