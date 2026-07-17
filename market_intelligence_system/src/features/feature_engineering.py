import pandas as pd
import numpy as np
from typing import Dict


def min_max(series: pd.Series) -> pd.Series:
    return (series - series.min()) / (series.max() - series.min() + 1e-9)


def compute_popularity(df: pd.DataFrame, weights: Dict[str, float]) -> pd.DataFrame:
    df = df.copy()
    df['norm_units_sold'] = min_max(df['Units_Sold_Cleaned'])
    df['norm_reviews'] = min_max(df['Overall Review_Count'].fillna(0))
    df['Popularity_Score'] = (df['norm_units_sold'] * weights.get('units', 0.7) + df['norm_reviews'] * weights.get('reviews', 0.3)) * 100
    return df


def compute_estimated_revenue(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df['Estimated_Revenue'] = df['Units_Sold_Cleaned'] * df['Price_Cleaned']
    return df


def compute_competition_score(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    cat_counts = df['Category'].value_counts()
    max_count = cat_counts.max()
    df['Competition_Score'] = df['Category'].apply(lambda x: (1.0 - (cat_counts[x] / (max_count + 1))) * 100)
    return df


def assign_price_band(df: pd.DataFrame, bands: list) -> pd.DataFrame:
    df = df.copy()
    def band_of(price: float) -> str:
        try:
            p = float(price)
        except Exception:
            return 'Unknown'
        for b in bands:
            try:
                bmin = float(b.get('min', 0))
                bmax = float(b.get('max', 1e12))
            except Exception:
                continue
            if bmin <= p < bmax:
                return b.get('name', 'Unknown')
        return 'Unknown'
    df['Price_Band'] = df['Price_Cleaned'].apply(band_of)
    return df


def calc_price_attractiveness(price: float) -> float:
    try:
        p = float(price)
    except Exception:
        return 0.0
    if p < 1000:
        return 60.0
    elif 1000 <= p < 5000:
        return 100.0
    elif 5000 <= p < 15000:
        return 85.0
    else:
        return 40.0


def compute_opportunity_score(df: pd.DataFrame, weights: dict = None) -> pd.DataFrame:
    df = df.copy()
    if weights is None:
        weights = {'popularity':0.4, 'price':0.3, 'competition':0.3}
    # ensure necessary columns exist
    if 'Popularity_Score' not in df.columns:
        df = compute_popularity(df, {'units':0.7, 'reviews':0.3})
    if 'Competition_Score' not in df.columns:
        df = compute_competition_score(df)
    df['Price_Attractiveness'] = df['Price_Cleaned'].apply(calc_price_attractiveness)
    df['Opportunity_Score'] = (
        df['Popularity_Score'] * weights.get('popularity',0.4) +
        df['Price_Attractiveness'] * weights.get('price',0.3) +
        df['Competition_Score'] * weights.get('competition',0.3)
    )
    return df
