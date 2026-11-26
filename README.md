# Hospital Operations Intelligence

An AI-assisted portfolio demonstration of healthcare operations analytics using Python, SQLite, pandas, Plotly and Streamlit.

## Business question
Which departments have the lowest instrument readiness, and how does readiness change over time?

## Features
- Department and date filters
- SQL-powered case counts, readiness and tray volume KPIs
- Interactive departmental and daily trend charts
- Filtered CSV export
- Four automated analytics tests

## Run locally
```bash
python3 -m pip install -r requirements.txt
python3 -m unittest -v
python3 -m streamlit run app.py
```

## Data and methodology
The included 1,000 records are reproducible synthetic data generated with seed 42. Readiness is on time when minutes_before_case >= 0. On-time rate = on-time cases / total cases. Late readiness does not establish actual surgical delays. No real patients or hospital performance data are represented.

## Files
- app.py: interactive dashboard
- analytics.py: data generation and SQL analytics
- cases.csv: synthetic records
- test_analytics.py: automated tests
- requirements.txt: dependencies

## Status
AI-assisted prototype. Analytics tests executed; dashboard browser rendering and personal execution remain to be verified.
