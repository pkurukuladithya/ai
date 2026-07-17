from src.data.loader import load_excel
from pathlib import Path
import pytest


def test_load_missing_file_raises():
    p = Path('data/raw/this_file_does_not_exist.xlsx')
    with pytest.raises(FileNotFoundError):
        load_excel(p)
