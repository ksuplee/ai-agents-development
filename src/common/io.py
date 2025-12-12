import json
from datetime import datetime
from pathlib import Path

def save_json(obj, path: str | Path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")

def now_ts():
    return datetime.now().strftime("%Y%m%d_%H%M%S")
