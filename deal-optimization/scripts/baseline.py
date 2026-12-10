"""Round 1 - baseline: the CURRENT system (aggregator-research/scripts/daily_workflow.py steps 2-4 + its shortlist rule) re-run offline on
(a) the morning 130 DealOasis deals exactly as this morning, and (b) today's full deal set (morning + older DealOasis + Centrepoint listing deals).
Category mapping and weights are the original ones. Verification status per record: this morning's retailer checks, plus
Round-4 re-checks (data/retailer_checks.csv) when they exist. Writes results/R1_baseline/*.
Usage: baseline.py"""
import csv, json, re, sys, pathlib
from collections import Counter
sys.path.insert(0, "/workspace/aggregator-research/scripts")
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "results/R1_baseline"; OUT.mkdir(parents=True, exist_ok=True)
_src = open("/workspace/aggregator-research/scripts/analyze.py").read(); exec(_src[_src.index("PRI = ["):_src.index("def norm(s):")])  # original PRI + pri_cat, unchanged
pri_cat_fn = pri_cat
WEIGHT = {"Perfumes": 15, "Beauty & skincare": 15, "Cosmetics & personal care": 15, "Electronics & smartphones": 10,
          "Laptops & accessories": 10, "Home appliances": 5, "Home & living": 0, "Fashion": 0, "Sports & lifestyle": 0}
U = list(csv.DictReader(open(ROOT / "data/universe.csv")))
RC = {r["uid"]: r for r in csv.DictReader(open(ROOT / "data/retailer_checks.csv"))} if (ROOT / "data/retailer_checks.csv").exists() else {}
morning_recheck = {r["aggregator_url"]: r for r in csv.DictReader(open("/workspace/aggregator-research/REAL_AGGREGATOR_DATA/daily_candidates_recheck_2026-12-10.csv"))}
def run(rows, label):
    m = {"label": label, "collected": len(rows)}
    seen_u, seen_t, ded = set(), set(), []
    for r in rows:
        k1 = r["product_url"].split("?")[0]; k2 = (r["retailer"].lower(), re.sub(r"\W+", " ", r["title"].lower()).strip())
        if k1 in seen_u or k2 in seen_t: continue
        seen_u.add(k1); seen_t.add(k2); ded.append(r)
    m["unique_after_dedupe"] = len(ded); m["duplicate_rate_pct"] = round((len(rows) - len(ded)) / max(1, len(rows)) * 100, 1)
    filt, drop = [], Counter()
    for r in ded:
        r["_pc"] = pri_cat_fn({"title": r["title"], "category": r["source_category"] if r["source"] == "dealoasis" else ""})
        if r["_pc"] not in WEIGHT: drop["not a priority category"] += 1; continue
        cp = float(r["current_price"] or 0); pp = float(r["previous_price_retailer_claimed"] or 0)
        dp = (pp - cp) / pp * 100 if pp else 0
        if not pp: drop["no previous price shown"] += 1; continue
        if cp < 30 or cp > 5000: drop["price outside AED 30-5000"] += 1; continue
        if dp < 30: drop["discount below 30%"] += 1; continue
        r["_score"] = round(dp + WEIGHT[r["_pc"]], 1); filt.append(r)
    m["passed_filter"] = len(filt); m["dropped"] = dict(drop)
    filt.sort(key=lambda r: -r["_score"])
    cands, per = [], Counter()
    for r in filt:
        if per[r["retailer"]] >= 3: continue
        per[r["retailer"]] += 1; cands.append(r)
        if len(cands) >= 15: break
    def vstat(r):
        if r["uid"] in RC: return RC[r["uid"]]["result"]
        mr = morning_recheck.get(r["aggregator_url"])
        if mr: return mr["recheck_result"]
        return ("morning: " + r["morning_verification"]) if r.get("morning_verification") else "not checked"
    for r in cands: r["_v"] = vstat(r)
    ok = [r for r in cands if r["_v"].startswith(("price_confirmed", "price_match", "morning: price_match"))]
    manual = [r for r in cands if r not in ok and not r["_v"].startswith(("price_changed", "price_mismatch", "page_gone", "out_of_stock", "redirected"))]
    short = (ok + manual)[:10]
    m["candidates"] = len(cands); m["shortlist"] = len(short); m["shortlist_verified"] = len([r for r in short if r in ok])
    m["candidate_verification"] = dict(Counter(r["_v"] for r in cands))
    m["verification_failure_rate_pct"] = round(sum(1 for r in cands if r["_v"].startswith(("blocked", "no_response", "not_requested", "no_machine"))) / max(1, len(cands)) * 100, 1)
    m["category_distribution_all"] = dict(Counter(r["_pc"] if "_pc" in r else "-" for r in ded))
    m["shortlist_categories"] = dict(Counter(r["_pc"] for r in short))
    with open(OUT / f"baseline_shortlist_{label}.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["rank","uid","baseline_score","baseline_category","title","retailer","current_price","previous_price_retailer_claimed","verification","product_url"])
        for i, r in enumerate(short, 1): w.writerow([i, r["uid"], r["_score"], r["_pc"], r["title"], r["retailer"], r["current_price"], r["previous_price_retailer_claimed"], r["_v"], r["product_url"]])
    return m, short
res = {}
morning = [r for r in U if r["source_set"] == "dealoasis_morning"]
alld = [r for r in U if r.get("title") and (r["source"] == "dealoasis" or r["previous_price_retailer_claimed"])]
for rows, lab in ((morning, "morning130"), (alld, "full_deal_set")):
    m, short = run([dict(r) for r in rows], lab); res[lab] = m
    m["shortlist_uids"] = [r["uid"] for r in short]
json.dump(res, open(OUT / "metrics.json", "w"), indent=1)
print(json.dumps(res, indent=1))
