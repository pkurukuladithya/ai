from pathlib import Path
import pandas as pd
from typing import Union


def load_excel(path: Union[str, Path]) -> pd.DataFrame:
    """Load an Excel file into a pandas DataFrame.

    Args:
        path: path to the Excel file
    Returns:
        DataFrame
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Dataset not found: {p}")
    df = pd.read_excel(p)
    df.columns = df.columns.str.strip()
    # Apply flexible mapping to normalize columns early
    try:
        from .schema_mapper import map_columns, apply_mapping
        mapping = map_columns(list(df.columns))
        if mapping:
            df = apply_mapping(df, mapping)
    except Exception:
        pass
    return df
