import json
from pathlib import Path

DB = Path("tasks.json")

def load_tasks():
    return json.loads(DB.read_text(encoding="utf-8")) if DB.exists() else []
