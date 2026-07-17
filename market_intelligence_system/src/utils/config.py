from pathlib import Path
from typing import Any, Dict
import yaml


def load_config(path: str | Path) -> Dict[str, Any]:
    """Load YAML configuration file and return as dictionary."""
    with open(path, 'r', encoding='utf-8') as fh:
        return yaml.safe_load(fh)
