"""Evaluate pipeline runs against (a) the retailer re-check outcomes and (b) the analyst review labels in data/analyst_labels.csv.
Labels (one per deal record, written before comparing configurations; see FILTER_OPTIMIZATION_RESULTS.md):
  G = genuinely worth Dubai Online's attention (recognisable product, meaningful AED saving, practical to source/promote)
  M = weak / misleading (big claimed % on an obscure or impractical item, tiny AED saving, niche luxury, bulky, consumable)
  I = insufficient information to judge
Usage: evaluate.py RUN_DIR [RUN_DIR ...]  -> prints JSON per run and appends nothing (run_rounds.py collects it)"""
import csv, json, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
L = {r["uid"]: r["label"] for r in csv.DictReader(open(ROOT / "data/analyst_labels.csv"))} if (ROOT / "data/analyst_labels.csv").exists() else {}
PROBLEM = ("price_changed_or_mismatch", "page_gone", "out_of_stock", "redirected_away_from_product")
def ev(run):
    rows = list(csv.DictReader(open(pathlib.Path(run) / "scored.csv")))
    deals = [r for r in rows if not r["reject_reasons"].startswith("not a deal") and r["title"]]
    passed = [r for r in deals if all(x.strip().startswith("deal score") for x in r["reject_reasons"].split(";") if x.strip())]
    ranked = sorted(passed, key=lambda r: (-float(r["deal_score"]), -float(r["confidence"])))
    allG = [r for r in deals if L.get(r["uid"]) == "G"]
    def lab(rs): return {k: sum(1 for r in rs if L.get(r["uid"]) == k) for k in ("G", "M", "I")} | {"unlabelled": sum(1 for r in rs if r["uid"] not in L)}
    short = sorted([r for r in rows if r["shortlist_rank"]], key=lambda r: int(r["shortlist_rank"]))
    tg = [r for r in deals if r["classification"] in ("TOP DEAL", "GOOD DEAL")]
    def prec(rs): 
        n = len(rs); return round(sum(1 for r in rs if L.get(r["uid"]) == "G") / n * 100, 1) if n else None
    def fp(rs):
        n = len(rs); return round(sum(1 for r in rs if L.get(r["uid"]) == "M" or r["verification_result"].startswith(PROBLEM)) / n * 100, 1) if n else None
    out = {"run": pathlib.Path(run).name, "deal_records": len(deals), "stageA_passed": len(passed), "stageA_passed_labels": lab(passed),
           "G_recall_stageA_pct": round(sum(1 for r in passed if L.get(r["uid"]) == "G") / max(1, len(allG)) * 100, 1),
           "precision_at_10": prec(ranked[:10]), "precision_at_20": prec(ranked[:20]),
           "top10_misleading": sum(1 for r in ranked[:10] if L.get(r["uid"]) == "M"),
           "top10_price_verified": sum(1 for r in ranked[:10] if float(r["c_price_verified"]) >= 85),
           "top10_unverifiable_domain": sum(1 for r in ranked[:10] if "retailer blocks" in r["flags"]),
           "top_good_count": len(tg), "top_good_labels": lab(tg), "top_good_precision": prec(tg), "top_good_false_positive_pct": fp(tg),
           "shortlist_size": len(short), "shortlist_precision": prec(short), "shortlist_false_positive_pct": fp(short),
           "shortlist_verified_price": sum(1 for r in short if float(r["c_price_verified"]) >= 85),
           "shortlist_exact_identity": sum(1 for r in short if r["identity_level"].startswith("exact")),
           "G_recall_shortlist_pct": round(sum(1 for r in short if L.get(r["uid"]) == "G") / max(1, len(allG)) * 100, 1),
           "top10_uids": [r["uid"] for r in ranked[:10]]}
    return out
if __name__ == "__main__":
    for run in sys.argv[1:]: print(json.dumps(ev(run), ensure_ascii=False))
