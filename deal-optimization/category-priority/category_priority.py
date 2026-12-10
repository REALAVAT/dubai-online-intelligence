#!/usr/bin/env python3
"""Category-priority re-ranking (post-processing only).

Reads the EXISTING outputs of the deal-optimization pipeline and re-orders the
already-qualified shortlist. It does not touch Deal Score, Data Confidence,
collection, verification, de-duplication or any existing file.

Inputs (read-only):
  ../FINAL_DEAL_SHORTLIST.csv      the 32 qualified deals (old rank)
  ../results/FINAL/scored.csv      all 582 scored records (used only for the near-miss list)
  ../data/analyst_labels.csv       analyst judgements (reported, never used in ranking)
Outputs (new files, this folder only):
  REVISED_DAILY_SHORTLIST.csv, CATEGORY_PRIORITY_COMPARISON.csv, CATEGORY_PRIORITY_TEST.md, results.json
"""
import csv, re, json, os, collections, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
DO = os.path.dirname(HERE)
TOPN = 20          # "daily list" cut used to measure who enters / leaves
TOP_SMALL = 10

# ---------------------------------------------------------------- tiers
# Tier A = highest priority, B = secondary, C = lower priority (spec section 2).
BONUS = {"A": 2.0, "B": 1.0, "C": 0.0}      # chosen variant (see test table)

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
    """Return (subcategory, tier, rule). Uses the pipeline's own category plus title keywords.
    Only subcategories the data can support are produced."""
    t = title or ""
    if SMARTWATCH.search(t):
        return "Smartwatch (electronics)", "A", "title matches smartwatch brand/keyword"
    if category == "Beauty & skincare":
        return "Beauty & personal care", "A", "category"
    if category == "Perfume & fragrances":
        return "Perfume", "A", "category"
    if category == "Smartphones & accessories":
        if POWERBANK.search(t): return "Power bank", "A", "category + title"
        if EARBUDS.search(t): return "Earbuds / headphones", "A", "category + title"
        return "Phone accessory", "A", "category"
    if category == "Electronics":
        if EARBUDS.search(t): return "Earbuds / headphones", "A", "category + title"
        return "Consumer electronics", "A", "category"
    if category == "Laptops":
        return "Laptops & accessories", "A", "category"
    if category in ("Home appliances",):
        return "Home appliance", "B", "category"
    if category in ("Home & living",):
        return "Home & living", "B", "category"
    if category == "Other useful consumer products":
        return "Useful consumer product", "B", "category"
    if category in ("Fashion", "Sportswear & lifestyle"):
        # lower priority; sub-label only for readability. Order matters (bags before shoes etc.)
        if SUNGL.search(t): sub = "Fashion accessory: sunglasses"
        elif WATCH.search(t) and not BAG.search(t): sub = "Fashion accessory: watch (non-smart)"
        elif BAG.search(t): sub = "Fashion accessory: bag"
        elif EQUIP.search(t): sub = "Sports equipment"
        elif SHOES.search(t): sub = "Footwear"
        elif APPAREL.search(t): sub = "Clothing"
        else: sub = "Other fashion / sportswear"
        return sub, "C", "DealOasis/pipeline category " + category
    return "Other", "C", "unmapped category (default lower)"

def f(x):
    try: return float(x)
    except: return None

def load(p):
    with open(os.path.join(DO, p), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))

old = load("FINAL_DEAL_SHORTLIST.csv")
scored = load("results/FINAL/scored.csv")
labels = {r["title"]: r for r in load("data/analyst_labels.csv")}
by_uid_title = {r["title"]: r for r in scored}

for r in old:
    r["_rank"] = int(r["rank"]); r["_deal"] = f(r["deal_score"]); r["_conf"] = f(r["data_confidence"])
    r["_sub"], r["_tier"], r["_rule"] = classify(r["category"], r["product_name"])

# ---------------------------------------------------------------- ranking variants
def rank_with(rows, key):
    s = sorted(rows, key=key)
    return {id(x): i + 1 for i, x in enumerate(s)}

variants = {
    "V0 current (Deal Score order)":            lambda x: (-x["_deal"], -x["_conf"], x["_rank"]),
    "V1 tie-break only (tier, then score)":      lambda x: (-round(x["_deal"], 0), "ABC".index(x["_tier"]), -x["_deal"], -x["_conf"], x["_rank"]),
    "V2 bonus A+1 / B+0.5":                      lambda x: (-(x["_deal"] + {"A":1,"B":.5,"C":0}[x["_tier"]]), -x["_conf"], x["_rank"]),
    "V3 bonus A+2 / B+1 (CHOSEN)":               lambda x: (-(x["_deal"] + BONUS[x["_tier"]]), -x["_conf"], x["_rank"]),
    "V4 bonus A+4 / B+2":                        lambda x: (-(x["_deal"] + {"A":4,"B":2,"C":0}[x["_tier"]]), -x["_conf"], x["_rank"]),
    "V5 strict tier first":                      lambda x: ("ABC".index(x["_tier"]), -x["_deal"], -x["_conf"], x["_rank"]),
}

def metrics(key):
    s = sorted(old, key=key)
    pos = {id(x): i + 1 for i, x in enumerate(s)}
    # worst quality inversion: a deal ranked above another deal that has a higher Deal Score
    worst = 0.0; pair = None; n_inv = 0
    for a in s:
        for b in s:
            if pos[id(a)] < pos[id(b)] and b["_deal"] > a["_deal"]:
                n_inv += 1
                if b["_deal"] - a["_deal"] > worst:
                    worst = b["_deal"] - a["_deal"]; pair = (a["product_name"], b["product_name"])
    def share(n, tier): return sum(1 for x in s[:n] if x["_tier"] == tier)
    return {
        "top10_A": share(10, "A"), "top10_C": share(10, "C"), "top20_A": share(20, "A"), "top20_C": share(20, "C"),
        "top10_mean_deal": round(sum(x["_deal"] for x in s[:10]) / 10, 2),
        "top20_mean_deal": round(sum(x["_deal"] for x in s[:20]) / 20, 2),
        "top10_min_deal": min(x["_deal"] for x in s[:10]), "top20_min_deal": min(x["_deal"] for x in s[:20]),
        "top20_min_conf": min(x["_conf"] for x in s[:20]),
        "top20_weak_labels": sum(1 for x in s[:20] if x["analyst_label_judgement"] in ("M", "W")),
        "inversion_pairs": n_inv, "worst_inversion_pts": round(worst, 1),
        "worst_inversion_pair": pair,
    }

vm = {name: metrics(k) for name, k in variants.items()}

# ---------------------------------------------------------------- chosen ranking
chosen = variants["V3 bonus A+2 / B+1 (CHOSEN)"]
new_sorted = sorted(old, key=chosen)
for i, x in enumerate(new_sorted):
    x["_new"] = i + 1
    x["_adj"] = round(x["_deal"] + BONUS[x["_tier"]], 1)
    x["_move"] = x["_rank"] - x["_new"]          # positive = moved up

def cut(n):
    o = {x["product_name"] for x in old if x["_rank"] <= n}
    nw = {x["product_name"] for x in new_sorted if x["_new"] <= n}
    return o, nw

# ---------------------------------------------------------------- write REVISED_DAILY_SHORTLIST.csv
with open(os.path.join(HERE, "REVISED_DAILY_SHORTLIST.csv"), "w", newline="", encoding="utf-8") as fh:
    cols = ["revised_rank", "old_rank", "rank_change", "product_name", "brand", "category", "subcategory", "priority_tier",
            "retailer", "current_price_aed", "previous_price_aed_retailer_claimed", "claimed_discount_pct",
            "deal_score", "data_confidence", "priority_bonus_applied", "ranking_key_deal_score_plus_bonus",
            "in_top10", "in_top20", "identity_level", "variant", "availability_status", "final_recheck_result", "final_recheck_at",
            "comparable_prices", "analyst_label_judgement", "retailer_product_url", "source_url", "image_url", "why_worth_considering", "missing_information_and_risks"]
    w = csv.writer(fh); w.writerow(cols)
    for x in new_sorted:
        w.writerow([x["_new"], x["_rank"], x["_move"], x["product_name"], x["brand"], x["category"], x["_sub"], x["_tier"],
                    x["retailer"], x["current_price_aed"], x["previous_price_aed_retailer_claimed"], x["claimed_discount_pct"],
                    x["deal_score"], x["data_confidence"], BONUS[x["_tier"]], x["_adj"],
                    "yes" if x["_new"] <= TOP_SMALL else "no", "yes" if x["_new"] <= TOPN else "no",
                    x["identity_level"], x["variant"], x["availability_status"], x["final_recheck_result"], x["final_recheck_at"],
                    x["comparable_prices"], x["analyst_label_judgement"], x["retailer_product_url"], x["source_url"], x["image_url"],
                    x["why_worth_considering"], x["missing_information_and_risks"]])

# ---------------------------------------------------------------- near misses (not included; thresholds unchanged)
near = []
for r in scored:
    if r["classification"] != "REVIEW": continue
    d, c = f(r["deal_score"]), f(r["confidence"])
    if d is None or c is None: continue
    if r["verification_result"] != "price_match": continue
    sub, tier, rule = classify(r["category"], r["title"])
    if tier in ("A", "B") and d >= 60 and c >= 75:
        near.append({"title": r["title"], "retailer": r["retailer"], "price": r["current_price"], "category": r["category"],
                     "sub": sub, "tier": tier, "deal": d, "conf": c, "was": r["previous_price_retailer_claimed"], "disc": r["computed_discount_pct"]})
near.sort(key=lambda z: -z["deal"])

# blocked-domain review items in tier A with strong scores (cannot be verified today)
blocked = []
for r in scored:
    if r["classification"] != "REVIEW": continue
    d, c = f(r["deal_score"]), f(r["confidence"])
    if d is None or d < 60: continue
    if r["verification_result"] != "not_requested_domain_blocked_today": continue
    sub, tier, rule = classify(r["category"], r["title"])
    if tier in ("A", "B"):
        blocked.append({"title": r["title"], "retailer": r["retailer"], "deal": d, "conf": c, "tier": tier, "vr": r["verification_result"]})

# ---------------------------------------------------------------- write comparison CSV
rows = []
o10, n10 = cut(TOP_SMALL); o20, n20 = cut(TOPN)
for x in new_sorted:
    if x["_move"] > 0: ch = "moved_up"
    elif x["_move"] < 0: ch = "moved_down"
    else: ch = "unchanged"
    n = x["product_name"]
    rows.append({
        "row_type": "shortlist_item", "product_name": n, "category": x["category"], "subcategory": x["_sub"], "priority_tier": x["_tier"],
        "retailer": x["retailer"], "current_price_aed": x["current_price_aed"], "deal_score": x["deal_score"], "data_confidence": x["data_confidence"],
        "old_rank": x["_rank"], "revised_rank": x["_new"], "rank_change": x["_move"], "change": ch,
        "top10_status": ("entered_top10" if n in n10 - o10 else "left_top10" if n in o10 - n10 else "in_top10_both" if n in n10 else "outside_top10_both"),
        "top20_status": ("entered_top20" if n in n20 - o20 else "left_top20" if n in o20 - n20 else "in_top20_both" if n in n20 else "outside_top20_both"),
        "full_shortlist_status": "in_both (eligibility unchanged)", "analyst_label_judgement": x["analyst_label_judgement"], "note": ""})
for z in near:
    rows.append({"row_type": "near_miss_not_included", "product_name": z["title"], "category": z["category"], "subcategory": z["sub"], "priority_tier": z["tier"],
                 "retailer": z["retailer"], "current_price_aed": z["price"], "deal_score": z["deal"], "data_confidence": z["conf"],
                 "old_rank": "", "revised_rank": "", "rank_change": "", "change": "not_eligible", "top10_status": "", "top20_status": "", "full_shortlist_status": "below 72 deal-score threshold (unchanged)",
                 "analyst_label_judgement": (labels.get(z["title"], {}).get("label", "")), "note": "REVIEW; price verified at retailer; not promoted because quality thresholds are unchanged"})
for z in blocked:
    rows.append({"row_type": "blocked_not_verifiable", "product_name": z["title"], "category": "", "subcategory": "", "priority_tier": z["tier"],
                 "retailer": z["retailer"], "current_price_aed": "", "deal_score": z["deal"], "data_confidence": z["conf"],
                 "old_rank": "", "revised_rank": "", "rank_change": "", "change": "not_eligible", "top10_status": "", "top20_status": "",
                 "full_shortlist_status": "price could not be verified (" + z["vr"] + ")", "analyst_label_judgement": "", "note": "REVIEW; retailer blocks automated price check today"})
with open(os.path.join(HERE, "CATEGORY_PRIORITY_COMPARISON.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader()
    for r in rows: w.writerow(r)

# ---------------------------------------------------------------- distributions
def dist(lst, key):
    return collections.Counter(key(x) for x in lst)
def by(order, n, key):
    src = old if order == "old" else new_sorted
    pos = (lambda x: x["_rank"]) if order == "old" else (lambda x: x["_new"])
    return dist([x for x in src if pos(x) <= n], key)

out = {"variants": vm, "near": near, "blocked": blocked,
       "dist": {n: {"old_cat": by("old", n, lambda x: x["category"]), "new_cat": by("new", n, lambda x: x["category"]),
                    "old_tier": by("old", n, lambda x: x["_tier"]), "new_tier": by("new", n, lambda x: x["_tier"]),
                    "old_sub": by("old", n, lambda x: x["_sub"]), "new_sub": by("new", n, lambda x: x["_sub"])} for n in (10, 20, 32)}}
with open(os.path.join(HERE, "results.json"), "w") as fh: json.dump(out, fh, indent=1, default=str)

# ---------------------------------------------------------------- console summary (md is written from this)
print(json.dumps(vm, indent=1, default=str))
print("\nNEW ORDER")
for x in new_sorted:
    print(x["_new"], x["_rank"], x["_move"], x["_tier"], x["_sub"], "|", x["product_name"][:48], x["retailer"], x["current_price_aed"], x["_deal"], x["_conf"], x["analyst_label_judgement"])
print("top10 entered", n10 - o10, "left", o10 - n10)
print("top20 entered", n20 - o20, "left", o20 - n20)
for n in (10, 20, 32):
    d = out["dist"][n]
    print(n, dict(d["old_tier"]), dict(d["new_tier"]))
    print("  old", dict(d["old_sub"])); print("  new", dict(d["new_sub"]))
print("NEAR"); [print(z) for z in near]
print("BLOCKED"); [print(z) for z in blocked[:25]]


# ================================================================= extra analysis + markdown
smart_all = [r["title"] for r in scored if SMARTWATCH.search(r["title"] or "")]
def tier_alt(x):
    if x["_sub"].startswith("Fashion accessory"): return "B"
    return x["_tier"]
alt = sorted(old, key=lambda x: (-(x["_deal"] + BONUS[tier_alt(x)]), -x["_conf"], x["_rank"]))
alt10 = [x["product_name"] for x in alt[:10]]
alt_acc10 = sum(1 for x in alt[:10] if x["_sub"].startswith("Fashion accessory")); new_acc10 = sum(1 for x in new_sorted[:10] if x["_sub"].startswith("Fashion accessory")); alt_foot10 = sum(1 for x in alt[:10] if x["_sub"]=="Footwear"); alt_A10 = sum(1 for x in alt[:10] if x["_tier"]=="A")
core_in_top20 = sum(1 for x in new_sorted[:TOPN] if x["_rank"] <= 20)
nA = sum(1 for x in old if x["_tier"] == "A"); nB = sum(1 for x in old if x["_tier"] == "B"); nC = sum(1 for x in old if x["_tier"] == "C")
v1set = {x["product_name"] for x in sorted(old, key=variants["V1 tie-break only (tier, then score)"])[:10]}
v1_same_set = v1set == {x["product_name"] for x in old if x["_rank"] <= 10}

def short(n, k=46): return (n if len(n) <= k else n[:k - 1] + "…").replace("|", "/")
def mdt(head, body):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"] + ["| " + " | ".join(str(c) for c in r) + " |" for r in body])

vt = mdt(["Variant", "Tier A in top 10", "Tier C in top 10", "Top-10 mean Deal Score", "Top-20 min Deal Score", "Worst quality inversion (pts)", "Pairs out of Deal Score order"],
         [[n, m["top10_A"], m["top10_C"], m["top10_mean_deal"], m["top20_min_deal"], m["worst_inversion_pts"], m["inversion_pairs"]] for n, m in vm.items()])
full = mdt(["Rev. rank", "Old rank", "Move", "Product", "Category (source)", "Subcategory", "Tier", "Retailer", "AED", "Deal Score", "Confidence"],
           [[x["_new"], x["_rank"], ("▲%d" % x["_move"]) if x["_move"] > 0 else ("▼%d" % -x["_move"]) if x["_move"] < 0 else "=",
             short(x["product_name"]), x["category"], x["_sub"], x["_tier"], x["retailer"], x["current_price_aed"], x["deal_score"], x["data_confidence"]] for x in new_sorted])
ups = sorted([x for x in new_sorted if x["_move"] > 0], key=lambda x: -x["_move"])
downs = sorted([x for x in new_sorted if x["_move"] < 0], key=lambda x: x["_move"])
unch = [x for x in new_sorted if x["_move"] == 0]
upt = mdt(["Product", "Tier", "Old → new", "Deal Score"], [[short(x["product_name"]), x["_tier"], "%d → %d (▲%d)" % (x["_rank"], x["_new"], x["_move"]), x["deal_score"]] for x in ups])
dnt = mdt(["Product", "Tier", "Old → new", "Deal Score"], [[short(x["product_name"]), x["_tier"], "%d → %d (▼%d)" % (x["_rank"], x["_new"], -x["_move"]), x["deal_score"]] for x in downs])

def entl(n):
    o = {x["product_name"]: x for x in old if x["_rank"] <= n}; nw = {x["product_name"]: x for x in new_sorted if x["_new"] <= n}
    return [nw[k] for k in nw if k not in o], [o[k] for k in o if k not in nw]
e10, l10 = entl(10); e20, l20 = entl(20)
def lst(rows):
    if not rows: return "none"
    return "\n".join("- %s (%s, tier %s, Deal Score %s, confidence %s; old rank %d, revised rank %d)" % (x["product_name"], x["retailer"], x["_tier"], x["deal_score"], x["data_confidence"], x["_rank"], x["_new"]) for x in rows)

def dtab(n):
    d = out["dist"][n]
    cats = sorted(set(d["old_cat"]) | set(d["new_cat"]))
    t1 = mdt(["Source category", "Current", "Revised"], [[c, d["old_cat"].get(c, 0), d["new_cat"].get(c, 0)] for c in cats])
    subs = sorted(set(d["old_sub"]) | set(d["new_sub"]))
    t2 = mdt(["Subcategory (title-keyword based)", "Current", "Revised"], [[c, d["old_sub"].get(c, 0), d["new_sub"].get(c, 0)] for c in subs])
    t3 = mdt(["Priority tier", "Current", "Revised"], [[t, d["old_tier"].get(t, 0), d["new_tier"].get(t, 0)] for t in "ABC"])
    return t3 + "\n\n" + t1 + "\n\n" + t2

nm = mdt(["Product", "Retailer", "AED", "Tier", "Deal Score", "Confidence", "Retailer price check"],
         [[short(z["title"], 52), z["retailer"], z["price"], z["tier"], z["deal"], z["conf"], "price_match"] for z in near[:8]])
v0, v3, v5, v4 = vm["V0 current (Deal Score order)"], vm["V3 bonus A+2 / B+1 (CHOSEN)"], vm["V5 strict tier first"], vm["V4 bonus A+4 / B+2"]
now = datetime.datetime.now().strftime("%A, %b %d, %Y, %I:%M %p")
v1txt = "the top-10 set is identical to the current one" if v1_same_set else "the top-10 set differs from the current one by only a swap of near-equal items"
dd = round(v0["top10_mean_deal"] - v3["top10_mean_deal"], 2)
gain = v3["top10_A"] - v0["top10_A"]

md = f"""# Category-priority test (Dubai Online)

Run: {now} Dubai time (UTC+4). Script: [category_priority.py](category_priority.py). Data: the existing real dataset from the deal-optimization run. No new collection, no changes to scoring.

## 1. Result in one paragraph

The revised ranking keeps the **same 32 qualified deals** (eligibility, Deal Score and Data Confidence are untouched) and only changes their **order**. A bounded priority bonus (**+2.0 points for priority tier A, +1.0 for tier B, 0 for tier C**) is added to the Deal Score **only to sort**; the bonus is never shown as a score. In the top 10, priority-tier-A products (perfume, headphones, power banks) go from **{v0["top10_A"]} to {v3["top10_A"]}** and fashion/footwear/sportswear from **{v0["top10_C"]} to {v3["top10_C"]}**. The cost is small: the top-10 average Deal Score drops from {v0["top10_mean_deal"]} to {v3["top10_mean_deal"]}, and the lowest Deal Score in the top 20 drops from {v0["top20_min_deal"]} to {v3["top20_min_deal"]}. Confidence is unaffected (lowest in the top 20: {v3["top20_min_conf"]} both ways). **A deal that is more than 2.0 Deal Score points better is never ranked below a lower-priority one.** The list is only modestly better for Dubai Online, because only {nA} of the 32 qualified deals are in a high-priority category and **there are no beauty, skincare, smartwatch or home-appliance deals among them**. Ranking cannot create supply that the quality filter did not pass.

## 2. What was NOT changed

- Deal Score, Data Confidence, thresholds (GOOD = Deal Score at least 72 and Confidence at least 75; TOP = at least 80/80 plus a comparable price), verification, de-duplication, collection and sources are unchanged. The same 32 deals are eligible. Nothing entered the shortlist because of its category and nothing was removed because of its category.
- No existing report or dataset was modified or deleted. Only README.md and STATUS_FOR_REVIEW.md got new links.
- No demand, popularity, sales volume or profit figure is used. The analyst labels (G/M) are shown for information only and are not used in ranking.

## 3. Category tiers (from the brief)

| Tier | Meaning | What maps to it in the data |
|---|---|---|
| **A** (highest) | Beauty, skincare, personal care, haircare/beauty tools, perfumes, popular consumer electronics, smartphones and accessories, earbuds, headphones, smartwatches, power banks | pipeline categories Beauty & skincare, Perfume & fragrances, Electronics, Smartphones & accessories, Laptops; plus any title matching a smartwatch keyword |
| **B** (secondary) | Home appliances, kitchen, useful home gadgets, lifestyle | Home appliances, Home & living, Other useful consumer products |
| **C** (lower) | General clothing, shoes and sneakers, generic fashion, sportswear | Fashion, Sportswear & lifestyle |

Decisions on ambiguous cases:
- **Smartwatches count as electronics (tier A)**, because the brief lists them among highest-priority products. They are detected only by title keywords (smart watch, Apple Watch, Galaxy Watch, Fitbit, Garmin, Amazfit and similar). **{len(smart_all)} of the 582 scored records match today, and none is in the shortlist**, so this rule has no effect on today's result.
- **Conventional watches (Lacoste and Guess analog or chronograph), bags and sunglasses stay in tier C.** DealOasis and the pipeline file them under Fashion, and the brief names "generic fashion products" as lower priority. As a sensitivity check I also tried tier B for them: the top 10 would hold {alt_acc10} watch/bag items (against {new_acc10} in the chosen ranking) and {alt_foot10} footwear items, with {alt_A10} tier-A items. The shift toward priority categories would be weaker but still present. Tier C is the literal reading of the brief. This is the one judgement call Ahmad may want to override, and it is a one-line change.
- The subcategories shown (footwear, watch, bag, sunglasses, clothing, sports equipment, power bank, earbuds/headphones) come from title keywords on items the pipeline already categorised. Nothing finer is invented, and the source category is always preserved in the outputs.
- Known data weakness: Reef Perfumes "Glow Bundle" and "Rosa Bundle" are filed under Fashion by the source. They are not in the shortlist, so there is no effect today, and the source category was not corrected.

## 4. Why this ranking rule (six rules tested on the same 32 deals)

{vt}

"Worst quality inversion" is the largest Deal Score gap by which a lower-scored deal was placed above a higher-scored one. For V3 it is at most 2.0 points by construction (bonus A = 2.0, C = 0) and it measured {v3["worst_inversion_pts"]}.

- **V1 (tie-break only)** barely changes anything: {v1txt}, and the tier-A count in the top 10 stays at {vm["V1 tie-break only (tier, then score)"]["top10_A"]}. Deal Scores sit in a narrow band (72.1 to 77.8), so exact ties are rare.
- **V2 (+1/+0.5)** adds only {vm["V2 bonus A+1 / B+0.5"]["top10_A"] - v0["top10_A"]} tier-A item to the top 10. Too little.
- **V3 (+2/+1, chosen)** is the largest bonus that cannot lift any deal above one that is more than 2.0 points better. The earlier sensitivity test showed that moving weights by 5 points reshuffles borderline ranks, and the whole qualified band is only 5.7 points wide, so 2.0 points is inside the scoring's own noise. It lifts {gain} tier-A items into the top 10.
- **V4 (+4/+2)** and **V5 (strict tier first)** let a tier-A deal beat a clearly better one by up to {v4["worst_inversion_pts"]} and {v5["worst_inversion_pts"]} points. V5 would put the 72.3 Guess perfume above the 77.8 Lacoste watch. That is category priority overriding deal quality, which the brief forbids. Rejected.

Checks of "quality always wins" under V3:
- The Marshall Major V headphones (Deal Score 77.5, tier A) are rank 1. The weakest tier-A item, Guess 1981 Los Angeles EDT (72.3), ranks 20, **below** the Anker power bank (75.4) and every other tier-A deal.
- No tier-A deal is ranked above a tier-C deal that scores more than 2.0 higher. The boundary case is Versace Eros (75.8 + 2.0 = 77.8), which ties the Lacoste watch (77.8). The tie is broken by Data Confidence (91.5 against 82.5).

## 5. The revised ranking (all 32)

Deal Score and Data Confidence are the original, unchanged values.

{full}

## 6. What moved

**Moved up ({len(ups)}):**

{upt}

**Moved down ({len(downs)}):**

{dnt}

**Unchanged:** {len(unch)} items. Every item that moved up is tier A and every item that moved down is tier C. The largest drop is {-downs[0]["_move"]} places. All of them keep their Deal Score and stay in the 32-deal list.

## 7. Who enters and leaves

The eligible set is unchanged, so **at the full 32-item level nobody enters or leaves**. What matters in practice is the part Ahmad reads first: the top 10 and the top 20.

**Top 10, entered:**
{lst(e10)}

**Top 10, left:**
{lst(l10)}

**Top 20, entered:**
{lst(e20)}

**Top 20, left:**
{lst(l20)}

Caution on the top-20 change: the one item that enters, Guess 1981 Los Angeles EDT (old rank 27), is outside the stable core found in the earlier sensitivity test (old ranks 1 to 20 appeared in all 15 variants; ranks 21 to 32 in only 8 to 13 of 15). The item that leaves, Ray-Ban Jack sunglasses (74.2), was in the stable core. {core_in_top20} of the 20 revised top-20 items are from the old stable core. This is the main cost of the bonus. It is small, but it is real.

## 8. Category distribution before and after

### Top 10
{dtab(10)}

### Top 20
{dtab(20)}

### All 32
{dtab(32)}

The full list does not change composition ({nC} tier C, {nA} tier A, {nB} tier B), because eligibility is unchanged. Tier B (home appliances, kitchen, home gadgets, lifestyle) has **no** qualified deals today.

## 9. Beauty, skincare and electronics: what the data holds

- **Beauty and skincare: 0 qualified deals.** The revised list is not padded with beauty. The best tier-A and B candidates that are not qualified, because their Deal Score is below 72, are shown below (all had their price matched at the retailer):

{nm}

  They are in [CATEGORY_PRIORITY_COMPARISON.csv](CATEGORY_PRIORITY_COMPARISON.csv) as near_miss_not_included. Relaxing the threshold for priority categories would be a decision about quality, and this test does not support doing it silently.
- **Electronics:** only 2 qualified deals (Marshall Major V headphones, Anker MagGo power bank). Another {len(blocked)} tier-A or B items with a Deal Score of 60 or more (best: {blocked[0]["deal"]}) sit in review because their retailers (Amazon, Noon, Sharaf DG, Virgin) block automated price checks, so their price is unverified and their confidence is only {min(z["conf"] for z in blocked)} to {max(z["conf"] for z in blocked)}. They cannot qualify until a legitimate way to verify their prices exists, and they are listed in the comparison CSV as blocked_not_verifiable. Their Deal Scores are also below 72 today, so a verified price alone would not be enough to qualify them. This is the biggest reason there is little electronics, and it is a data-access limit rather than a ranking issue.
- **Perfume:** 8 qualified deals, **all from Centrepoint**, so perfume strength depends on one retailer's pricing.

## 10. Is the revised shortlist better for Dubai Online?

| Measure | Current | Revised |
|---|---|---|
| Tier-A products in top 10 | {v0["top10_A"]} | {v3["top10_A"]} |
| Tier-C (fashion, footwear, sportswear) in top 10 | {v0["top10_C"]} | {v3["top10_C"]} |
| Footwear in top 10 | {out["dist"][10]["old_sub"].get("Footwear", 0)} | {out["dist"][10]["new_sub"].get("Footwear", 0)} |
| Tier-A products in top 20 | {v0["top20_A"]} | {v3["top20_A"]} (all {nA} tier-A deals) |
| Top-10 mean Deal Score | {v0["top10_mean_deal"]} | {v3["top10_mean_deal"]} |
| Top-20 lowest Deal Score | {v0["top20_min_deal"]} | {v3["top20_min_deal"]} |
| Top-20 lowest Data Confidence | {v0["top20_min_conf"]} | {v3["top20_min_conf"]} |
| Analyst-judged weak items (M) in top 20 | {v0["top20_weak_labels"]} | {v3["top20_weak_labels"]} |
| Price verified at retailer | 32 of 32 | 32 of 32 |

**Verdict: modestly better, with a small and bounded cost.**

For: (1) the top 10 now leads with a headphone, perfumes and a power bank instead of three watches and two sneakers; (2) all {nA} tier-A deals are inside the top 20; (3) no quality gate was touched, all 32 prices remain verified, and no deal was lifted above one that is more than 2.0 points better.

Against or limits: (1) the top-10 average Deal Score fell by {dd}; (2) Guess 1981 Los Angeles (72.3, borderline) now sits in the top 20 ahead of the Ray-Ban sunglasses (74.2); (3) the change cannot add beauty, smartwatches or appliances because none qualified.

"Better opportunities" here means better aligned with the stated priorities at nearly the same measured quality. It does not mean higher profit: costs, demand and resale prices are unknown and none of that was used.

## 11. Limitations

- One day of data (one DealOasis snapshot, older DealOasis deals and Centrepoint listings). The effect on another day's mix could be larger or smaller.
- The bonus size was chosen from six rules tested on these same 32 deals, so the choice is tuned on this data. The 2.0-point bound is a structural guarantee and does not depend on today's data.
- Subcategories come from title keywords. A mislabelled title would be mis-tiered (the Reef Perfumes bundles filed under Fashion are an example in the data, not in the shortlist).
- Tier is a business preference from Ahmad, not a measured profit signal.
- "Was" prices are retailer-claimed, no shortlisted deal has a comparable price at another retailer, and there are still 0 TOP deals. These existing limits are unchanged.
- The analyst label column is a judgement, not measured data, and is not used in ranking.

## 12. Files

- [REVISED_DAILY_SHORTLIST.csv](REVISED_DAILY_SHORTLIST.csv): the 32 deals in revised order with old rank, tier, subcategory, unchanged scores, URLs and risks.
- [CATEGORY_PRIORITY_COMPARISON.csv](CATEGORY_PRIORITY_COMPARISON.csv): every item with old and new rank, movement, top-10 and top-20 enter/leave status, plus near-miss and blocked review items that are not included.
- [category_priority.py](category_priority.py): the post-processing script (read-only on existing files). Re-run with python3 category_priority.py.
- [results.json](results.json): machine-readable test numbers.
"""
with open(os.path.join(HERE, "CATEGORY_PRIORITY_TEST.md"), "w", encoding="utf-8") as fh: fh.write(md)
print("md written", len(md))
