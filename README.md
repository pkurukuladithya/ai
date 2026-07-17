# Sri Lanka E-Commerce Market Intelligence System

Production-style repository for analyzing Daraz Sri Lanka product data and producing business intelligence, labels, models, reporting, and a web interface.

- Project: market intelligence for electronics on Daraz LK
- Structure: modular Python package under `src/`
- Goals: data pipeline, feature engineering, business rules, ML models, reporting, visualizations, and UI

## Quickstart

Follow these steps to run the project and launch the Flask web interface.

Windows (PowerShell) — recommended

1. Open PowerShell and change directory to the project root:

```powershell
cd C:\Users\<you>\Desktop\python\ai\market_intelligence_system
```

2. Create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

3. Prepare data (place your raw Excel / CSV file in `data/raw/`):

```powershell
# copy or move your dataset into data/raw/
```

4. (Optional) Run the preprocessing pipeline and generate reports locally:

```powershell
python -m src.main --run-pipeline
python -m src.main --train-models
python -m src.main --generate-report
```

5. Start the Flask web interface (two options):

- Using the provided runner script (Windows-friendly):

```powershell
python scripts\run_flask.py
```

- Or using Flask's builtin runner (cross-platform):

```powershell
set FLASK_APP=src.web.app:create_app
set FLASK_ENV=development
flask run --host=127.0.0.1 --port=5000
```

6. Open the app in your browser:

```text
http://127.0.0.1:5000
```

Cross-platform (macOS / Linux)

1. From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Start the app (example using Flask runner):

```bash
export FLASK_APP=src.web.app:create_app
export FLASK_ENV=development
flask run --host=127.0.0.1 --port=5000
```

Notes and tips

- If you use the `scripts/run_flask.py` helper it will locate and run the app for you — this is the simplest option on Windows.
- The UI uses Tailwind via CDN so there is no frontend build step required.
- If you need a different port, pass `--port <N>` to `flask run` or update the runner script.
- Logs and errors will print to the terminal where you started the server.
- To stop the server press Ctrl+C in the terminal.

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
