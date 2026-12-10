"""Categorisation check on fixed random samples (seed 7). analyst_category = the analyst's own reading of the product title/page
(a judgement, not measured data). Compares retailer category (mapped), our keyword classifier, and DealOasis' category."""
import csv, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent; REPO = ROOT.parent
P, B, H, A, O, F, S, E, SA = "Perfume & fragrances", "Beauty & skincare", "Home & living", "Home appliances", "Other useful consumer products", "Fashion", "Sportswear & lifestyle", "Electronics", "Smartphones & accessories"
NEW_LABELS = [P,F,P,B,B,P,P,F,B,P,B,B,P,F,B,P,P,P,B,B] + [P]*10 + [H,H,A,H,H,A,A,A,H,A] + [O,H,A,A,H,A,A,H,O,H] + [F,F,F,F,S,F,F,F,F,F]
CUR_LABELS = [H,F,P,F,F,S,H,F,E,F,F,A,A,H,F,H,F,B,F,F,F,F,F,F,E,E,E,F,O,SA]
DOMAP = {"Fashion": F, "Home & Garden": H, "Electronics": E, "Beauty": B, "Sports": S}
new = {r["uid"]: r for r in csv.DictReader(open(ROOT / "data/new_records.csv"))}
cur = {r["uid"]: r for r in csv.DictReader(open(REPO / "deal-optimization/data/universe.csv"))}
rows = []
for uid, lab in zip(open(ROOT / "data/cat_sample_new_uids.txt").read().split(), NEW_LABELS):
    r = new[uid]; m = r["retailer_category_mapped"]; k = r["keyword_category"]
    rows.append({"sample": "B: category-page records", "uid": uid, "retailer": r["retailer"], "title": r["title"], "source_category_verbatim": r["retailer_category"],
                 "source_category_mapped": m or "(not informative)", "keyword_category": k, "analyst_category": lab,
                 "source_category_correct": "n/a" if not m else ("yes" if m == lab else "no"), "keyword_correct": "yes" if k == lab else "no",
                 "source_then_keyword_correct": "yes" if (m or k) == lab else "no"})
for uid, lab in zip(open(ROOT / "data/cat_sample_current_uids.txt").read().split(), CUR_LABELS):
    r = cur[uid]; m = DOMAP.get(r["source_category"], ""); k = r["category"]
    rows.append({"sample": "A: current DealOasis records", "uid": uid, "retailer": r["retailer"], "title": r["title"], "source_category_verbatim": "DealOasis: " + r["source_category"],
                 "source_category_mapped": m or "(not informative)", "keyword_category": k, "analyst_category": lab,
                 "source_category_correct": "n/a" if not m else ("yes" if m == lab else "no"), "keyword_correct": "yes" if k == lab else "no",
                 "source_then_keyword_correct": "yes" if (m or k) == lab else "no"})
with open(ROOT / "CATEGORIZATION_SAMPLE.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import Counter
for s in ("B: category-page records", "A: current DealOasis records"):
    xs = [r for r in rows if r["sample"] == s]
    print(s, len(xs), "source category:", dict(Counter(r["source_category_correct"] for r in xs)), "keyword:", dict(Counter(r["keyword_correct"] for r in xs)),
          "source-then-keyword:", dict(Counter(r["source_then_keyword_correct"] for r in xs)))
