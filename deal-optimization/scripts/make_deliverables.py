"""Build the CSV deliverables from the final configuration's run (no network, no new data).
Usage: make_deliverables.py FINAL_RUN_DIR
Writes FINAL_DEAL_SHORTLIST.csv, FINAL_CATEGORY_SHORTLISTS.csv, REJECTED_DEALS_ANALYSIS.csv, VERIFICATION_RESULTS.csv in deal-optimization/."""
import csv, json, sys, pathlib
from collections import defaultdict, Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
RUN = pathlib.Path(sys.argv[1])
rows = list(csv.DictReader(open(RUN / "scored.csv")))
U = {r["uid"]: r for r in csv.DictReader(open(ROOT / "data/universe.csv"))}
IMG = {r["uid"]: r for r in csv.DictReader(open(ROOT / "data/image_checks.csv"))}
RC = {r["uid"]: r for r in csv.DictReader(open(ROOT / "data/retailer_checks.csv"))}
FR = {r["uid"]: r for r in csv.DictReader(open(ROOT / "data/final_recheck.csv"))} if (ROOT / "data/final_recheck.csv").exists() else {}
L = {r["uid"]: r for r in csv.DictReader(open(ROOT / "data/analyst_labels.csv"))}
TIER = {"1": "widely recognised brand", "2": "known mid-market/specialist brand", "3": "little-known/private-label brand"}
def f(x):
    try: return float(x)
    except: return None
def why(r):
    u = U[r["uid"]]; parts = []
    if r["brand"]: parts.append(f"{r['brand'].title()} ({TIER.get(r['brand_tier'], 'brand tier not rated')})")
    if r["saving_aed"]: parts.append(f"AED {float(r['saving_aed']):g} below the retailer-claimed previous price ({r['computed_discount_pct']}%)")
    if r["c_price_verified"] and float(r["c_price_verified"]) >= 85: parts.append("current price confirmed on the retailer's own product page")
    if r["community_votes"]: parts.append(f"{r['community_votes']} DealOasis community 'Deal' votes")
    if r["price_advantage_pct"] not in ("", "unknown"): parts.append(f"price vs comparable: {r['price_advantage_pct']}% ({r['price_advantage_basis']})")
    return "; ".join(parts)
def risks(r):
    out = []
    if r["price_advantage_pct"] in ("", "unknown"): out.append("price advantage UNKNOWN - no comparable price at another retailer found")
    out.append("previous price is retailer-claimed, not independent price history")
    if not r["identity_level"].startswith("exact"): out.append(f"product identity {r['identity_level']}")
    if "size not specified" in r["identity_level"]: out.append("sizes in stock not checked")
    if r["flags"]: out.append(r["flags"])
    fr = FR.get(r["uid"])
    if fr and fr["result"] != "price_match": out.append(f"final re-check: {fr['result']}")
    return "; ".join(out)
def availability(r):
    rc = RC.get(r["uid"], {}); fr = FR.get(r["uid"], {})
    src = fr or rc
    if src.get("result") == "price_match":
        return (src.get("retailer_availability") or "listed (no stock field)") + " at retailer", src.get("checked_at", "")
    if r["source"] == "centrepoint": return U[r["uid"]]["availability_source_claim"] + " (retailer listing)", U[r["uid"]]["collected_at"]
    return "unknown (" + (src.get("result") or "not checked") + ")", src.get("checked_at", "")
FIELDS = ["rank","classification","deal_score","data_confidence","product_name","brand","model","model_code_or_sku","category","variant","identity_level",
          "retailer","current_price_aed","previous_price_aed_retailer_claimed","claimed_discount_pct","claimed_saving_aed","comparable_prices",
          "price_advantage_vs_comparables_pct","competitiveness","availability_status","verification_timestamp","verification_result","final_recheck_result",
          "final_recheck_at","image_url","image_check","retailer_product_url","source_url","why_worth_considering","missing_information_and_risks",
          "resale_profit_potential","analyst_label_judgement","analyst_reason_judgement"]
def out_row(r, rank=""):
    av, ts = availability(r); fr = FR.get(r["uid"], {})
    comps = json.loads(r["comparables"]) if r["comparables"] else []
    return {"rank": rank, "classification": r["classification"], "deal_score": r["deal_score"], "data_confidence": r["confidence"], "product_name": r["title"],
            "brand": r["brand"] or "unknown", "model": r["model"] or "unknown", "model_code_or_sku": r["model_code"] or U[r["uid"]]["sku"] or "unknown",
            "category": r["category"], "variant": r["variant"] or "unknown", "identity_level": r["identity_level"], "retailer": r["retailer"],
            "current_price_aed": r["current_price"], "previous_price_aed_retailer_claimed": r["previous_price_retailer_claimed"] or "none shown",
            "claimed_discount_pct": r["computed_discount_pct"], "claimed_saving_aed": r["saving_aed"],
            "comparable_prices": "; ".join(f"{c['source']}: AED {c['price']:g} ({c['match']})" for c in comps) or "none found",
            "price_advantage_vs_comparables_pct": r["price_advantage_pct"], "competitiveness": r["competitive"], "availability_status": av,
            "verification_timestamp": fr.get("checked_at") or ts, "verification_result": r["verification_result"], "final_recheck_result": fr.get("result", "not re-checked"),
            "final_recheck_at": fr.get("checked_at", ""), "image_url": r["image_url"], "image_check": IMG.get(r["uid"], {}).get("image_ok", "not checked"),
            "retailer_product_url": r["product_url"], "source_url": r["aggregator_url"] or U[r["uid"]].get("product_url"),
            "why_worth_considering": why(r), "missing_information_and_risks": risks(r),
            "resale_profit_potential": "UNVERIFIED - no acquisition, delivery, fee or selling-price data; profit not calculated",
            "analyst_label_judgement": L.get(r["uid"], {}).get("label", ""), "analyst_reason_judgement": L.get(r["uid"], {}).get("reason", "")}
short = sorted([r for r in rows if r["shortlist_rank"]], key=lambda r: int(r["shortlist_rank"]))
# a final re-check failure removes the item from the published shortlist
pub = [r for r in short if FR.get(r["uid"], {}).get("result", "price_match") in ("price_match", "not_requested_domain_blocked_today")]
dropped = [r for r in short if r not in pub]
with open(ROOT / "FINAL_DEAL_SHORTLIST.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader()
    for i, r in enumerate(pub, 1): w.writerow(out_row(r, i))
CATS = ["Beauty & skincare","Perfume & fragrances","Electronics","Smartphones & accessories","Laptops","Home appliances","Home & living","Fashion","Sportswear & lifestyle","Other useful consumer products"]
deals = [r for r in rows if r["title"] and not r["reject_reasons"].startswith("not a deal")]
with open(ROOT / "FINAL_CATEGORY_SHORTLISTS.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["category_list","category_status","deal_records_in_category"] + FIELDS); w.writeheader()
    for c in CATS:
        inc = [r for r in deals if r["category"] == c]
        good = [r for r in pub if r["category"] == c]
        rev = sorted([r for r in inc if r["classification"] == "REVIEW"], key=lambda r: -float(r["deal_score"]))[:3]
        status = f"{len(good)} genuine opportunities (TOP/GOOD)" if good else ("no TOP/GOOD deal today" + (" - insufficient source coverage" if len(inc) < 10 else ""))
        if not good and not rev:
            w.writerow({"category_list": c, "category_status": status, "deal_records_in_category": len(inc)})
        for i, r in enumerate(good, 1): w.writerow({"category_list": c, "category_status": status, "deal_records_in_category": len(inc)} | out_row(r, i))
        for r in rev: w.writerow({"category_list": c + " (REVIEW - not recommended yet)", "category_status": status, "deal_records_in_category": len(inc)} | out_row(r, ""))
with open(ROOT / "REJECTED_DEALS_ANALYSIS.csv", "w", newline="") as fh:
    F = ["uid","title","retailer","category","current_price","previous_price_retailer_claimed","claimed_discount_pct","deal_score","data_confidence",
         "reject_reasons","flags","verification_result","analyst_label_judgement","analyst_reason_judgement","error_analysis"]
    w = csv.DictWriter(fh, fieldnames=F); w.writeheader()
    for r in deals:
        if r["classification"] != "REJECT" and r not in dropped: continue
        lab = L.get(r["uid"], {}).get("label", "")
        ea = ""
        if lab == "G": ea = "possible false negative: analyst judged it worth attention - see reason"
        if r in dropped: ea = "dropped from shortlist by the final re-check"
        w.writerow({"uid": r["uid"], "title": r["title"], "retailer": r["retailer"], "category": r["category"], "current_price": r["current_price"],
                    "previous_price_retailer_claimed": r["previous_price_retailer_claimed"], "claimed_discount_pct": r["computed_discount_pct"],
                    "deal_score": r["deal_score"], "data_confidence": r["confidence"], "reject_reasons": r["reject_reasons"] or ("final re-check: " + FR.get(r["uid"], {}).get("result", "")),
                    "flags": r["flags"], "verification_result": r["verification_result"], "analyst_label_judgement": lab,
                    "analyst_reason_judgement": L.get(r["uid"], {}).get("reason", ""), "error_analysis": ea})
V = ["check_round","uid","title","retailer","product_url","listed_price","checked_at","http_status","result","result_class","retailer_price",
     "retailer_previous_price_shown","retailer_availability","title_token_overlap","page_brand","page_sku","image_consistent","notes"]
with open(ROOT / "VERIFICATION_RESULTS.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=V, extrasaction="ignore"); w.writeheader()
    for v in csv.DictReader(open(ROOT.parent / "aggregator-research/REAL_AGGREGATOR_DATA/dealoasis_verification_sample_2026-12-10.csv")):
        res = v.get("reviewed_result") or v["result"]
        w.writerow({"check_round": "morning sample (aggregator study)", "uid": "DO-" + v["record_id"][:8], "title": v["title"], "retailer": v["retailer"], "product_url": v["retailer_product_url"],
                    "listed_price": v["aggregator_current_price"], "checked_at": v["checked_at"], "http_status": v["retailer_http_status"], "result": res,
                    "result_class": "confirmed" if res == "price_match" else ("verification_failure" if res in ("blocked", "no_response") else "product_problem"),
                    "retailer_price": v["retailer_price_found"], "retailer_availability": v["retailer_availability"], "notes": v["notes"]})
    for r in csv.DictReader(open(ROOT / "data/retailer_checks.csv")): w.writerow({"check_round": "round 4 re-check"} | r)
    for r in FR.values(): w.writerow({"check_round": "final re-check of shortlist"} | r)
print("shortlist", len(pub), "dropped by final recheck", len(dropped))
print(Counter(r["category"] for r in pub))
