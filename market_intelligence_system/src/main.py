"""Entry point for running the data pipeline and training.

Usage:
    python -m src.main --run-pipeline
"""
from pathlib import Path
import argparse
from .utils.logger import get_logger
from .utils.config import load_config
from .data.loader import load_excel
from .data.validator import validate_columns
from .data.cleaner import clean_dataframe
from .features.feature_engineering import compute_popularity, compute_estimated_revenue, compute_competition_score, assign_price_band
from .labeling.demand_label import classify_by_quantiles
from .features.category_detection import apply_categorization

logger = get_logger('market-intel')


def run_pipeline(project_root: Path):
    cfg = load_config(project_root / 'config' / 'config.yaml')
    raw_path = project_root / cfg['dataset']['raw_dir'] / cfg['dataset']['raw_file']
    logger.info(f"Loading dataset from {raw_path}")
    df = load_excel(raw_path)
    missing = validate_columns(df)
    if missing:
        logger.error(f"Missing required columns: {missing}")
        return
    df_clean = clean_dataframe(df)
    # Categorize products before downstream feature computations
    df_clean = apply_categorization(df_clean)
    df_feat = compute_popularity(df_clean, cfg['business_rules']['popularity_weights'])
    df_feat = compute_estimated_revenue(df_feat)
    df_feat = compute_competition_score(df_feat)
    df_feat = assign_price_band(df_feat, cfg['business_rules']['price_bands'])
    df_feat = classify_by_quantiles(df_feat)
    out_path = project_root / cfg['dataset']['processed_dir'] / 'processed.xlsx'
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df_feat.to_excel(out_path, index=False)
    logger.info(f"Processed dataset saved to {out_path}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--run-pipeline', action='store_true', help='Run full preprocessing pipeline')
    parser.add_argument('--train-models', action='store_true', help='Train ML models using processed dataset')
    parser.add_argument('--predict', nargs=1, help='Predict using trained models. Provide CSV file path of new products')
    parser.add_argument('--serve', action='store_true', help='Start a REST API server (FastAPI) for predictions')
    parser.add_argument('--generate-report', action='store_true', help='Generate full report (CSV, Excel, PNG, PDF) from processed data')
    args = parser.parse_args()
    if args.run_pipeline:
        run_pipeline(Path(__file__).resolve().parents[1])
    elif args.train_models:
        from .models.train_pipeline import run_training
        run_training(Path(__file__).resolve().parents[1])
    elif args.predict:
        from .models.predict import predict_from_dataframe
        model_path = Path(__file__).resolve().parents[1] / 'models' / 'demand_model.joblib'
        csv_path = Path(args.predict[0])
        import pandas as pd
        df_new = pd.read_csv(csv_path)
        # reuse loader cleaning mapping
        from .data.cleaner import clean_dataframe
        df_clean = clean_dataframe(df_new)
        from .features.category_detection import apply_categorization
        df_clean = apply_categorization(df_clean)
        # compute minimal features
        from .features.feature_engineering import compute_popularity, compute_estimated_revenue, compute_competition_score
        cfg = load_config(Path(__file__).resolve().parents[1] / 'config' / 'config.yaml')
        df_feat = compute_popularity(df_clean, cfg['business_rules']['popularity_weights'])
        df_feat = compute_estimated_revenue(df_feat)
        df_feat = compute_competition_score(df_feat)
        features = ['Popularity_Score', 'Price_Cleaned', 'Units_Sold_Cleaned','Overall Review_Count', 'Competition_Score', 'Estimated_Revenue']
        out = predict_from_dataframe(df_feat, model_path, features)
        out_path = csv_path.parent / (csv_path.stem + '_predictions.csv')
        out.to_csv(out_path, index=False)
        print('Predictions saved to', out_path)
    elif args.generate_report:
        from .report_generator import generate_report
        generate_report(Path(__file__).resolve().parents[1])
    elif args.serve:
        try:
            from .api.app import create_app
            app = create_app()
            import uvicorn
            uvicorn.run(app, host='127.0.0.1', port=8000)
        except Exception as e:
            print('Failed to start server:', e)
    else:
        print('Run with --run-pipeline to execute the preprocessing pipeline')
