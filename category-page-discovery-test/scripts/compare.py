"""Measure current discovery (DealOasis + 3 Centrepoint pages) vs category/sale-page discovery, same definitions for both.
Writes results/DISCOVERY_COMPARISON.csv, results/metrics.json, CATEGORY_PAGE_PRODUCTS.csv, CATEGORY_PAGE_GOOD_DEALS.csv, VERIFICATION_NEW.csv"""
import csv, json, pathlib, statistics as st, re
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent; REPO = ROOT.parent
def rd(p): return list(csv.DictReader(open(p)))
def f(x):
    try: return float(x)
    except: return None
HIGH = ["Beauty & skincare", "Perfume & fragrances", "Electronics", "Smartphones & accessories", "Laptops"]
SEC = ["Home appliances", "Home & living", "Other useful consumer products"]
LOW = ["Fashion", "Sportswear & lifestyle"]
CATS = HIGH + SEC + LOW + ["Other (grocery / consumables)"]
OLD = [r for r in rd(REPO / "deal-optimization/data/universe.csv") if r["title"]]
NEW = rd(ROOT / "data/new_records.csv")
newp = [r for r in NEW if f(r["current_price"])]
COMB = {r["uid"]: r for r in rd(ROOT / "results/combined_retailer_category/scored.csv")}
KW = {r["uid"]: r for r in rd(ROOT / "results/combined_keyword_category/scored.csv")}
cur_short = rd(REPO / "deal-optimization/FINAL_DEAL_SHORTLIST.csv")
def block(rows, good_rows, label, requests):
    deals = [r for r in rows if r["previous_price_retailer_claimed"]]
    disc = [f(r["computed_discount_pct"]) for r in deals if f(r["computed_discount_pct"]) is not None]
    ret = Counter(r["retailer"] for r in deals); n = len(deals)
    hhi = round(sum((v / n) ** 2 for v in ret.values()), 3) if n else 0
    m = {"method": label, "page_requests": requests, "products_read": len(rows), "deals_with_previous_price": n,
         "share_discounted_pct": round(100 * n / len(rows), 1) if rows else 0,
         "deals_per_page_request": round(n / requests, 2) if requests else "",
         "deals_highest_priority": sum(1 for r in deals if r["category"] in HIGH), "deals_secondary": sum(1 for r in deals if r["category"] in SEC),
         "deals_lower_priority": sum(1 for r in deals if r["category"] in LOW),
         "relevance_highest_priority_share_pct": round(100 * sum(1 for r in deals if r["category"] in HIGH) / n, 1) if n else 0,
         "relevance_highest_or_secondary_share_pct": round(100 * sum(1 for r in deals if r["category"] in HIGH + SEC) / n, 1) if n else 0,
         "retailers_with_deals": len(ret), "top_retailer": ret.most_common(1)[0][0] if ret else "", "top_retailer_share_pct": round(100 * ret.most_common(1)[0][1] / n, 1) if n else 0,
         "retailer_hhi": hhi,
         "claimed_discount_median_pct": round(st.median(disc), 1) if disc else "", "claimed_discount_p25_pct": round(st.quantiles(disc, n=4)[0], 1) if len(disc) > 3 else "",
         "claimed_discount_p75_pct": round(st.quantiles(disc, n=4)[2], 1) if len(disc) > 3 else "",
         "deals_20pct_plus": sum(1 for d in disc if d >= 20), "deals_40pct_plus": sum(1 for d in disc if d >= 40), "deals_over_75pct_suspicious": sum(1 for d in disc if d > 75),
         "good_deals": len(good_rows), "good_highest_priority": sum(1 for r in good_rows if r["category"] in HIGH),
         "good_retailers": len(Counter(r["retailer"] for r in good_rows)), "good_top_retailer_share_pct": round(100 * Counter(r["retailer"] for r in good_rows).most_common(1)[0][1] / len(good_rows), 1) if good_rows else ""}
    for c in CATS: m["deals_" + c] = sum(1 for r in deals if r["category"] == c)
    for c in CATS: m["good_" + c] = sum(1 for r in good_rows if r["category"] == c)
    return m
cur_good = [{"category": r["category"], "retailer": r["retailer"]} for r in cur_short]
newids = {r["uid"] for r in NEW}
new_good = [COMB[u] for u in COMB if u in newids and COMB[u]["classification"] in ("GOOD DEAL", "TOP DEAL")]
pages = json.load(open(ROOT / "data/page_stats.json"))
A = block(OLD, cur_good, "A. current: DealOasis deal pages + 3 Centrepoint listing pages", 330 + 3)
B = block(newp, new_good, "B. retailer category / sale pages (this test)", len(pages))
nn = {r["uid"]: r for r in NEW}
Bs = block([r for r in newp if r["page_type"] == "sale"], [r for r in new_good if nn[r["uid"]]["page_type"] == "sale"], "B1. sale pages only", sum(1 for p in pages if p["page_type"] == "sale"))
Bc = block([r for r in newp if r["page_type"] == "category"], [r for r in new_good if nn[r["uid"]]["page_type"] == "category"], "B2. category pages only", sum(1 for p in pages if p["page_type"] == "category"))
newonly = [r for r in newp if "already in current universe" not in r["notes"]]
Bn = block(newonly, [r for r in new_good if "already in current universe" not in nn[r["uid"]]["notes"]], "B3. B minus products already in A", len(pages))
rows = [A, B, Bs, Bc, Bn]
keys = list(rows[0].keys())
(ROOT / "results").mkdir(exist_ok=True)
with open(ROOT / "DISCOVERY_COMPARISON.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(rows)
# combined shortlist effect
comb_short = sorted([r for r in COMB.values() if r["shortlist_rank"]], key=lambda r: int(r["shortlist_rank"]))
cur_ids = [r for r in rd(REPO / "deal-optimization/data/final_shortlist_uids.txt".replace(".txt", ".txt"))] if False else [l.strip() for l in open(REPO / "deal-optimization/data/final_shortlist_uids.txt") if l.strip()]
old_in_comb = {u: COMB[u]["classification"] for u in cur_ids if u in COMB}
kw_good = [KW[u] for u in KW if u in newids and KW[u]["classification"] in ("GOOD DEAL", "TOP DEAL")]
vchk = rd(ROOT / "data/new_retailer_checks.csv")
tgt = json.load(open(ROOT / "data/verify_targets.json"))
metrics = {"A": A, "B": B, "B_sale": Bs, "B_category": Bc, "B_new_only": Bn,
  "combined_shortlist_size": len(comb_short), "combined_shortlist_by_source": dict(Counter("new (category page)" if r["uid"] in newids else "current" for r in comb_short)),
  "combined_shortlist_by_category": dict(Counter(r["category"] for r in comb_short)), "combined_shortlist_by_retailer": dict(Counter(r["retailer"] for r in comb_short)),
  "current_32_status_in_combined_run": dict(Counter(old_in_comb.values())), "current_32_dropped": [u for u, c in old_in_comb.items() if c not in ("GOOD DEAL", "TOP DEAL")],
  "new_good_keyword_category_run": len(kw_good), "new_good_retailer_category_run": len(new_good),
  "new_with_comparable": sum(1 for u in newids if u in COMB and COMB[u]["comparables"]),
  "current_deals_gaining_comparable_from_new": [u for u, r in COMB.items() if u not in newids and r["comparables"] and any(x["title"] in {n["title"] for n in NEW} for x in json.loads(r["comparables"]))],
  "verification_results": dict(Counter(r["result"] for r in vchk)),
  "verification_by_retailer": {ret: dict(Counter(r["result"] for r in vchk if r["retailer"] == ret)) for ret in sorted({r["retailer"] for r in vchk})},
  "verification_targets": {k: len(v) for k, v in tgt.items()},
  "category_basis_new": dict(Counter(r["category_basis"] for r in NEW)),
  "pages": pages}
json.dump(metrics, open(ROOT / "results/metrics.json", "w"), indent=1, ensure_ascii=False)
# deliverable CSVs
F = ["uid","retailer","page_type","page_label","title","brand","sku","current_price","previous_price_retailer_claimed","computed_discount_pct","saving_aed",
     "retailer_category","retailer_category_mapped","keyword_category","category","category_basis","availability_source_claim","product_url","image_url","collected_at","also_on_pages","notes"]
with open(ROOT / "CATEGORY_PAGE_PRODUCTS.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=F + ["classification","deal_score","confidence","verification_result","reject_reasons","flags"], extrasaction="ignore"); w.writeheader()
    for r in NEW:
        s = COMB.get(r["uid"], {}); o = dict(r); o.update({k: s.get(k, "") for k in ("classification","deal_score","confidence","verification_result","reject_reasons","flags")})
        if not s: o["classification"] = "NOT SCORED (no readable price on listing)"
        w.writerow(o)
G = ["shortlist_rank","classification","deal_score","confidence","category","title","brand","retailer","current_price","previous_price_retailer_claimed","computed_discount_pct","saving_aed",
     "identity_level","price_advantage_basis","verification_result","verification_at","product_url","image_url","flags","comparables"]
with open(ROOT / "CATEGORY_PAGE_GOOD_DEALS.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["uid"] + G + ["retailer_category","page_label"], extrasaction="ignore"); w.writeheader()
    for r in sorted(new_good, key=lambda r: -float(r["deal_score"])):
        o = dict(r); o["retailer_category"] = nn[r["uid"]]["retailer_category"]; o["page_label"] = nn[r["uid"]]["page_label"]; w.writerow(o)
with open(ROOT / "COMBINED_SHORTLIST.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["uid","origin"] + G, extrasaction="ignore"); w.writeheader()
    for r in comb_short: o = dict(r); o["origin"] = "new (category page)" if r["uid"] in newids else "current discovery"; w.writerow(o)
with open(ROOT / "VERIFICATION_NEW.csv", "w", newline="") as fh:
    keys = list(vchk[0].keys()) + ["why_checked"]
    w = csv.DictWriter(fh, fieldnames=keys); w.writeheader()
    for r in vchk: r["why_checked"] = "pre-screen candidate" if r["uid"] in tgt["candidates"] else "reliability sample"; w.writerow(r)
print(json.dumps({k: v for k, v in metrics.items() if k != "pages"}, indent=1, ensure_ascii=False)[:6000])
