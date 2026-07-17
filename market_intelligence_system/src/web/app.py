from flask import Flask, render_template, request, redirect, url_for, send_from_directory, abort
from pathlib import Path
import pandas as pd

from ..models.load_model import load_model
from ..data.cleaner import clean_dataframe, estimate_finances
from ..features.category_detection import apply_categorization
from ..features.feature_engineering import compute_popularity, compute_estimated_revenue, compute_competition_score, compute_opportunity_score


def create_app(project_root: Path | None = None):
    if project_root is None:
        project_root = Path(__file__).resolve().parents[2]
    app = Flask(__name__, template_folder=str(Path(__file__).resolve().parents[0] / 'templates'))

    @app.route('/')
    def index():
        # Pipeline steps for audience
        steps = [
            'Load Excel dataset from data/raw/',
            'Validate & map columns to canonical schema',
            'Clean prices, units sold, seller region',
            'Feature engineering: popularity, competition, price bands',
            'Business rules: demand labeling, opportunity score',
            'Train models: classification & regression',
            'Generate reports and visualizations'
        ]
        reports_dir = project_root / 'reports'
        figures_dir = project_root / 'figures'
        report_files = [p.name for p in reports_dir.glob('*.pdf')] if reports_dir.exists() else []
        fig_files = [p.name for p in figures_dir.glob('*') if p.suffix.lower() in ('.png', '.jpg', '.jpeg', '.gif')] if figures_dir.exists() else []
        return render_template('index.html', steps=steps, reports=report_files, figs=fig_files)

    @app.route('/predict', methods=['GET', 'POST'])
    def predict():
        model_path = project_root / 'models' / 'demand_model.joblib'
        features = ['Popularity_Score', 'Price_Cleaned', 'Units_Sold_Cleaned', 'Overall Review_Count', 'Competition_Score', 'Estimated_Revenue']
        if request.method == 'POST':
            # gather form inputs
            name = request.form.get('product_name', '')
            price = request.form.get('price', '')
            units_sold = request.form.get('units_sold', '')
            reviews = request.form.get('reviews', 0)
            seller = request.form.get('seller_region', 'Local')
            df = pd.DataFrame([{
                'Product_Name': name,
                'Price': price,
                'Units_Sold': units_sold,
                'Overall Review_Count': int(float(reviews)) if reviews else 0,
                'Seller Region': seller
            }])
            df = clean_dataframe(df)
            df = apply_categorization(df)
            df = compute_popularity(df, {'units': 0.7, 'reviews': 0.3})
            df = compute_estimated_revenue(df)
            df = compute_competition_score(df)
            df = compute_opportunity_score(df)
            model = load_model(model_path)
            X = df[features].fillna(0)
            pred = model.predict(X)[0]
            proba = model.predict_proba(X).max() if hasattr(model, 'predict_proba') else None
            # feature importance if available
            fi = None
            if hasattr(model, 'feature_importances_'):
                fi = dict(zip(features, model.feature_importances_))
            return render_template('predict.html', prediction=pred, confidence=proba, features=df[features].to_dict(orient='records')[0], fi=fi)
        return render_template('predict.html', prediction=None)

    @app.route('/how-it-works')
    def how_it_works():
        return render_template('how_it_works.html')

    @app.route('/figures/<path:filename>')
    def serve_figure(filename: str):
        figures_dir = project_root / 'figures'
        p = figures_dir / filename
        if not p.exists():
            abort(404)
        return send_from_directory(str(figures_dir), filename)

    @app.route('/reports/<path:filename>')
    def serve_report(filename: str):
        reports_dir = project_root / 'reports'
        p = reports_dir / filename
        if not p.exists():
            abort(404)
        return send_from_directory(str(reports_dir), filename)

    return app
