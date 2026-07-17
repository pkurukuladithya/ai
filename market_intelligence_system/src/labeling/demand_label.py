import pandas as pd


def classify_by_quantiles(df: pd.DataFrame, score_col: str = 'Popularity_Score') -> pd.DataFrame:
    df = df.copy()
    q25 = df[score_col].quantile(0.25)
    q75 = df[score_col].quantile(0.75)
    def cls(v):
        if v >= q75:
            return 'High'
        elif v >= q25:
            return 'Medium'
        else:
            return 'Low'
    df['Demand_Level_Label'] = df[score_col].apply(cls)
    df['Estimated Demand Level'] = df['Demand_Level_Label'].map({'Low':1.0,'Medium':2.0,'High':3.0})
    return df
