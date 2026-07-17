import pandas as pd
from src.features.feature_engineering import compute_popularity, compute_opportunity_score


def test_popularity_normalization():
    df = pd.DataFrame({'Units_Sold_Cleaned':[0,50,100], 'Overall Review_Count':[0,5,10]})
    df2 = compute_popularity(df, {'units':0.7,'reviews':0.3})
    assert 'Popularity_Score' in df2.columns
    assert df2['Popularity_Score'].max() > df2['Popularity_Score'].min()


def test_opportunity_score_computation():
    df = pd.DataFrame({
        'Product_Name':['a','b'],
        'Price_Cleaned':[1000,2000],
        'Units_Sold_Cleaned':[10,20],
        'Overall Review_Count':[1,2],
        'Category':['A','B']
    })
    df2 = compute_opportunity_score(df)
    assert 'Opportunity_Score' in df2.columns
