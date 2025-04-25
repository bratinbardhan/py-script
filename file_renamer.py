from pathlib import Path

def batch_rename(folder, prefix="item_"):
    for idx, p in enumerate(sorted(Path(folder).iterdir()), 1):
        if p.is_file():
            p.rename(p.with_name(f"{prefix}{idx}{p.suffix}"))
