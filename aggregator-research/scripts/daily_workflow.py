"""Phase E daily workflow test. Steps 2-6 run on today's DealOasis collection (step 1 = collect_dealoasis.py, timed from its log).
2 dedupe (retailer URL, then retailer+title) -> 3 drop non-priority categories and implausible prices -> 4 rank -> 5 live re-check
of the top candidates on the retailer page (one GET each, 5 s apart; blocked pages recorded, never bypassed) -> 6 shortlist.
Usage: daily_workflow.py ENRICHED_CSV DAY TOP_N SHORTLIST_N"""
import sys, csv, time, json, re
from collections import Counter
from common import ROOT, get, now, prices_from, BLOCK

IN, DAY, TOP, SHORT = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
T0 = time.time(); log = {"started": now()}
rows = list(csv.DictReader(open(IN))); log["step1_collected"] = len(rows)

# 2 dedupe
seen_u, seen_t, ded = set(), set(), []
for r in rows:
    k1 = r["retailer_product_url"].split("?")[0]; k2 = (r["retailer"].lower(), re.sub(r"\W+", " ", r["title"].lower()).strip())
    if k1 in seen_u or k2 in seen_t: continue
    seen_u.add(k1); seen_t.add(k2); ded.append(r)
log["step2_after_dedupe"] = len(ded)

# 3 filter
WEIGHT = {"Perfumes": 15, "Beauty & skincare": 15, "Cosmetics & personal care": 15, "Electronics & smartphones": 10,
          "Laptops & accessories": 10, "Home appliances": 5, "Home & living": 0, "Fashion": 0, "Sports & lifestyle": 0}
filt, drop = [], Counter()
for r in ded:
    if r["priority_category"] not in WEIGHT: drop["not a priority category"] += 1; continue
    cp = float(r["current_price"] or 0); dp = float(r["discount_pct_computed"] or 0)
    if not r["previous_price"]: drop["no previous price shown"] += 1; continue
    if cp < 30 or cp > 5000: drop["price outside AED 30-5000"] += 1; continue
    if dp < 30: drop["discount below 30%"] += 1; continue
    filt.append(r)
log["step3_after_filter"] = len(filt); log["step3_dropped"] = dict(drop)

# 4 rank: displayed discount + category weight; at most 3 per retailer
for r in filt: r["score"] = round(float(r["discount_pct_computed"]) + WEIGHT[r["priority_category"]], 1)
filt.sort(key=lambda r: -r["score"])
cands, per = [], Counter()
for r in filt:
    if per[r["retailer"]] >= 3: continue
    per[r["retailer"]] += 1; cands.append(r)
    if len(cands) >= TOP: break
log["step4_candidates"] = len(cands)

# 5 live re-check at the retailer. Domains that already returned a block today are not requested again (no retrying blocks).
import glob, os
from urllib.parse import urlparse
blocked_today = set()
for vf in glob.glob(str(ROOT / "REAL_AGGREGATOR_DATA" / f"*verification_sample_{DAY}.csv")) + glob.glob(str(ROOT / "REAL_AGGREGATOR_DATA" / f"daily_candidates_recheck_{DAY}.csv")):
    for v in csv.DictReader(open(vf)):
        if v.get("result") == "blocked" or v.get("recheck_result", "").startswith("blocked"):
            blocked_today.add(urlparse(v["retailer_product_url"]).netloc)
for r in cands:
    if urlparse(r["retailer_product_url"]).netloc in blocked_today:
        r["recheck_at"] = now(); r["recheck_http"] = ""; r["recheck_price"] = ""; r["recheck_result"] = "blocked (domain blocked earlier today; not requested again)"; continue
    st, b, final = get(r["retailer_product_url"], "retailer_verify", "workflow_recheck", timeout=25)
    r["recheck_at"] = now(); r["recheck_http"] = st; r["recheck_price"] = ""; r["recheck_result"] = ""
    agg = float(r["current_price"])
    if st is None: r["recheck_result"] = "no_response"
    elif st in (401, 403, 429, 503): r["recheck_result"] = "blocked"
    elif st != 200: r["recheck_result"] = f"http_{st}"
    else:
        vals = [float(p) for _, p, _ in prices_from(b) if re.fullmatch(r"[\d.]+", p) and float(p) > 0]
        if any(abs(v - agg) <= max(0.5, agg * 0.005) for v in vals): r["recheck_result"] = "price_confirmed"; r["recheck_price"] = agg
        elif BLOCK.search(b[:20000]) and not vals: r["recheck_result"] = "blocked"
        elif re.search(r'content="' + re.escape(r["current_price"]) + r'(?:\.0+)?"', b):
            r["recheck_result"] = "price_confirmed_in_page_meta (structured data differs)"; r["recheck_price"] = agg
        elif vals: r["recheck_result"] = "price_changed_or_mismatch"; r["recheck_price"] = vals[0]
        else: r["recheck_result"] = "no_machine_readable_price"
log["step5_recheck"] = dict(Counter(r["recheck_result"] for r in cands))

# 6 shortlist: confirmed first, then unverifiable (flagged for a manual check), never mismatches
ok = [r for r in cands if r["recheck_result"].startswith("price_confirmed")]
manual = [r for r in cands if r["recheck_result"].startswith(("blocked", "no_response", "no_machine_readable_price"))]
short = (ok + manual)[:SHORT]
for r in short: r["shortlist_status"] = "verified at retailer" if r in ok else "NEEDS MANUAL CHECK (retailer page blocked/unreadable)"
F = ["shortlist_status","score","priority_category","title","retailer","current_price","previous_price","discount_pct_computed",
     "recheck_result","recheck_at","retailer_product_url","aggregator_url","image_url","collected_at"]
out = ROOT / "REAL_AGGREGATOR_DATA" / f"daily_shortlist_{DAY}.csv"
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=F, extrasaction="ignore"); w.writeheader(); w.writerows(short)
with open(ROOT / "REAL_AGGREGATOR_DATA" / f"daily_candidates_recheck_{DAY}.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=F, extrasaction="ignore"); w.writeheader(); w.writerows(cands)
log["step6_shortlist"] = len(short); log["shortlist_verified"] = len([r for r in short if r in ok])
log["finished"] = now(); log["steps2to6_seconds"] = round(time.time() - T0, 1)
json.dump(log, open(ROOT / "evidence" / f"daily_workflow_log_{DAY}.json", "w"), indent=1)
print(json.dumps(log, indent=1))
for r in short: print(r["shortlist_status"][:22], "|", r["priority_category"], "|", r["retailer"], "|", r["title"][:60], "| AED", r["current_price"], "was", r["previous_price"], "|", r["recheck_result"])
