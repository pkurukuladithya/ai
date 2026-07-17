from pathlib import Path
import pandas as pd
# Resolve dataset relative to project root (two levels up from this script)
project_root = Path(__file__).resolve().parents[1]
p = project_root / 'data' / 'raw' / 'Electronic Items Daraz.xlsx'
print('Exists:', p.exists())
if not p.exists():
    raise SystemExit('File not found')
try:
    df = pd.read_excel(p)
    print('Columns:')
    for c in df.columns:
        print('-', repr(str(c)))
    print('\nFirst row sample:')
    print(df.head(1).to_dict(orient='records'))
except Exception as e:
    print('ERROR_LOADING:', e)
