from src.data.cleaner import clean_price, clean_units_sold


def test_clean_price_numeric():
    assert clean_price('Rs. 1,234') == 1234.0
    assert clean_price(1500) == 1500.0


def test_clean_units_k():
    assert clean_units_sold('3.5k sold') == 3500.0
    assert clean_units_sold('2m') == 2000000.0
    assert clean_units_sold(None) == 0.0
