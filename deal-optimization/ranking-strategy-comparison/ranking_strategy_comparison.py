#!/usr/bin/env python3
"""Ranking-strategy comparison on the SAME 32 qualified deals. Post-processing only: reads existing files, writes only into this folder.
It does NOT import category_priority.py (that script rewrites its own outputs when run); the tier rules are re-implemented here and
validated against the already published REVISED_DAILY_SHORTLIST.csv.

Strategies (sort key = Deal Score + bonus, ties by Data Confidence, then original rank; the bonus is never shown as a score):
  S1 original      : bonus 0 for everything
  S2 current       : tier A +2, tier B +1, tier C 0  (published category-priority ranking)
  S3 accessories-B : same as S2, but ordinary watches, bags and sunglasses move from tier C to tier B (+1)
"""
import csv, re, json, os, collections, math, itertools

HERE = os.path.dirname(os.path.abspath(__file__)); DO = os.path.dirname(HERE)
def load(p):
    with open(os.path.join(DO, p), newline="", encoding="utf-8") as fh: return list(csv.DictReader(fh))
def fl(x):
    try: return float(x)
    except: return None

# ------------------------------------------------------------ tier rules (same rules as category_priority.py)
SMARTWATCH = re.compile(r"smart\s?watch|apple watch|galaxy watch|fitbit|garmin|amazfit|huawei watch|redmi watch|mi band|smart band", re.I)
EARBUDS = re.compile(r"earbud|earphone|headphone|headset|airpods|buds\b", re.I)
POWERBANK = re.compile(r"power ?bank|portable charger", re.I)
WATCH = re.compile(r"\bwatch\b|chronograph", re.I)
BAG = re.compile(r"\bbag\b|handbag|backpack|duffel|tote|clutch|hobo|crossbody|cross body|wallet", re.I)
SUNGL = re.compile(r"sunglass|eyewear|glasses", re.I)
SHOES = re.compile(r"shoe|sneaker|trainer|boot|loafer|sandal|slide|mule|runner|running", re.I)
EQUIP = re.compile(r"football|basketball|\bball\b|racket|dumbbell|yoga mat", re.I)
APPAREL = re.compile(r"jacket|coat|jeans|hoodie|t-?shirt|top\b|shorts|jogger|legging|dress|skirt|cardigan|sweater|jersey|trench|swimsuit", re.I)
def classify(category, title):
    t = title or ""
    if SMARTWATCH.search(t): return "Smartwatch (electronics)", "A"
    if category == "Beauty & skincare": return "Beauty & personal care", "A"
    if category == "Perfume & fragrances": return "Perfume", "A"
    if category == "Smartphones & accessories":
        if POWERBANK.search(t): return "Power bank", "A"
        if EARBUDS.search(t): return "Earbuds / headphones", "A"
        return "Phone accessory", "A"
    if category == "Electronics":
        if EARBUDS.search(t): return "Earbuds / headphones", "A"
        return "Consumer electronics", "A"
    if category == "Laptops": return "Laptops & accessories", "A"
    if category == "Home appliances": return "Home appliance", "B"
    if category == "Home & living": return "Home & living", "B"
    if category == "Other useful consumer products": return "Useful consumer product", "B"
    if category in ("Fashion", "Sportswear & lifestyle"):
        if SUNGL.search(t): return "Fashion accessory: sunglasses", "C"
        if WATCH.search(t) and not BAG.search(t): return "Fashion accessory: watch (non-smart)", "C"
        if BAG.search(t): return "Fashion accessory: bag", "C"
        if EQUIP.search(t): return "Sports equipment", "C"
        if SHOES.search(t): return "Footwear", "C"
        if APPAREL.search(t): return "Clothing", "C"
        return "Other fashion / sportswear", "C"
    return "Other", "C"

BONUS = {"A": 2.0, "B": 1.0, "C": 0.0}
def tier_of(strategy, x):
    if strategy == "S1": return None
    if strategy == "S3" and x["sub"].startswith("Fashion accessory"): return "B"
    return x["tier"]
def bonus(strategy, x):
    t = tier_of(strategy, x); return 0.0 if t is None else BONUS[t]
NAMES = {"S1": "S1 Original (no bonus)", "S2": "S2 Current (+2 / +1)", "S3": "S3 Accessories as medium (+2 / +1; watches, bags, sunglasses +1)"}

# ------------------------------------------------------------ data (read-only)
old = load("FINAL_DEAL_SHORTLIST.csv")
scored = {r["title"]: r for r in load("results/FINAL/scored.csv")}
pub = {r["product_name"]: r for r in load("category-priority/REVISED_DAILY_SHORTLIST.csv")}
for r in old:
    r["rank0"] = int(r["rank"]); r["deal"] = fl(r["deal_score"]); r["conf"] = fl(r["data_confidence"])
    r["sub"], r["tier"] = classify(r["category"], r["product_name"])
    s = scored.get(r["product_name"]); r["uid"] = s["uid"] if s else ""
    r["flags"] = s["flags"] if s else ""
    r["claimed"] = fl(r["claimed_discount_pct"])
ITEMS = old

def order(strategy):
    return sorted(ITEMS, key=lambda x: (-(x["deal"] + bonus(strategy, x)), -x["conf"], x["rank0"]))
ORD = {s: order(s) for s in ("S1", "S2", "S3")}
RANK = {s: {x["product_name"]: i + 1 for i, x in enumerate(ORD[s])} for s in ORD}

# ------------------------------------------------------------ independent validation
checks = []
def chk(name, ok, detail=""):
    checks.append({"check": name, "result": "PASS" if ok else "FAIL", "detail": detail})
chk("same 32 deals in all three strategies", {x["product_name"] for x in ORD["S1"]} == {x["product_name"] for x in ORD["S2"]} == {x["product_name"] for x in ORD["S3"]} and len(ITEMS) == 32, "32 titles")
chk("Deal Score and Data Confidence are read once from FINAL_DEAL_SHORTLIST.csv and are identical in every strategy (the bonus is only in the sort key)", all(x["deal"] == fl(x["deal_score"]) and x["conf"] == fl(x["data_confidence"]) for x in ITEMS))
chk("S1 order equals the published original rank 1..32", [x["rank0"] for x in ORD["S1"]] == list(range(1, 33)))
chk("S2 order equals the published REVISED_DAILY_SHORTLIST.csv order", all(int(pub[x["product_name"]]["revised_rank"]) == RANK["S2"][x["product_name"]] for x in ITEMS), "32/32 ranks identical")
chk("S2 tiers equal the published priority_tier column", all(pub[x["product_name"]]["priority_tier"] == x["tier"] for x in ITEMS))
chk("S2 Deal Score and confidence equal the published revised file", all(pub[x["product_name"]]["deal_score"] == x["deal_score"] and pub[x["product_name"]]["data_confidence"] == x["data_confidence"] for x in ITEMS))
def beats(strategy, a, b):
    return (-(a["deal"] + bonus(strategy, a)), -a["conf"], a["rank0"]) < (-(b["deal"] + bonus(strategy, b)), -b["conf"], b["rank0"])
ok = all(1 + sum(1 for y in ITEMS if y is not x and beats(s, y, x)) == RANK[s][x["product_name"]] for s in ORD for x in ITEMS)
chk("pairwise recomputation of every rank (different algorithm from sorting) is identical for all 3 strategies", ok)
chk("every strategy gives 32 distinct ranks", all(len(set(RANK[s].values())) == 32 for s in RANK))
chk("S3 differs from S2 only for watches, bags and sunglasses", {x["product_name"] for x in ITEMS if tier_of("S3", x) != tier_of("S2", x)} == {x["product_name"] for x in ITEMS if x["sub"].startswith("Fashion accessory")})

# ------------------------------------------------------------ metrics
def mean(v): v = list(v); return round(sum(v) / len(v), 2)
def stats(s, n):
    L = ORD[s][:n]
    cnt = collections.Counter(x["retailer"] for x in L)
    shares = {k: v / n for k, v in cnt.items()}
    big = cnt.most_common(1)[0]
    return {"n": n, "avg_deal": mean(x["deal"] for x in L), "avg_conf": mean(x["conf"] for x in L),
            "min_deal": min(x["deal"] for x in L), "min_conf": min(x["conf"] for x in L),
            "category": dict(collections.Counter(x["category"] for x in L)),
            "tier_this": dict(collections.Counter((tier_of(s, x) or "-") for x in L)),
            "sub": dict(collections.Counter(x["sub"] for x in L)),
            "retailers": {k: [v, round(100 * v / n, 1)] for k, v in cnt.most_common()},
            "largest": [big[0], big[1], round(100 * big[1] / n, 1)], "n_retailers": len(cnt), "hhi": round(sum(v * v for v in shares.values()), 3),
            "identity_exact": sum(1 for x in L if x["identity_level"] == "exact"), "analyst_G": sum(1 for x in L if x["analyst_label_judgement"] == "G"),
            "perfume": sum(1 for x in L if x["category"] == "Perfume & fragrances")}
STATS = {s: {n: stats(s, n) for n in (10, 20, 32)} for s in ORD}

# strong (evidence): original top-20 (stayed on the list in all 15 scoring variations tested earlier), price re-verified at the retailer,
#   confidence >= 83, analyst label G (judgement).   weak (evidence): analyst label M, or Deal Score < 73, or pipeline flag "unreliable", or identity only probable
def strong(x): return x["rank0"] <= 20 and x["final_recheck_result"] == "price_match" and x["conf"] >= 83 and x["analyst_label_judgement"] == "G"
def weak_reasons(x):
    r = []
    if x["analyst_label_judgement"] != "G": r.append("analyst label " + x["analyst_label_judgement"] + " (judgement)")
    if x["deal"] < 73: r.append("Deal Score %.1f < 73" % x["deal"])
    if "unreliable" in x["flags"]: r.append("pipeline flag: " + x["flags"])
    if x["identity_level"] == "probable": r.append("identity only probable")
    return r
def overtakes(s):
    out = []
    for a in ORD[s]:
        for b in ORD[s]:
            if RANK[s][a["product_name"]] < RANK[s][b["product_name"]] and b["deal"] > a["deal"]:
                out.append((a, b, round(b["deal"] - a["deal"], 1)))
    return out
OVT = {s: overtakes(s) for s in ("S2", "S3")}
def short(n, k=44): return (n if len(n) <= k else n[:k - 1] + "…").replace("|", "/")

# ------------------------------------------------------------ CSV per product
with open(os.path.join(HERE, "RANKING_STRATEGY_COMPARISON.csv"), "w", newline="", encoding="utf-8") as fh:
    cols = ["product_name", "category", "subcategory", "retailer", "current_price_aed", "deal_score", "data_confidence", "identity_level", "analyst_label_judgement",
            "tier_S2", "tier_S3", "bonus_S2", "bonus_S3", "rank_S1_original", "rank_S2_current", "rank_S3_accessories_medium",
            "change_S2_vs_S1", "change_S3_vs_S1", "change_S3_vs_S2", "top10_S1", "top10_S2", "top10_S3", "top20_S1", "top20_S2", "top20_S3",
            "strong_deal_judged", "strong_pushed_down_S2", "strong_pushed_down_S3", "weak_or_marginal_reasons", "final_recheck_result", "pipeline_flags", "retailer_product_url"]
    w = csv.writer(fh); w.writerow(cols)
    yn = lambda c: "yes" if c else "no"
    for x in ORD["S1"]:
        n = x["product_name"]; r1, r2, r3 = RANK["S1"][n], RANK["S2"][n], RANK["S3"][n]
        w.writerow([n, x["category"], x["sub"], x["retailer"], x["current_price_aed"], x["deal_score"], x["data_confidence"], x["identity_level"], x["analyst_label_judgement"],
                    tier_of("S2", x), tier_of("S3", x), bonus("S2", x), bonus("S3", x), r1, r2, r3, r1 - r2, r1 - r3, r2 - r3,
                    yn(r1 <= 10), yn(r2 <= 10), yn(r3 <= 10), yn(r1 <= 20), yn(r2 <= 20), yn(r3 <= 20),
                    yn(strong(x)), yn(strong(x) and r2 > r1), yn(strong(x) and r3 > r1), "; ".join(weak_reasons(x)), x["final_recheck_result"], x["flags"], x["retailer_product_url"]])



# ============================================================ part 2: sensitivity, funnel, perfume investigation, live re-check, report
def sweep_key(a, b, bag_b):
    def k(x):
        t = x["tier"]
        if bag_b and x["sub"].startswith("Fashion accessory"): t = "B"
        bn = {"A": a, "B": b, "C": 0.0}[t]
        return (-(x["deal"] + bn), -x["conf"], x["rank0"])
    return k
def sweep_row(label, a, b, bag_b):
    L = sorted(ITEMS, key=sweep_key(a, b, bag_b)); pos = {x["product_name"]: i + 1 for i, x in enumerate(L)}
    t10 = L[:10]; t20 = L[:20]
    gap = max([y["deal"] - x["deal"] for i, x in enumerate(L) for y in L[i + 1:] if y["deal"] > x["deal"]] + [0])
    cp10 = sum(1 for x in t10 if x["retailer"] == "Centrepoint")
    s1_top20 = {x["product_name"] for x in ORD["S1"][:20]}
    return [label, mean(x["deal"] for x in t10), sum(1 for x in t10 if x["tier"] == "A"), sum(1 for x in t10 if x["tier"] == "C" and not x["sub"].startswith("Fashion accessory")), cp10 * 10,
            round(gap, 1), len({x["product_name"] for x in t20} - s1_top20), sum(1 for x in ITEMS if strong(x) and pos[x["product_name"]] > 20)]
SWEEP = [sweep_row("S1 +0/+0", 0, 0, False), sweep_row("+1 / +0.5", 1, .5, False), sweep_row("S2 +2 / +1", 2, 1, False), sweep_row("S3 +2 / +1, accessories B", 2, 1, True),
         sweep_row("+3 / +1.5", 3, 1.5, False), sweep_row("+3 / +1.5, accessories B", 3, 1.5, True), sweep_row("+4 / +2", 4, 2, False)]

# funnel per retailer / source ---------------------------------------------------------------------------
allrec = load("results/FINAL/scored.csv")
FUN = collections.OrderedDict()
for r in allrec:
    k = (r["source_set"], r["retailer"])
    f_ = FUN.setdefault(k, collections.Counter()); f_["records"] += 1; f_[r["classification"]] += 1
    if r["category"] == "Perfume & fragrances": f_["perfume_records"] += 1
    if r["category"] == "Beauty & skincare": f_["beauty_records"] += 1

# perfume universe ----------------------------------------------------------------------------------------
PERF = re.compile(r"\b(edp|edt|eau de|parfum|parfume|perfume|perfumes|cologne|fragrance|body mist|attar|oud|extrait)\b", re.I)
perf_rows = [r for r in allrec if r["category"] == "Perfume & fragrances" or PERF.search(r["title"] or "")]
reef = [r for r in allrec if "reef perfumes" in (r["retailer"] or "").lower() or "reef perfumes" in (r["title"] or "").lower()]
for r in reef:
    if r not in perf_rows: perf_rows.append(r)
def perf_reason(r):
    if r["classification"] == "GOOD DEAL": return "qualified (price verified at retailer, score >= 72, confidence >= 75)"
    bits = []
    if r["reject_reasons"]: bits.append(r["reject_reasons"])
    if r["flags"]: bits.append(r["flags"])
    if r["verification_result"] and r["verification_result"] not in ("price_match", "not checked"): bits.append("verification: " + r["verification_result"])
    if r["classification"] == "REVIEW" and not bits: bits.append("score %s / confidence %s below the GOOD DEAL thresholds" % (r["deal_score"], r["confidence"]))
    return "; ".join(bits)
perf_summary = collections.OrderedDict()
for r in perf_rows:
    k = (r["retailer"], r["source_set"], r["classification"], perf_reason(r) if r["classification"] != "GOOD DEAL" else "qualified")
    perf_summary[k] = perf_summary.get(k, 0) + 1

# Centrepoint perfume sample ------------------------------------------------------------------------------
cp_perf = [r for r in allrec if r["source_set"] == "centrepoint_listing_pm" and r["category"] == "Perfume & fragrances"]
cp_perf_deal = [r for r in cp_perf if r["classification"] != "REJECT" or "not a deal" not in r["reject_reasons"]]
cp_listing = [r for r in allrec if r["source_set"] == "centrepoint_listing_pm"]
cp_reduced = [r for r in cp_listing if "not a deal" not in r["reject_reasons"]]

# DealOasis extra scan ------------------------------------------------------------------------------------
scan_path = os.path.join(HERE, "data", "dealoasis_extra_scan.csv")
scan = list(csv.DictReader(open(scan_path, encoding="utf-8"))) if os.path.exists(scan_path) else []
BEAUTY = re.compile(r"makeup|mascara|lipstick|foundation|serum|moistur|skincare|skin care|shampoo|conditioner|hair dryer|straightener|hair straight|curler|trimmer|shaver|toothbrush|lotion|cream\b|sunscreen|palette|concealer|eyeliner", re.I)
scan_ok = [s_ for s_ in scan if s_["http_status"] == "200"]
scan_perf = [s_ for s_ in scan_ok if PERF.search(s_["title"] or "") or "perfum" in (s_["retailer"] or "").lower() or "perfum" in (s_["brand"] or "").lower()]
scan_beauty = [s_ for s_ in scan_ok if BEAUTY.search(s_["title"] or "")]
cf_path = os.path.join(HERE, "counterfactual", "perfume_counterfactual_scored.csv")
cf = list(csv.DictReader(open(cf_path, encoding="utf-8"))) if os.path.exists(cf_path) else []
used_urls = {r["aggregator_url"] for r in load("data/universe.csv") if r.get("aggregator_url")}

# live re-check ------------------------------------------------------------------------------------------
live_path = os.path.join(HERE, "data", "live_recheck_2026-12-10.csv")
live = list(csv.DictReader(open(live_path, encoding="utf-8"))) if os.path.exists(live_path) else []

# ============================================================ part 3: derived findings used in the report
def passed_by(s, x):
    r = RANK[s][x["product_name"]]
    ys = [y for y in ITEMS if RANK[s][y["product_name"]] < r and y["deal"] < x["deal"]]
    return len(ys), (round(max(x["deal"] - y["deal"] for y in ys), 1) if ys else 0.0), ys
PUSHED = {}; PROMO = {}
for s in ("S2", "S3"):
    PUSHED[s] = []
    for x in ITEMS:
        a, b = RANK["S1"][x["product_name"]], RANK[s][x["product_name"]]
        if strong(x) and b > a:
            n_, gap_, ys = passed_by(s, x)
            PUSHED[s].append({"x": x, "from": a, "to": b, "out10": a <= 10 < b, "out20": a <= 20 < b, "passed_by": n_, "max_gap": gap_, "by": [y["product_name"] for y in ys]})
    PROMO[s] = []
    for x in ITEMS:
        a, b = RANK["S1"][x["product_name"]], RANK[s][x["product_name"]]
        wr = weak_reasons(x)
        if b < a: PROMO[s].append({"x": x, "from": a, "to": b, "reasons": wr, "into10": b <= 10 < a, "into20": b <= 20 < a, "weak": bool(wr)})
OVT_BIG = {s: [o for o in OVT[s] if o[2] >= 1.0] for s in OVT}
CD = collections.defaultdict(list)
for r in cp_listing:
    if "not a deal" in r["reject_reasons"]: continue
    c = fl(r["computed_discount_pct"]) if r.get("computed_discount_pct") not in (None, "") else None
    if c is not None: CD[r["category"]].append(c)


# ============================================================ part 3b: write the reports
import datetime
NOW = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=4))).strftime("%A, %b %d, %Y, %I:%M %p Dubai time (UTC+4)").replace(" 0", " ")
def table(head, body):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"] + ["| " + " | ".join(str(c) for c in r) + " |" for r in body])
def toplist(s, n):
    return table(["Rank", "Product", "Category / tier", "Retailer", "AED", "Deal Score", "Confidence", "Old rank"],
                 [[i, short(x["product_name"]), "%s / %s" % (x["sub"], tier_of(s, x) or "-"), x["retailer"], x["current_price_aed"], x["deal_score"], x["data_confidence"], x["rank0"]] for i, x in enumerate(ORD[s][:n], 1)])
def dist(d, order=None):
    return "; ".join("%s %d" % (k, v) for k, v in sorted(d.items(), key=lambda kv: -kv[1]))
def retdist(st): return "; ".join("%s %d (%s%%)" % (k, v[0], v[1]) for k, v in st["retailers"].items())
S = STATS
sets = {s: {n: {x["product_name"] for x in ORD[s][:n]} for n in (10, 20)} for s in ORD}
same20_s1_s2 = len(sets["S1"][20] & sets["S2"][20]); same20_s1_s3 = len(sets["S1"][20] & sets["S3"][20]); same10_s1_s2 = len(sets["S1"][10] & sets["S2"][10]); same10_s1_s3 = len(sets["S1"][10] & sets["S3"][10])
cp_n = sum(1 for r in allrec if r["retailer"] == "Centrepoint"); cp_good = sum(1 for r in allrec if r["retailer"] == "Centrepoint" and r["classification"] == "GOOD DEAL")
oth_n = len(allrec) - cp_n; oth_good = sum(1 for r in allrec if r["retailer"] != "Centrepoint" and r["classification"] == "GOOD DEAL")
good_not_on_list = [r for r in allrec if r["classification"] == "GOOD DEAL" and r["title"] not in {x["product_name"] for x in ITEMS}]
dop_cp = [r for r in allrec if r["retailer"] == "Centrepoint" and r["source_set"] != "centrepoint_listing_pm"]
dop_cp_perf = [r for r in dop_cp if r["category"] == "Perfume & fragrances"]
def row_summary(label, f_):
    return [label] + [f_(s) for s in ("S1", "S2", "S3")]
summary = table(["Measure", "S1 Original", "S2 Current +2/+1", "S3 Accessories medium"],
    [row_summary("Top 10: average Deal Score", lambda s: S[s][10]["avg_deal"]),
     row_summary("Top 10: average Data Confidence", lambda s: S[s][10]["avg_conf"]),
     row_summary("Top 10: lowest Deal Score / lowest confidence", lambda s: "%s / %s" % (S[s][10]["min_deal"], S[s][10]["min_conf"])),
     row_summary("Top 20: average Deal Score", lambda s: S[s][20]["avg_deal"]),
     row_summary("Top 20: average Data Confidence", lambda s: S[s][20]["avg_conf"]),
     row_summary("Top 20: lowest Deal Score / lowest confidence", lambda s: "%s / %s" % (S[s][20]["min_deal"], S[s][20]["min_conf"])),
     row_summary("All 32: average Deal Score / confidence", lambda s: "%s / %s" % (S[s][32]["avg_deal"], S[s][32]["avg_conf"])),
     row_summary("Top 10: perfume / electronics+phone accessories", lambda s: "%d / %d" % (S[s][10]["perfume"], S[s][10]["category"].get("Electronics", 0) + S[s][10]["category"].get("Smartphones & accessories", 0))),
     row_summary("Top 10: fashion+sportswear (source categories)", lambda s: S[s][10]["category"].get("Fashion", 0) + S[s][10]["category"].get("Sportswear & lifestyle", 0)),
     row_summary("Top 10: footwear", lambda s: S[s][10]["sub"].get("Footwear", 0)),
     row_summary("Top 20: fashion+sportswear / footwear", lambda s: "%d / %d" % (S[s][20]["category"].get("Fashion", 0) + S[s][20]["category"].get("Sportswear & lifestyle", 0), S[s][20]["sub"].get("Footwear", 0))),
     row_summary("Top 10: largest retailer (share)", lambda s: "%s %d%%" % (S[s][10]["largest"][0], S[s][10]["largest"][2])),
     row_summary("Top 20: largest retailer (share)", lambda s: "%s %d%%" % (S[s][20]["largest"][0], S[s][20]["largest"][2])),
     row_summary("All 32: largest retailer (share)", lambda s: "%s %.1f%%" % (S[s][32]["largest"][0], S[s][32]["largest"][2])),
     row_summary("HHI top 10 / top 20 / all 32 (1.0 = one retailer)", lambda s: " / ".join(str(S[s][n]["hhi"]) for n in (10, 20, 32))),
     row_summary("Distinct retailers top 10 / top 20 / all 32", lambda s: " / ".join(str(S[s][n]["n_retailers"]) for n in (10, 20, 32))),
     row_summary("Same retailer holds a majority (more than 50 %)", lambda s: ", ".join("top %d: %s" % (n, "YES" if S[s][n]["largest"][2] > 50 else "no") for n in (10, 20, 32))),
     row_summary("Top 10 members shared with S1 / top 20 shared with S1", lambda s: "%d / %d" % (len(sets[s][10] & sets["S1"][10]), len(sets[s][20] & sets["S1"][20]))),
     row_summary("Strong deals pushed down (any place)", lambda s: "0" if s == "S1" else len(PUSHED[s])),
     row_summary("Strong deals pushed out of top 10 / out of top 20", lambda s: "-" if s == "S1" else "%d / %d" % (sum(p["out10"] for p in PUSHED[s]), sum(p["out20"] for p in PUSHED[s]))),
     row_summary("Total places lost by strong deals (sum of rank drops)", lambda s: "-" if s == "S1" else sum(p["to"] - p["from"] for p in PUSHED[s])),
     row_summary("Weaker / marginal deals promoted (any place) / into top 20", lambda s: "-" if s == "S1" else "%d / %d" % (sum(1 for p in PROMO[s] if p["weak"]), sum(1 for p in PROMO[s] if p["weak"] and p["into20"]))),
     row_summary("Lower-Deal-Score items placed above higher ones: pairs / pairs with gap >= 1.0 / largest gap", lambda s: "0 / 0 / 0" if s == "S1" else "%d / %d / %.1f" % (len(OVT[s]), len(OVT_BIG[s]), max(o[2] for o in OVT[s])))])
def strat_section(s):
    st = S[s]
    t = "### %s\n\n**Top 10**\n\n%s\n\n**Top 20** (ranks 11-20 continue the table)\n\n%s\n\n" % (NAMES[s], toplist(s, 10), table(["Rank", "Product", "Category / tier", "Retailer", "AED", "Deal Score", "Confidence", "Old rank"],
        [[i, short(x["product_name"]), "%s / %s" % (x["sub"], tier_of(s, x) or "-"), x["retailer"], x["current_price_aed"], x["deal_score"], x["data_confidence"], x["rank0"]] for i, x in enumerate(ORD[s][10:20], 11)]))
    t += table(["", "Top 10", "Top 20", "All 32"], [
        ["Average Deal Score", st[10]["avg_deal"], st[20]["avg_deal"], st[32]["avg_deal"]],
        ["Average Data Confidence", st[10]["avg_conf"], st[20]["avg_conf"], st[32]["avg_conf"]],
        ["Source category", dist(st[10]["category"]), dist(st[20]["category"]), dist(st[32]["category"])],
        ["Sub-category", dist(st[10]["sub"]), dist(st[20]["sub"]), dist(st[32]["sub"])],
        ["Retailers (count, share)", retdist(st[10]), retdist(st[20]), retdist(st[32])],
        ["Largest retailer share / HHI", "%d%% / %s" % (st[10]["largest"][2], st[10]["hhi"]), "%d%% / %s" % (st[20]["largest"][2], st[20]["hhi"]), "%.1f%% / %s" % (st[32]["largest"][2], st[32]["hhi"])],
        ["Identity exact / analyst label G (judgement)", "%d / %d of 10" % (st[10]["identity_exact"], st[10]["analyst_G"]), "%d / %d of 20" % (st[20]["identity_exact"], st[20]["analyst_G"]), "%d / %d of 32" % (st[32]["identity_exact"], st[32]["analyst_G"])]])
    return t + "\n\n"
def pushed_section(s):
    if not PUSHED[s]: return "No strong deal is pushed down.\n"
    return table(["Strong deal", "Old rank", "New rank", "Left top 10", "Left top 20", "Lower-scored items placed above it", "Largest Deal Score gap passed (pts)"],
        [[short(p["x"]["product_name"]), p["from"], p["to"], "yes" if p["out10"] else "", "yes" if p["out20"] else "", p["passed_by"], p["max_gap"]] for p in PUSHED[s]]) + "\n"
def promo_section(s):
    rows = [p for p in PROMO[s] if p["weak"]]
    if not rows: return "None.\n"
    return table(["Promoted deal", "Old rank", "New rank", "Entered top 10", "Entered top 20", "Why it counts as weaker or marginal (evidence)"],
        [[short(p["x"]["product_name"]), p["from"], p["to"], "yes" if p["into10"] else "", "yes" if p["into20"] else "", "; ".join(p["reasons"])] for p in rows]) + "\n"
none_M = lambda s: not any(p["x"]["analyst_label_judgement"] != "G" for p in PROMO[s])
sweep_t = table(["Variant (tier A / tier B bonus)", "Top-10 avg Deal Score", "Tier-A items in top 10", "Footwear/clothing/sports items in top 10", "Centrepoint share of top 10 (%)", "Largest Deal Score gap overtaken (pts)", "Items in top 20 that were not in S1's top 20", "Strong deals pushed out of top 20"], SWEEP)
live_ok = sum(1 for r in live if r["result"] == "price_match")
live_same = sum(1 for r in live if r["result"] == "price_match" and fl(r["retailer_price"]) == fl(r["listed_price"]))
live_stock = collections.Counter(r["retailer_availability"] for r in live)
live_times = (min(r["checked_at"] for r in live), max(r["checked_at"] for r in live)) if live else ("", "")
cp_cd = {k: (len(v), sorted(v)[len(v) // 2]) for k, v in CD.items()}
n_scan = len(scan); n_scan_ok = len(scan_ok)
scan_ret = collections.Counter(x["retailer"] for x in scan_ok)
scan_cat = collections.Counter(x["do_category"] for x in scan_ok)
do_cp_titles = [r["title"][:50] for r in dop_cp]
perf_tab = table(["Retailer", "Source", "Pipeline result", "Why", "Records"], [[k[0], {"centrepoint_listing_pm": "Centrepoint public listing", "dealoasis_morning": "DealOasis (Dec 10)", "dealoasis_older": "DealOasis (Dec 8)"}[k[1]], k[2], k[3], v] for k, v in perf_summary.items()])
perf_total = len(perf_rows)

PERFUME_MD = """# Perfume source investigation: why all 8 qualified perfumes come from Centrepoint

Written %(now)s. Read-only analysis of existing data plus a small, polite scan of public DealOasis deal pages. Script: [ranking_strategy_comparison.py](ranking_strategy_comparison.py) and [dealoasis_perfume_scan.py](dealoasis_perfume_scan.py).

## Conclusion

**The result reflects our source coverage, not the UAE market.** We collected perfume data from exactly one retailer's own listing (Centrepoint). Every other retailer reached us only through DealOasis. DealOasis has no beauty or fragrance category, and the window we used (its newest 330 deals) happened to contain only 6 perfume-like deals. A test on 297 older DealOasis deals found %(cf_n)d more perfume-like deals from Faces, Carrefour, Reef Perfumes and Al Majed Oud, and **one of them (a Lancôme perfume at Faces) passes every existing quality gate**, so non-Centrepoint perfume deals exist and our collection window missed them. The market for perfume is clearly much larger than Centrepoint (see "Evidence about the market"). What the data does show is that Centrepoint genuinely had 8 verified perfume discounts today. Whether those are the *best* perfume deals in the UAE is **unknown**, because no other perfume retailer was collected and no independent price comparison exists.

## 1. Every perfume-like record in the 582-record universe (%(perf_total)d records)

%(perf_tab)s

Reading the table:
- Centrepoint has %(cp_like)d perfume-like records (%(cp_perf_n)d classified Perfume plus one body-mist item classified Other), all from its public listing. Of the %(cp_perf_n)d perfumes, 9 had a reduced price (%(cp_perf_red_pct)s%%); 8 qualified and 1 is REVIEW because its price rose during the day (AED 332 to AED 400). The other 18 perfumes (and the body mist) are full-price items and were rejected as "not a deal" (this is correct: they are not discounts).
- Outside Centrepoint there are only %(out_like)d perfume-like records, **none qualified**, for four different reasons: Sharaf DG blocks automated price checks (and the deal also scored 44.7); Carrefour's price is not machine-readable and its image link is broken; two Faces records (titled "Reef Perfumes Reef 41/42") score 71.1, which is 0.9 below the qualification threshold of 72, and the title has no size or concentration; two Reef Perfumes "bundle" records were labelled *Fashion* by the category rules, are verified at the retailer, but score only 62.1.
- So the qualification outcome is not a verdict on perfume at those retailers. It reflects how little we could collect and verify there.

## 2. How the Centrepoint perfumes were collected, and the sampling limit

- The Centrepoint listing used was exactly 3 public pages already permitted in the feasibility test: beauty and personal care pages 1 and 2 (84 items each) and men's shoes page 1. Centrepoint reports 6,543 items in beauty and personal care across 78 pages, so we looked at **168 of 6,543 (2.6%%)**, in the site's default order, not a random sample.
- Those 168 beauty items contained 27 perfumes. The perfume share of Centrepoint's *whole* catalogue is unknown.
- At Centrepoint, perfume discounts are unusually large: median claimed discount of reduced perfumes is **%(cp_perf_med)s%%** (9 items), against %(cp_fash_med)s%% for fashion, %(cp_sport_med)s%% for sportswear and %(cp_beauty_med)s%% for beauty. These are the retailer's own "was" prices and cannot be confirmed as real market prices. That is a reason for caution, not a reason to discard the deals.

## 3. Does DealOasis list perfume deals from other retailers?

- **DealOasis has no beauty or perfume category.** Its sitemap lists category pages for electronics, supermarkets, food, fashion, sports and home only, and its retailer landing pages cover Amazon, Noon, Namshi, Carrefour, Sharaf DG, Centrepoint, Brands For Less, Jashanmal, Farfetch, Adidas, Nike, Sun & Sand, ACE and similar. No perfume or beauty specialist has a landing page.
- In the 330 DealOasis deals already analysed, perfume-like deals were: Faces 2, Reef Perfumes 2 (bundles that the category rules labelled Fashion), Carrefour 1, Sharaf DG 1. None was from Centrepoint (DealOasis's 15 Centrepoint deals today are %(do_cp_what)s).
- **New scan today:** I read %(n_scan_ok)d further DealOasis deal pages (sitemap positions 331 to %(scan_max)d, newest first after the 330 already used; robots.txt allows /deal/; one request every 5 seconds, no retries, no blocks, no raw HTML kept). Retailers seen: %(scan_ret)s. Categories: %(scan_cat)s. Perfume-like deals found: **%(scan_perf_n)d**%(scan_perf_list)s. Beauty or personal-care deals found by keyword: **%(scan_beauty_n)d**.
- Total DealOasis pages checked for perfume: %(total_pages)d. Perfume-like deals among them: %(total_perf)d (%(total_perf_pct).1f%%).
- Conclusion: **DealOasis does list perfume deals from other retailers** (Faces, Carrefour, Reef Perfumes, Al Majed Oud, Sharaf DG), including major brands (Lancôme, Gucci, Montblanc). They are rare (about %(total_perf_pct).1f%% of pages checked, keyword match, including some non-perfume items such as diffusers and gift boxes) and mostly sit in the older part of its feed (posted Dec 3 to 6), outside the newest 330 deals we had used. Section 4 tests whether they would have qualified.

%(cf_section)s## 5. Evidence about the market (saved evidence only; nothing collected from Greedy, Pricena, Sasta or Fynds)

- Greedy.ae states in its own /llms.txt that it lists **17,519 fragrances** and 14,136 makeup and 11,903 skincare products across 39 UAE retailers. Its deals page on Dec 10 showed price drops at Gold Apple, Armani Beauty, Samawa, Sharaf DG, Amazon and others, none of which we collect. (Source: aggregator-research/AGGREGATOR_RESEARCH.md, read once this morning. Greedy's terms forbid scraping, so none of its data is used.)
- Faces UAE (a large beauty and perfume retailer) answers plain requests with HTTP 200 and has product price data in page JSON-LD (tested in Phase 1), but it was **not part of today's collection**. Its terms have not been read yet. Sephora UAE returned HTTP 403 in Phase 1 and was not bypassed. Other perfume sellers (Paris Gallery, Gold Apple, Ounass, Namshi, Amazon, Noon) were not collected as retailers' own listings.
- Taken together: perfume and beauty clearly exist at many UAE retailers with deep catalogues; our pipeline saw one.

## 6. What remains uncertain

- Whether Centrepoint's 8 perfumes are good against the wider market. No comparable price at any other retailer was found for any of them, and the "was" prices are retailer claims with unusually high discounts.
- Whether the 50%% "was" prices on 14 of the 18 other-retailer candidates are real. Exactly half price on that many items looks like a store-wide mark rather than independent history, so the one qualifying Lancôme deal is also unproven against the market.
- How many more perfume deals sit in the 486 DealOasis deals we have not read (older than Dec 2) or at retailers we do not collect.
- How representative the first 2 Centrepoint beauty pages are of its full perfume range.
- Everything here is one day of data.

## 7. What would resolve it (suggestions only; nothing was started)

0. Widen the DealOasis window (the pipeline used the newest 330 of 1,113 deals) so perfume deals posted a few days earlier are not missed; the check in section 4 shows this alone recovers one qualifying deal.
1. Read Faces UAE's terms and robots.txt; if permitted, collect its perfume listing pages the same way as Centrepoint.
2. Confirm whether more Centrepoint listing pages (beyond the 3 already used) may be collected, to measure the whole perfume range rather than 2.6%% of the beauty category.
3. Ask Greedy for written permission to use its price history (free to ask); this is the only identified source of independent perfume price comparisons.
4. A separate category-page discovery test was run today in parallel by another task (README, commit cacdedc). Its summary reports 16 perfume GOOD deals from retailer category pages, with Centrepoint supplying 62%% of that test's deals. That is consistent with section 2: reading a retailer's own listing yields many Centrepoint perfumes, and it does not by itself widen the retailer mix. I did not review its data.
5. Re-run the same funnel after each addition and compare the retailer mix. Do not judge perfume coverage again from a single retailer.
"""
cp_perf_n = len(cp_perf); cp_perf_red = sum(1 for r in cp_perf if "not a deal" not in r["reject_reasons"])
total_pages = len(load("data/dealoasis_morning_ids.csv")) if False else 330 + n_scan_ok
other_perf_in_330 = [r for r in allrec if r["source_set"] != "centrepoint_listing_pm" and (r["category"] == "Perfume & fragrances" or "reef perfumes" in (r["retailer"] or "").lower())]
total_perf = len(other_perf_in_330) + len(scan_perf)
sp = sorted([int(x["sitemap_pos"]) for x in scan_ok]) if scan_ok else [0]
cp_like = sum(1 for r in perf_rows if r["retailer"] == "Centrepoint"); out_like = perf_total - cp_like
cf_rows = [[r["title"][:42].replace("|", "/"), r["retailer"], r["posted_date"].replace(" 2026", ""), "%s / %s (%s%%)" % (r["current_price"], r["previous_price_retailer_claimed"], r["computed_discount_pct"]), r["deal_score"], r["confidence"], r["classification"],
            (r["reject_reasons"] or r["flags"] or ("price rose at retailer" if "mismatch" in r["verification_result"] else "")).replace("|", "/")[:95]] for r in cf]
def hyp_rank(strategy, deal, conf, tier):
    bn = {"A": 2.0, "B": 1.0, "C": 0.0}[tier] if strategy != "S1" else 0.0
    key = (-(deal + bn), -conf, 0)
    return 1 + sum(1 for x in ITEMS if (-(x["deal"] + bonus(strategy, x)), -x["conf"], x["rank0"]) < key)
cf_good = [r for r in cf if r["classification"] == "GOOD DEAL"]
cf_half = sum(1 for r in cf if abs(fl(r["computed_discount_pct"]) - 50) < 0.6)
cf_class = collections.Counter(r["classification"] for r in cf)
if cf_good:
    g_ = cf_good[0]; hr = {s_: hyp_rank(s_, fl(g_["deal_score"]), fl(g_["confidence"]), "A") for s_ in ("S1", "S2", "S3")}
    cf_hyp = "If it were added to the 32, its Deal Score %s / confidence %s would rank it **#%d under S1 and #%d under S2 and S3** (it would not change the three strategies' relative merits). Nothing was added: source data and the published shortlist are unchanged." % (g_["deal_score"], g_["confidence"], hr["S1"], hr["S2"])
else: cf_hyp = ""
cf_section = """## 4. Counterfactual: would the other-retailer perfume deals have qualified?

I tested the perfume-like deals from the 297 extra DealOasis pages with the **same pipeline and the same FINAL configuration**, in an isolated copy of the deal-optimization folder (the originals were not touched; copy steps in [counterfactual/](counterfactual/)). Steps: re-read the %(cf_n)d DealOasis pages, check each price on the retailer's own product page (one GET each, 5 s apart; Carrefour returned no machine-readable price), check images, then score. **Reproducibility check: the 582 existing records scored identically in the copy (0 changes in Deal Score, confidence or classification).**

%(cf_tab)s

Result: **%(cf_good_n)d GOOD DEAL, %(cf_review)d REVIEW, %(cf_reject)d REJECT.**
- The one qualifier is Lancome Tresor Midnight Rose EDP at Faces (price re-verified at faces.ae at 6:03 PM, still AED 227.5). %(cf_hyp)s
- Near misses: Faces Reef 27, Reef 33 and Arab Obiah (66 to 71.1) lack a stated size; Al Majed Oud items (about 64 to 67) have unknown brand and confidence of 68 to 70; the Reef Eid bundle's claimed 77.6%% discount is flagged unreliable.
- Carrefour's Gucci Flora (70.5), Montblanc Explorer (69.8) and Rasasi Hawas Ice (62.4) were **rejected only because Carrefour's price cannot be read automatically and its image link is broken**, so their quality is unknown rather than poor.
- Caution: %(cf_half)d of the %(cf_n)d candidates show exactly 50%% off (the "was" price is exactly double). That pattern suggests a store-wide mark rather than independent price history. These deals are 4 to 7 days old (posted Dec 3 to 6), but their prices still matched at the retailers today.
- Meaning: **the market has other retailers' perfume deals, and a wider DealOasis window would have surfaced at least one.** The all-Centrepoint result is a coverage and window effect.

""" % dict(cf_n=len(cf), cf_tab=table(["Product", "Retailer", "Posted", "AED now / was (claimed off)", "Deal Score", "Confidence", "Result", "Why / flag"], cf_rows),
           cf_good_n=cf_class.get("GOOD DEAL", 0), cf_review=cf_class.get("REVIEW", 0), cf_reject=cf_class.get("REJECT", 0), cf_hyp=cf_hyp, cf_half=cf_half)
fmt = dict(cf_n=len(cf), cf_section=cf_section, cp_like=cp_like, out_like=out_like, now=NOW, perf_total=perf_total, perf_tab=perf_tab, cp_perf_n=cp_perf_n, cp_perf_red_pct=round(100 * cp_perf_red / max(1, cp_perf_n)),
           cp_perf_med=round(cp_cd["Perfume & fragrances"][1]), cp_fash_med=round(cp_cd["Fashion"][1]), cp_sport_med=round(cp_cd["Sportswear & lifestyle"][1]), cp_beauty_med=round(cp_cd["Beauty & skincare"][1]),
           do_cp_what="watches, bags, sunglasses and similar; 0 perfume" if not dop_cp_perf else "%d perfume" % len(dop_cp_perf),
           n_scan_ok=n_scan_ok, scan_max=max(sp), scan_ret=", ".join("%s %d" % kv for kv in scan_ret.most_common()), scan_cat=", ".join("%s %d" % kv for kv in scan_cat.most_common()),
           scan_perf_n=len(scan_perf), scan_perf_list=(" (" + "; ".join("%s: %s" % (x["retailer"], x["title"][:40]) for x in scan_perf) + ")") if scan_perf else "",
           scan_beauty_n=len(scan_beauty), total_pages=total_pages, total_perf=total_perf, total_perf_pct=100.0 * total_perf / max(1, total_pages))
with open(os.path.join(HERE, "PERFUME_SOURCE_INVESTIGATION.md"), "w", encoding="utf-8") as fh: fh.write(PERFUME_MD % fmt)


# ---------------------------------------------------------------- main report
best_top10_avg = {s: S[s][10]["avg_deal"] for s in S}
REPORT = """# Ranking strategy comparison: original vs category-priority vs accessories-as-medium

%(now)s. Same 32 qualified deals, same Deal Scores, same Data Confidence, same thresholds, same source data. **No ranking, score or threshold was changed**; the published category-priority files are untouched. Script: [ranking_strategy_comparison.py](ranking_strategy_comparison.py). Per-product CSV: [RANKING_STRATEGY_COMPARISON.csv](RANKING_STRATEGY_COMPARISON.csv). Perfume findings: [PERFUME_SOURCE_INVESTIGATION.md](PERFUME_SOURCE_INVESTIGATION.md).

## 1. Verdict

**Recommended strategy: S3 (+2 / +1, with ordinary watches, bags and sunglasses treated as medium priority).** It is supported by the data, but the margin is small, and the bigger problem is not the ranking rule but how little we collect (section 8).

Evidence, all computed from the 32 deals:
1. **S3 keeps every strong deal on the daily top-20 list.** Its top 20 contains exactly the same 20 products as the original (S1), only reordered (%(s3_same20)d of 20 shared). S2 replaces one of them (Ray-Ban Jack, Deal Score 74.2, confidence 88.5) with Guess 1981 Los Angeles EDT (72.3).
2. **S3 does not promote a marginal deal into the top 20.** Guess 1981 Los Angeles EDT has Deal Score 72.3, and the pipeline itself flags its claimed 78.1%% discount as unreliable. S2 puts it in the top 20 (27th to 20th); S3 leaves it at 21st.
3. **S3 costs less quality than S2.** Top-10 average Deal Score: S1 %(a1)s, S2 %(a2)s, S3 %(a3)s. Lower-scored items placed above higher-scored ones by 1.0 point or more: S2 %(o2)d pairs, S3 %(o3)d pairs; the largest such gap is %(g2)s points in S2 and %(g3)s in S3.
4. **S3 still gives priority categories visibility.** Priority-tier items in the top 10: S1 %(t1)d, S2 %(t2)d, S3 %(t3)d of 10. Footwear in the top 10: S1 %(f1)d, S2 %(f2)d, S3 %(f3)d.
5. **Data Confidence does not suffer.** Top-10 average confidence: S1 %(c1)s, S2 %(c2)s, S3 %(c3)s.

Where S3 is weaker: Lacoste 2011218 watch (identity only "probable", confidence 82.5, the lowest in the list) stays near the top (S3 rank 2, S2 rank 5), and the choice to treat watches, bags and sunglasses as "lifestyle" rather than "fashion" is a judgement about Ahmad's priorities. Nothing in this data shows that these accessories sell better or worse than perfume or electronics (demand, popularity and profit are not in the data and were not invented). If Ahmad wants all fashion accessories low, S2 is an acceptable alternative: the measured cost is small (see section 5).

What none of the three strategies fixes: **Centrepoint holds %(cp10_s1)d%% / %(cp10_s2)d%% / %(cp10_s3)d%% of the top 10** in S1 / S2 / S3, and all 8 perfumes come from it. Section 7 and the perfume file explain why this is a coverage effect.

## 2. How the test was run and validated

- Sort key for every strategy: Deal Score + bonus, ties broken by Data Confidence and then the original rank. The bonus is used only for sorting; it never appears in a score. S1 bonus 0; S2 tier A +2, B +1, C 0; S3 same as S2 except watches, bags and sunglasses move from C to B (%(n_acc)d deals: %(acc_list)s).
- Tier rules are the same as the published category-priority work (re-implemented in this script, because running the original script would overwrite its files).
%(checks)s
- Independent recomputation: each rank was recomputed by counting how many deals beat it (a different algorithm from sorting) and matched in all three strategies.
- Strong deal (evidence): in the original top 20 (these stayed in the list under all 15 scoring variations tested earlier), price re-verified at the retailer, confidence of at least 83 (the Lacoste watch, at 82.5, therefore does not count as strong), and analyst label G. The analyst label is a **same-day judgement by the pipeline's analyst, not measured data**. %(n_strong)d of 32 deals meet it.
- Weaker or marginal deal (evidence): analyst label M or W (judgement), or Deal Score below 73, or the pipeline flag "claimed discount above 75%%, treat as unreliable", or identity only "probable". Four deals carry label M: Michael Kors jacket (24th), Nike football (28th), Levi's 555 (29th), Michael Kors trench coat (32nd).

## 3. Side-by-side summary

%(summary)s

## 4. Each strategy in detail

%(sec_s1)s%(sec_s2)s%(sec_s3)s
## 5. Which strong deals are pushed down, and which weaker deals are promoted

**S2 (current)**: %(n_p2)d strong deals pushed down.

%(push2)s
Weaker or marginal deals promoted by S2:

%(promo2)s
**S3**: %(n_p3)d strong deals pushed down.

%(push3)s
Weaker or marginal deals promoted by S3:

%(promo3)s
Reading this:
- In **both** S2 and S3 the footwear deals ranked 7th to 12th are pushed down: Nike Shox TL (7th to 14th), Nike Zoom Vomero 5 (8th to 15th) and ASICS Versablast 4 (12th to 16th in S2, 17th in S3). They fall because of the bonus given to priority items, and they stay inside the top 20. This is the category preference working as intended, at a cost of at most 1.6 Deal Score points per pass.
- S3 pushes down one more strong deal than S2 (%(n_p3)d against %(n_p2)d), but each by much less: the strong deals lose %(lost3)d places in total in S3 against %(lost2)d in S2, and only 2 of them leave the top 10 against 3.
- S2 additionally pushes three accessories down (Guess GW0422G2 watch from 5th to 13th, out of the top 10; Guess GW0558L2 and the Guess LUA bag by 4 places) and pushes the Ray-Ban out of the top 20. S3 limits accessory moves to 1 to 3 places.
- No deal with analyst label M is promoted in either strategy. The only promoted deals that could be called marginal are three with Deal Score 72.1 to 72.6 (Guess 1981 EDT in S2 and S3; the Guess gold leather watch and the Under Armour duffel in S3 only), and only S2 lifts one of them into the top 20.

## 6. Sensitivity to the bonus size (supplementary test, nothing adopted)

%(sweep)s

Larger bonuses do not help: +3 / +1.5 or +4 / +2 cost about 0.9 points of top-10 average Deal Score against S1 (0.6 against S2) and add only 2 more tier-A items, while letting items overtake others that score up to 3.9 points higher. A bonus of +1 / +0.5 changes one top-10 slot and never changes the top-20 membership. The +2 / +1 size sits at the point where the top 10 changes meaningfully while the largest overtake stays at 2.0 points or less.

## 7. Store concentration and data-quality tests

- **Does the same retailer dominate?** Yes, in the top 10 of all three strategies: Centrepoint holds 6 of 10 in S1 and 7 of 10 in S2 and S3. In the top 20 it holds 11 of 20 (55%%) in all three strategies. Across all 32 it holds 14 (43.8%%) in all three. The next largest retailer is Nike (8 of 32), then Sun & Sand Sports (5). The ordering rule changes only the top-10 share, from 60%% to 70%%; it does not change the top-20 or all-32 mix.
- **Why Centrepoint dominates is mostly how we collected.** Centrepoint is %(cp_n)d of the 582 collected records (%(cp_rec_pct).1f%%), because we ingested its public listing (252 rows). It produced %(cp_good)d of the 32 qualified deals (%(cp_q_pct).1f%%), a qualification rate of %(cp_rate).1f%% per record against %(oth_rate).1f%% for all other retailers combined. In other words Centrepoint is **not** unusually good per record; it is over-represented because it is the only retailer whose own listing we read.
- **Live re-check today.** I re-read all 32 retailer product pages between %(tm0)s and %(tm1)s Dubai time (about 3.5 hours after the 1:55 PM check; one GET per page, 5 s apart, none blocked). **%(live_ok)d of 32 still match the shortlist price exactly** (%(live_same)d identical to the AED), and availability reads "%(live_stock)s". Data: [data/live_recheck_2026-12-10.csv](data/live_recheck_2026-12-10.csv).
- **Claimed discounts are the retailers' own "was" prices.** None of the 32 has an independent comparable price, so "price advantage versus market" remains unknown for every strategy. At Centrepoint the median claimed discount of reduced perfumes is %(cp_perf_med)s%%, about twice that of other categories there (fashion %(cp_fash_med)s%%, beauty %(cp_beauty_med)s%%). Treat the perfume discounts as unproven bargains until compared elsewhere.
- **Identity.** Exact identity in the top 10: S1 %(i1)d, S2 %(i2)d, S3 %(i3)d of 10. The only top-10 deal in S3 with identity "probable" is the Lacoste watch.
- **Duplicates.** %(n_good)d records are classified GOOD DEAL in scored.csv; the shortlist has 32. %(dup_note)s (a colour variant of a product already on the list; the pipeline keeps one variant per product).

## 8. Perfume investigation in short

All 8 qualified perfumes come from Centrepoint because Centrepoint is the only retailer whose perfume listing we collect (168 of its 6,543 beauty items, 2.6%%). Other retailers reach us only through DealOasis, which has no beauty or perfume category; the newest 330 DealOasis deals we used held only 6 perfume-like deals. I then read 297 older DealOasis deals: they hold 18 more perfume-like deals (Faces, Carrefour, Reef Perfumes, Al Majed Oud, including Lancome, Gucci and Montblanc). Scored with the unchanged pipeline in an isolated copy (existing 582 records re-scored identically), **1 qualifies** (Lancome Tresor Midnight Rose at Faces, 77.5 / 83.5, price still matching today), and the three Carrefour perfumes could not be verified because Carrefour's price is not machine-readable. Greedy's own saved catalogue lists 17,519 fragrances across 39 stores. **The all-Centrepoint result reflects our source coverage and DealOasis window, not the market.** Whether Centrepoint's discounts, or the Faces deal (exactly 50%% off, like 13 other candidates), are the best available is unknown. Full evidence: [PERFUME_SOURCE_INVESTIGATION.md](PERFUME_SOURCE_INVESTIGATION.md).

## 9. Recommendation

1. **Adopt S3 as the ranking rule** if Ahmad agrees that ordinary watches, bags and sunglasses count as lifestyle (medium) products. It is the only strategy of the three that (a) keeps the whole top-20 set of strong deals, (b) lifts priority products into the top 10, and (c) does not promote a deal flagged as unreliable. This is a recommendation only; no change has been made.
2. **Keep S2 if Ahmad prefers a strict reading of "fashion is lower priority".** The cost is a 0.17-point lower top-10 average Deal Score than S3 and one more marginal deal in the top 20.
3. **Do not use S1 if the aim is Dubai Online's priorities**, but note that it gives the highest top-10 Deal Score (%(a1)s), and the difference to S3 is only %(d13).2f points.
4. **Do not raise the bonus.** Larger bonuses lose quality for no measured gain.
5. **The most valuable next step is wider perfume and beauty collection, not another ranking tweak** (see the perfume file). With one retailer supplying all perfumes, any perfume priority mostly measures Centrepoint. The cheapest first step is to widen the DealOasis window beyond the newest 330 deals: that alone surfaced a qualifying Faces perfume in this test.

## 10. Limitations

- One day of data (Dec 10, 2026). Rank differences between strategies are small (the largest overtake is 2.0 Deal Score points) and could flip with different data.
- The 32 deals are all that qualified; beauty, skincare, smartwatch and home-appliance deals are absent, so those priority categories could not be tested.
- Analyst labels (G / M) are judgements made earlier the same day, not measured outcomes. They were used only to describe deals, never to rank them.
- No demand, popularity, sales or profit data exists; none was inferred.
- Claimed "was" prices and discounts are retailer claims. No independent price history or comparable price exists for any of the 32.
- Tiers come from keyword rules on titles and the pipeline's categories. DealOasis labels some perfume-brand products "Fashion"; two Reef Perfumes bundles were affected (they are not on the shortlist).
- The extra DealOasis scan covered %(n_scan_ok)d further pages out of 783 not yet used, so the perfume-share estimate is a sample. The counterfactual scoring of its 18 perfume-like deals ran in an isolated copy and is **not part of the 32 deals or of any published file**; it reuses the pipeline unchanged, so its scores are comparable, but the deals are 4 to 7 days old.
- The live re-check proves the prices still match today; it does not prove they are the best prices in the UAE.

## 11. Files

- [RANKING_STRATEGY_COMPARISON.csv](RANKING_STRATEGY_COMPARISON.csv): one row per product with the rank in each strategy, tiers, top-10 / top-20 flags, strong and weak markers.
- [PERFUME_SOURCE_INVESTIGATION.md](PERFUME_SOURCE_INVESTIGATION.md)
- [ranking_strategy_comparison.py](ranking_strategy_comparison.py) and [dealoasis_perfume_scan.py](dealoasis_perfume_scan.py)
- [counterfactual/](counterfactual/): scoring of 18 other-retailer perfume deals in an isolated copy (README, candidate URLs, scored CSV, access log).
- [data/](data/): extra DealOasis scan (extracted fields only), its access log and robots.txt copy, live re-check CSV and access log.
"""
chk_md = "\n".join("  - %s: %s" % (c["result"], c["check"]) for c in checks)
dup_note = ("Not on the shortlist: " + "; ".join("%s (%s, %s)" % (r["title"][:50], r["retailer"], r["deal_score"]) for r in good_not_on_list) + ".") if good_not_on_list else "All are on the shortlist."
mix = dict(now=NOW, s3_same20=len(sets["S1"][20] & sets["S3"][20]), a1=best_top10_avg["S1"], a2=best_top10_avg["S2"], a3=best_top10_avg["S3"],
           o2=len(OVT_BIG["S2"]), o3=len(OVT_BIG["S3"]), g2=max(o[2] for o in OVT["S2"]), g3=max(o[2] for o in OVT["S3"]),
           t1=sum(1 for x in ORD["S1"][:10] if x["tier"] == "A"), t2=sum(1 for x in ORD["S2"][:10] if x["tier"] == "A"), t3=sum(1 for x in ORD["S3"][:10] if x["tier"] == "A"),
           f1=S["S1"][10]["sub"].get("Footwear", 0), f2=S["S2"][10]["sub"].get("Footwear", 0), f3=S["S3"][10]["sub"].get("Footwear", 0),
           c1=S["S1"][10]["avg_conf"], c2=S["S2"][10]["avg_conf"], c3=S["S3"][10]["avg_conf"],
           cp10_s1=S["S1"][10]["largest"][2], cp10_s2=S["S2"][10]["largest"][2], cp10_s3=S["S3"][10]["largest"][2],
           n_acc=sum(1 for x in ITEMS if x["sub"].startswith("Fashion accessory")), acc_list="Lacoste watch, 3 Guess watches, Guess LUA bag, Under Armour duffel, Ray-Ban Jack sunglasses",
           checks=chk_md, n_strong=sum(1 for x in ITEMS if strong(x)), summary=summary,
           sec_s1=strat_section("S1"), sec_s2=strat_section("S2"), sec_s3=strat_section("S3"),
           n_p2=len(PUSHED["S2"]), n_p3=len(PUSHED["S3"]), lost2=sum(p["to"] - p["from"] for p in PUSHED["S2"]), lost3=sum(p["to"] - p["from"] for p in PUSHED["S3"]), push2=pushed_section("S2"), push3=pushed_section("S3"), promo2=promo_section("S2"), promo3=promo_section("S3"),
           sweep=sweep_t, cp_n=cp_n, cp_rec_pct=100.0 * cp_n / len(allrec), cp_good=14, cp_q_pct=100.0 * 14 / 32, cp_rate=100.0 * cp_good / cp_n, oth_rate=100.0 * oth_good / oth_n,
           tm0=live_times[0][11:16], tm1=live_times[1][11:16], live_ok=live_ok, live_same=live_same, live_stock=", ".join("%s x%d" % kv for kv in live_stock.items()),
           cp_perf_med=round(cp_cd["Perfume & fragrances"][1]), cp_fash_med=round(cp_cd["Fashion"][1]), cp_beauty_med=round(cp_cd["Beauty & skincare"][1]),
           i1=S["S1"][10]["identity_exact"], i2=S["S2"][10]["identity_exact"], i3=S["S3"][10]["identity_exact"], n_good=sum(1 for r in allrec if r["classification"] == "GOOD DEAL"), dup_note=dup_note,
           n_scan_ok=n_scan_ok, d13=best_top10_avg["S1"] - best_top10_avg["S3"])
with open(os.path.join(HERE, "RANKING_STRATEGY_COMPARISON.md"), "w", encoding="utf-8") as fh: fh.write(REPORT % mix)
with open(os.path.join(HERE, "results.json"), "w") as fh:
    json.dump({"generated": NOW, "checks": checks, "stats": STATS, "sweep": SWEEP,
               "pushed": {s: [{"product": p["x"]["product_name"], "from": p["from"], "to": p["to"], "out10": p["out10"], "out20": p["out20"], "passed_by": p["passed_by"], "max_gap": p["max_gap"]} for p in PUSHED[s]] for s in PUSHED},
               "promoted_weak": {s: [{"product": p["x"]["product_name"], "from": p["from"], "to": p["to"], "reasons": p["reasons"]} for p in PROMO[s] if p["weak"]] for s in PROMO},
               "overtake_pairs": {s: len(OVT[s]) for s in OVT}, "overtake_ge_1pt": {s: len(OVT_BIG[s]) for s in OVT_BIG}}, fh, indent=1, default=str)
print("written", NOW)
for c in checks: print(c["result"], c["check"])
