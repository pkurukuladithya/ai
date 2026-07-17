from src.data.schema_mapper import map_columns, apply_mapping
import pandas as pd


def test_map_columns_detects_variants():
    cols = ['Product Name', 'Selling Price', 'Sold', 'Reviews', 'Seller']
    mapping = map_columns(cols)
    assert 'product_name' in mapping
    assert 'price' in mapping


def test_apply_mapping_renames_df():
    df = pd.DataFrame({'Product Name':['A'], 'Selling Price':[100]})
    mapping = map_columns(list(df.columns))
    df2 = apply_mapping(df, mapping)
    assert 'Product_Name' in df2.columns
    assert 'Price' in df2.columns
