from typing import Dict

# Mapping of common variants to canonical column names
CANONICAL_COLUMNS = {
    'product_name': ['product name', 'product_name', 'name', 'title'],
    'price': ['price', 'selling price', 'price_lkr', 'cost'],
    'units_sold': ['units_sold', 'units sold', 'sold', 'sales'],
    'overall_review_count': ['overall review_count', 'overall review_count', 'reviews', 'overall review_count', 'overall_review_count'],
    'seller_region': ['seller region', 'seller_region', 'seller', 'origin']
}


def map_columns(columns: list) -> Dict[str, str]:
    """Return a mapping from canonical names to actual column names present in the dataset."""
    lowered = {c.lower().strip(): c for c in columns}
    mapping = {}
    for canon, variants in CANONICAL_COLUMNS.items():
        for v in variants:
            if v.lower() in lowered:
                mapping[canon] = lowered[v.lower()]
                break
    return mapping


def apply_mapping(df, mapping: Dict[str, str]):
    """Rename dataframe columns according to mapping to canonical names expected elsewhere."""
    rename_map = {}
    # target names used across code
    target_names = {
        'product_name': 'Product_Name',
        'price': 'Price',
        'units_sold': 'Units_Sold',
        'overall_review_count': 'Overall Review_Count',
        'seller_region': 'Seller Region'
    }
    for canon, actual in mapping.items():
        if canon in target_names:
            rename_map[actual] = target_names[canon]
    if rename_map:
        return df.rename(columns=rename_map)
    return df
