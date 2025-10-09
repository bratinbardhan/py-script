import csv

def strip_empty_rows(src, dst):
    with open(src, newline="", encoding="utf-8") as fin, open(dst, "w", newline="", encoding="utf-8") as fout:
        writer = csv.writer(fout)
        for row in csv.reader(fin):
            if any(cell.strip() for cell in row):
                writer.writerow([c.strip() for c in row])

def safe_write_text(path, content):
    from pathlib import Path
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")

def dedupe_preserve_order(items):
    seen = set()
    return [x for x in items if not (x in seen or seen.add(x))]

def chunk_list(items, size):
    return [items[i:i + size] for i in range(0, len(items), size)]

def normalize_spaces(text):
    return " ".join(text.split())
