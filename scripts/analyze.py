"""Summarize the 18-metro US building permit open-data sample CSV."""
import csv
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "metro-permits.csv"

with CSV_PATH.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

src = sum(int(r["source_rows"]) for r in rows)
dist = sum(int(r["distinct_permits"]) for r in rows)
with_val = sum(int(r["permits_with_valuation"]) for r in rows)
without_val = sum(int(r["permits_without_valuation"]) for r in rows)

print(f"Metros: {len(rows)} | Source rows: {src} | Distinct permits: {dist}")
print(f"With usable valuation: {with_val} | Without valuation: {without_val}")
print()
for r in sorted(rows, key=lambda x: -int(x["permits_with_valuation"])):
    med = f"${float(r['reported_median_usd']):,.2f}" if r["reported_median_usd"] else "None"
    print(f"  {r['metro']}: {r['distinct_permits']} permits | {r['permits_with_valuation']} valued | median {med}")
