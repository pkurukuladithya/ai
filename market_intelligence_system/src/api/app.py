from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
import pandas as pd


class ProductIn(BaseModel):
    Product_Name: str
    Price: float
    Units_Sold: str = ''
    Overall_Review_Count: int = 0
    Seller_Region: str = 'Local'


def create_app():
    app = FastAPI(title='Market Intelligence API')

    @app.post('/predict')
    def predict(item: ProductIn):
        data = pd.DataFrame([item.dict()])
        # minimal preprocessing to match pipeline
        from ..data.cleaner import clean_dataframe
        from ..features.category_detection import apply_categorization
        from ..features.feature_engineering import compute_popularity, compute_estimated_revenue, compute_competition_score
        project_root = Path(__file__).resolve().parents[2]
        cfg = pd.read_json(project_root / 'config' / 'config.yaml') if False else None
        df = clean_dataframe(data)
        df = apply_categorization(df)
        # use default weights
        df = compute_popularity(df, {'units':0.7,'reviews':0.3})
        df = compute_estimated_revenue(df)
        df = compute_competition_score(df)
        from ..models.load_model import load_model
        model = load_model(project_root / 'models' / 'demand_model.joblib')
        features = ['Popularity_Score', 'Price_Cleaned', 'Units_Sold_Cleaned','Overall Review_Count', 'Competition_Score', 'Estimated_Revenue']
        X = df[features].fillna(0)
        pred = model.predict(X)[0]
        prob = float(model.predict_proba(X).max()) if hasattr(model, 'predict_proba') else None
        return {'prediction': str(pred), 'confidence': prob}

    return app
