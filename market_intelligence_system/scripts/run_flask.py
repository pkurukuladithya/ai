from pathlib import Path
import os
project_root = Path(__file__).resolve().parents[1]
os.environ['PYTHONPATH'] = str(project_root)
from src.web.app import create_app
app = create_app(project_root)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
