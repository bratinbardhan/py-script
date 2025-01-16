import csv

def strip_empty_rows(src, dst):
    with open(src, newline="", encoding="utf-8") as fin, open(dst, "w", newline="", encoding="utf-8") as fout:
        writer = csv.writer(fout)
        for row in csv.reader(fin):
            if any(cell.strip() for cell in row):
                writer.writerow([c.strip() for c in row])
