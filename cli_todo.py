import json
from pathlib import Path

DB = Path("tasks.json")

def load_tasks():
    return json.loads(DB.read_text(encoding="utf-8")) if DB.exists() else []

def safe_write_text(path, content):
    from pathlib import Path
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
