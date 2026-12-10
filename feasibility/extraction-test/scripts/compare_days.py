"""Repeatability / price-change check between two collection days for a source.
Usage: compare_days.py DAY1 DAY2 [source]  -> writes runs/DAY2/<source>_compare_DAY1.csv and prints a summary."""
import sys, csv
from common import day_dir
d1, d2 = sys.argv[1], sys.argv[2]; src = sys.argv[3] if len(sys.argv) > 3 else "centrepoint"
def load(d):
    p = day_dir(d) / f"{src}_products.csv"
    return {r["sku"]: r for r in csv.DictReader(open(p))} if p.exists() else {}
a, b = load(d1), load(d2)
rows = []
for sku in sorted(set(a) | set(b)):
    x, y = a.get(sku), b.get(sku)
    st = "only_day1" if not y else "only_day2" if not x else "same"
    ch = []
    if x and y:
        for f in ["title", "brand", "variant", "current_price", "previous_price", "availability", "image_url", "listing_page"]:
            if x[f] != y[f]: ch.append(f)
        if ch: st = "changed"
    rows.append({"sku": sku, "status": st, "changed_fields": "|".join(ch),
                 "price_day1": x["current_price"] if x else "", "price_day2": y["current_price"] if y else "",
                 "prev_day1": x["previous_price"] if x else "", "prev_day2": y["previous_price"] if y else "",
                 "page_day1": x["listing_page"] if x else "", "page_day2": y["listing_page"] if y else ""})
out = day_dir(d2) / f"{src}_compare_{d1}.csv"
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["sku"]); w.writeheader(); w.writerows(rows)
from collections import Counter
print(src, d1, "->", d2, "day1", len(a), "day2", len(b), dict(Counter(r["status"] for r in rows)))
print("price changes:", sum(1 for r in rows if "current_price" in r["changed_fields"]), "| moved page:", sum(1 for r in rows if "listing_page" in r["changed_fields"]))
