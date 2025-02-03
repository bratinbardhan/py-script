from pathlib import Path

def list_by_ext(folder, ext=".py"):
    return sorted(p for p in Path(folder).rglob(f"*{ext}") if p.is_file())
