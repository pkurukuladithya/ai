from typing import List
import pandas as pd
from .schema_mapper import map_columns, apply_mapping


REQUIRED_COLUMNS = [
    'Product_Name', 'Price', 'Units_Sold', 'Overall Review_Count', 'Seller Region'
]


def validate_columns(df: pd.DataFrame) -> List[str]:
    """Return list of missing required columns (empty if all present).

    This function will attempt to detect common column name variants and
    rename them to canonical names before validation.
    """
    # attempt schema mapping
    mapping = map_columns(list(df.columns))
    if mapping:
        df_alias = apply_mapping(df, mapping)
    else:
        df_alias = df
    missing = [c for c in REQUIRED_COLUMNS if c not in df_alias.columns]
    return missing
