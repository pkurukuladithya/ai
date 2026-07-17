# Sri Lanka E-Commerce Market Intelligence System

Production-style repository for analyzing Daraz Sri Lanka product data and producing business intelligence, labels, models, reporting, and a web interface.

- Project: market intelligence for electronics on Daraz LK
- Structure: modular Python package under `src/`
- Goals: data pipeline, feature engineering, business rules, ML models, reporting, visualizations, and UI

## Quickstart

1. Create a virtual environment and install requirements

```powershell
first run this...
cd ai/market_intelligence_system
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

2. Place the raw dataset under `data/raw/` (for example `Electronic Items Daraz.xlsx`).

3. Run preprocessing and pipeline

```powershell
python -m src.main --run-pipeline
```

4. Train models and generate reports

```powershell
python -m src.main --train-models
python -m src.main --generate-report
```

5. Start the Flask web interface

```powershell
python scripts\run_flask.py
```

6. Open the app in your browser:

```text
http://127.0.0.1:5000
```

## Web interface features

- Dashboard showing generated PDF reports and figure previews
- Interactive demand prediction form
- Explanation page describing the pipeline and model steps

## Project structure

- `src/`: application code
- `src/web/`: Flask UI
- `data/raw/`: raw Excel files
- `data/processed/`: cleaned dataset outputs
- `models/`: trained model artifacts
- `reports/`: generated PDF and Excel reports
- `figures/`: chart images used by the UI
