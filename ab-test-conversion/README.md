# A/B test — conversion analysis

**Goal:** Analyze a randomized experiment (control vs. treatment) with classical statistics and portfolio-ready charts.

**What you will find**

- Synthetic experiment assignments and binary conversions (fixed seed)
- Conversion rates by arm, difference in proportions with a normal-approximation confidence interval
- Pearson chi-square test for independence (2×2 table)
- Bar chart of rates with labels and a short markdown summary in `outputs/`

**Skills demonstrated:** experimental design thinking, proportion metrics, inferential statistics, clear communication of uncertainty.

## Setup

```bash
cd ab-test-conversion
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python -m src.generate_experiment
python -m src.run_analysis
```

Artifacts: `outputs/conversion_by_arm.png`, `outputs/experiment_summary.md`, `data/experiment_assignments.csv`.

## Extension ideas

- Bayesian Beta-Binomial posteriors per arm
- Sequential testing or peeking correction (if you simulate repeated looks)
- Swap synthetic CSV for exports from your warehouse or an A/B vendor API
