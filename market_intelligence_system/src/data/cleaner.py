import pandas as pd
import numpy as np
from typing import Any


def clean_price(val: Any) -> float:
    if pd.isna(val):
        return np.nan
    s = str(val).replace('Rs.', '').replace(',', '').strip()
    try:
        return float(s)
    except Exception:
        return np.nan


def clean_units_sold(val: Any) -> float:
    if pd.isna(val):
        return 0.0
    s = str(val).lower().replace('sold', '').replace('+', '').replace(',', '').strip()
    if not s:
        return 0.0
    multiplier = 1.0
    if 'k' in s:
        multiplier = 1000.0
        s = s.replace('k', '')
    elif 'm' in s:
        multiplier = 1000000.0
        s = s.replace('m', '')
    try:
        return float(s) * multiplier
    except Exception:
        return 0.0


def normalize_seller_region(val: Any) -> str:
    if pd.isna(val):
        return 'Local'
    v = str(val).strip().lower()
    return 'Overseas' if v == 'overseas' else 'Local'


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = df.columns.str.strip()
    df['Price_Cleaned'] = df['Price'].apply(clean_price)
    global_median_price = df['Price_Cleaned'].median()
    df['Price_Cleaned'] = df['Price_Cleaned'].fillna(global_median_price)
    df['Units_Sold_Cleaned'] = df['Units_Sold'].apply(clean_units_sold)
    df['Seller_Region_Type'] = df['Seller Region'].apply(normalize_seller_region)
    # remove exact duplicates
    df = df.drop_duplicates().reset_index(drop=True)
    return df


def estimate_finances(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    def estimate(row):
        price = row.get('Price_Cleaned', 0.0)
        try:
            price = float(price)
        except Exception:
            price = 0.0
        region = row.get('Seller_Region_Type', 'Local')
        if region == 'Local':
            cogs_pct = 0.60
            overhead_pct = 0.10
        else:
            cogs_pct = 0.50
            overhead_pct = 0.25
        cost_price = price * cogs_pct
        overhead = price * overhead_pct
        profit = price - cost_price - overhead
        margin_pct = (profit / price) * 100 if price > 0 else 0.0
        return cost_price, profit, margin_pct
    cols = df.apply(estimate, axis=1, result_type='expand')
    if cols.shape[1] == 3:
        df['Estimated_Cost_Price'] = cols[0]
        df['Estimated_Profit'] = cols[1]
        df['Estimated_Profit_Margin_Pct'] = cols[2]
    return df
