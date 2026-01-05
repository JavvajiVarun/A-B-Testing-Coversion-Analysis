# Website Conversion A/B Testing Analysis

This project evaluates the causal impact of a CTA text change on website signup conversion rates.

## What this project does
- Simulates a randomized A/B experiment
- Computes conversion rates by variant
- Runs hypothesis testing (z-test)
- Uses bootstrap to estimate confidence intervals
- Estimates incremental signups
- Provides actionable product recommendations

## How to run

```bash
pip install -r requirements.txt
python Data/generate_data.py --output Data/ab_data.csv --n 200000
python analysis/ab_test_analysis.py --input Data/ab_data.csv --output_dir results
