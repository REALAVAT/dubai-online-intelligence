"""Multi-stage deal filter + two-score ranking (Stages A-E). Offline: reads data/universe.csv, data/image_checks.csv,
data/retailer_checks.csv (Round 4 re-checks) and the morning verification already inside universe.csv. No network.
Usage: pipeline.py CONFIG.json OUTDIR      -> OUTDIR/scored.csv, OUTDIR/metrics.json"""
import sys, csv, json, re, math, glob, pathlib, datetime
from collections import Counter, defaultdict
from identity import norm
ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.load(open(sys.argv[1])); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
def rd(p):
    p = pathlib.Path(p); return list(csv.DictReader(open(p))) if p.exists() else []
def f(x):
    try: return float(str(x).replace(",", ""))
    except: return None
def clamp(x, a=0, b=100): return max(a, min(b, x))
U = rd(ROOT / "data/universe.csv")
IMG = {r["uid"]: r for r in rd(ROOT / "data/image_checks.csv")}
RC = {}
for r in rd(ROOT / "data/retailer_checks.csv"): RC[r["uid"]] = r          # latest Round-4 check per uid
NOW = datetime.datetime(2026, 12, 10, 18, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=4)))
BLOCKED_DOMAINS = set(CFG.get("blocked_domains", []))

# ---------- comparables (Stage C) ----------
STOP = {"for","the","and","with","in","of","men","women","mens","womens","unisex","kids","new","spray","natural","edt","edp","eau","de","toilette","parfum","s","ml","by","a"}
GENERIC = {"shoes","shoe","sneakers","sneaker","trainers","running","training","lace","up","low","ankle","sports","sport","casual","walking","slip","on"}
from identity import COLORS as _COL
COLW = {w for c in _COL for w in c.split()}
def key_tokens(title, brand):
    t = set(norm(title).split()) - STOP - GENERIC - COLW
    for w in norm(brand).split(): t.discard(w)
    return t
def ident_key(r):
    return (r["brand"], frozenset(key_tokens(r["title"], r["brand"])), r["size_volume"], r["capacity"], (r["color"] or ""))
# external comparison lists: the single Phase A reads of Greedy /deals.md, Pricena price-drops and Fynds /api/offers (evidence only,
# not an ongoing source - those platforms forbid automated/commercial reuse without permission)
EXT = []
try:
    g = open(glob.glob("/workspace/aggregator-research/evidence/raw/greedy/greedy_ae_deals_md*")[0]).read()
    for l in g.splitlines():
        m = re.match(r"\| \[(.+?)\]\((.+?)\) \| (.+?) \| AED ([\d,.]+) \|", l)
        if m: EXT.append(("greedy (Phase A read 2026-12-10)", m.group(1), m.group(3), f(m.group(4))))
    fy = json.load(open(glob.glob("/workspace/aggregator-research/evidence/raw/fynds/fynds_ae_api_offers_*")[0]))
    for p in fy["products"]: EXT.append(("fynds (Phase A read, feed last refreshed 2026-11-26)", p["name"], p.get("store_name", ""), f(p.get("lowest_price"))))
except Exception as e:
    print("external evidence not available:", e)

def comparables(r, pool):
    out = []
    k = ident_key(r)
    for o in pool:
        if o["uid"] == r["uid"] or o["retailer"] == r["retailer"] or not o["brand"] or o["brand"] != r["brand"]: continue
        if f(o["current_price"]) is None: continue
        ko = ident_key(o)
        if ko[2] != k[2] or ko[3] != k[3]: continue
        if k[4] and ko[4] and k[4] != ko[4]: continue
        A, B = k[1], ko[1]
        j = len(A & B) / max(1, len(A | B))
        if j >= CFG["comparable_min_jaccard"]:
            out.append({"source": o["source"] + ":" + o["retailer"], "title": o["title"], "price": f(o["current_price"]), "match": "exact" if (j >= 0.9 and k[4] == ko[4]) else "probable", "jaccard": round(j, 2)})
    if r["brand"]:
        A = key_tokens(r["title"], r["brand"])
        for src, title, store, price in EXT:
            if not price or r["brand"] not in norm(title): continue
            vol = re.search(r"(\d+)\s?ml", title, re.I)
            if r["size_volume"] and (not vol or vol.group(1) + " ml" != r["size_volume"].replace(".0", "")): continue
            B = key_tokens(title, r["brand"]); j = len(A & B) / max(1, len(A | B))
            if j >= CFG["comparable_min_jaccard"]:
                out.append({"source": src + ":" + store, "title": title, "price": price, "match": "probable", "jaccard": round(j, 2)})
    return out

# ---------- Stage A ----------
def stage_a(rows):
    A = CFG["stage_a"]; seen_url, seen_t = {}, {}
    for r in rows:
        r["_flags"], r["_reject"] = [], []
        rc = RC.get(r["uid"], {})
        r["_rc"] = rc
        if not r.get("title"): r["_reject"].append("unreadable / page not loaded"); continue
        if not r["product_url"].startswith("http"): r["_reject"].append("missing or invalid product URL")
        cp = f(r["current_price"])
        if cp is None or cp <= 0: r["_reject"].append("missing current price")
        if r["source"] == "centrepoint" and not r["previous_price_retailer_claimed"]:
            r["_reject"].append("not a deal (no reduced price shown)"); continue
        if A["require_previous_price"] and not r["previous_price_retailer_claimed"]: r["_reject"].append("no previous price shown")
        k1 = r["product_url"].split("?")[0].rstrip("/").lower()
        k2 = (r["retailer"], " ".join(sorted(norm(r["title"]).split())), r["current_price"])
        if k1 in seen_url: r["_reject"].append("duplicate listing (same retailer URL as " + seen_url[k1] + ")")
        elif k2 in seen_t: r["_reject"].append("duplicate listing (same retailer, title and price as " + seen_t[k2] + ")")
        seen_url.setdefault(k1, r["uid"]); seen_t.setdefault(k2, r["uid"])
        res = rc.get("result", "")
        if res in ("page_gone", "redirected_away_from_product", "out_of_stock"): r["_reject"].append("expired / unavailable at retailer (" + res + ")")
        if r.get("pm_http_status") not in ("", "200", "not re-read", None) and r["source"] == "dealoasis": r["_reject"].append("deal page no longer loads on DealOasis")
        if res == "price_changed_or_mismatch":
            rp = f(rc.get("retailer_price"))
            if rp is not None and cp and rp > cp * 1.005: r["_reject"].append(f"price rose at retailer (AED {rp:g} vs listed {cp:g}) - deal expired or inconsistent")
            elif rp is not None:
                r["_flags"].append(f"retailer price now lower (AED {rp:g}) - aggregator price stale")
                if CFG["scoring"].get("r5_rules"):
                    r["current_price"] = f"{rp:g}"; r["_price_from_retailer"] = True
                    pp = f(r["previous_price_retailer_claimed"])
                    if pp and pp > rp: r["computed_discount_pct"] = round((pp - rp) / pp * 100, 1); r["saving_aed"] = round(pp - rp, 2)
        if r.get("morning_verification") == "price_mismatch" and not rc: r["_reject"].append("morning retailer check found a different price")
        if cp is not None and not (A["min_price"] <= cp <= A["max_price"]): r["_reject"].append(f"price outside AED {A['min_price']}-{A['max_price']}")
        dp = f(r["computed_discount_pct"]) or 0
        if r["previous_price_retailer_claimed"] and dp < A["min_discount"]: r["_reject"].append(f"claimed discount below {A['min_discount']}%")
        if dp > A["suspicious_discount"]:
            (r["_reject"] if A["reject_suspicious"] else r["_flags"]).append(f"claimed discount {dp}% above {A['suspicious_discount']}% - treat as unreliable")
        if r["category"] in A["exclude_categories"]: r["_reject"].append("category not relevant (" + r["category"] + ")")
        if A.get("min_saving_aed") and (f(r["saving_aed"]) or 0) < A["min_saving_aed"]: r["_reject"].append(f"AED saving below {A['min_saving_aed']}")
        if A.get("reject_unverifiable_domains") and r["retailer_domain"] in BLOCKED_DOMAINS: r["_reject"].append("retailer page cannot be checked (domain blocks automated requests)")
        im = IMG.get(r["uid"], {})
        if im.get("image_ok") == "no": (r["_reject"] if A["reject_broken_image"] else r["_flags"]).append("image URL broken or not an image")
        if not r["brand"]: r["_flags"].append("brand unknown")
        if r.get("price_changed_since_morning") == "yes": r["_flags"].append(f"price changed today (morning AED {r['morning_price']}, now AED {r['current_price']})")
        if r["retailer_domain"] in BLOCKED_DOMAINS: r["_flags"].append("retailer blocks automated checks")

# ---------- Stage B ----------
SIZED = re.compile(r"\b(shoes?|sneakers?|boots?|sandals?|pumps|loafers|moccasins|mules|slippers|dress|shirt|t-shirt|tee|jeans|skirt|jacket|coat|hoodie|sweater|sweatshirt|cardigan|leggings|shorts|tracksuit|jersey|top|ring)\b", re.I)
def stage_b(r):
    rc = r["_rc"]; brand_ok = bool(r["brand"]); cat = r["category"]
    code = r["model_code"] or r["sku"] or rc.get("page_sku", "")
    need = []
    if cat == "Perfume & fragrances": need = ["size_volume"]
    elif cat in ("Smartphones & accessories", "Electronics", "Laptops", "Home appliances") : need = ["capacity|model_code|generation"]
    elif SIZED.search(r["title"]): need = ["color"]
    have = all(any(r.get(x) for x in n.split("|")) for n in need)
    sized = bool(SIZED.search(r["title"])) and cat not in ("Perfume & fragrances", "Beauty & skincare")
    if brand_ok and code and have: lvl = "exact" if not sized else "exact model, size not specified"
    elif brand_ok and len(key_tokens(r["title"], r["brand"])) >= 2: lvl = "probable"
    else: lvl = "uncertain"
    r["identity_level"] = lvl; r["sized_item"] = "yes" if sized else ""
    pts = (40 if brand_ok else 0) + (30 if code else 0) + (30 if have and need else (15 if not need else 0))
    if sized: pts -= 10
    if rc.get("page_brand") and brand_ok and norm(rc["page_brand"]).split()[:1] == norm(r["brand"]).split()[:1]: pts += 10
    return clamp(pts)

# ---------- scores ----------
CATW = {"Beauty & skincare":100,"Perfume & fragrances":100,"Electronics":100,"Smartphones & accessories":95,"Laptops":100,"Home appliances":85,
        "Home & living":70,"Fashion":70,"Sportswear & lifestyle":80,"Other useful consumer products":45,"Other (grocery / consumables)":10}
RESALE = {"Perfume & fragrances":100,"Beauty & skincare":85,"Electronics":95,"Smartphones & accessories":85,"Laptops":90,"Home appliances":75,
          "Sportswear & lifestyle":70,"Fashion":60,"Home & living":40,"Other useful consumer products":40,"Other (grocery / consumables)":10}
def score(r, pool):
    S = CFG["scoring"]; cp = f(r["current_price"]); pp = f(r["previous_price_retailer_claimed"]); dp = f(r["computed_discount_pct"]) or 0
    sav = f(r["saving_aed"]) or 0; rc = r["_rc"]; im = IMG.get(r["uid"], {})
    tier = int(r["brand_tier"]) if r["brand_tier"] else None
    comps = comparables(r, pool); r["_comps"] = comps
    exact = [c for c in comps if c["match"] == "exact"]; prob = [c for c in comps if c["match"] == "probable"]
    use = exact or (prob if S["use_probable_comparables"] else [])
    # C1 price advantage vs comparable retailers
    if use:
        best = min(c["price"] for c in use); adv = (best - cp) / best * 100
        r["price_advantage_pct"] = round(adv, 1); r["price_advantage_basis"] = ("exact" if exact else "probable") + f" comparable, best other AED {best:g}"
        c1 = clamp(50 + adv * 2.5) * (1 if exact else 0.7)
        r["competitive"] = "competitive" if adv >= 5 else ("on par" if adv > -5 else "dearer than comparable")
    else:
        r["price_advantage_pct"] = "unknown"; r["price_advantage_basis"] = "no valid comparable found; only retailer-claimed discount" if pp else "unknown"
        c1 = min(S["claimed_discount_cap"], dp / 50 * S["claimed_discount_cap"]) if pp else 0
        r["competitive"] = "unknown (looks discounted; not compared)"
    # C2 discount quality + AED saving
    if dp <= 0: pq = 0
    elif dp <= 50: pq = clamp((dp - 10) / 40 * 100)
    elif dp <= S["credible_max_discount"]: pq = 100
    else: pq = clamp(100 - (dp - S["credible_max_discount"]) * 4)
    sq = clamp(math.log10(max(sav, 1)) / 3 * 100)
    c2 = 0.5 * pq + 0.5 * sq
    # C3 desirability: brand tier + DealOasis community votes (real community signal; not available for Centrepoint)
    bt = {1: 100, 2: 60, 3: 20}.get(tier, 0)
    v = f(r["community_votes"])
    vs = clamp(math.log10(v + 1) / math.log10(400) * 100) if v is not None else None
    if vs is None: c3 = bt * (1 - S["votes_weight"]) + (S["missing_votes_value"] * S["votes_weight"])
    else: c3 = bt * (1 - S["votes_weight"]) + vs * S["votes_weight"]
    # C4 commercial / resale potential (profit itself is never computed - no cost data)
    r["sized_item"] = "yes" if (SIZED.search(r["title"]) and r["category"] not in ("Perfume & fragrances", "Beauty & skincare")) else ""   # needed before C4 (fix found in Round 5)
    band = 100 if 50 <= cp <= 1500 else 60 if 1500 < cp <= 3000 else 50 if 30 <= cp < 50 else 25 if cp > 3000 else 10
    if r.get("sized_item") and r["category"] in ("Fashion", "Sportswear & lifestyle"): band -= 15
    resale = RESALE.get(r["category"], 30)
    if S.get("r5_rules"):
        t = r["title"].lower()
        if re.search(r"\b(kids?'?|youth|baby|toddler|junior|infant|older)\b", t): band -= 30; r["_flags"].append("kids/baby item - narrower resale market")
        if r["category"] in ("Fashion", "Sportswear & lifestyle"):
            if re.search(r"\b(shoes?|sneakers?|boots?|mules|trainers?|bag|duffel|backpack|watch|clutch|tote)\b", t): resale = 75
            elif re.search(r"\b(ball|football white)\b", t) and not re.search(r"shoes?|boots?", t): resale = 25
            else: resale = S.get("apparel_resale", 45)   # sized apparel: tops, tees, shorts, dresses, leggings, jackets
        if (tier or 3) >= 2 and cp > 1000 and r["category"] == "Fashion": band = min(band, 20); r["_flags"].append("niche designer item above AED 1,000 - high capital, narrow audience")
    if S.get("r5_rules") and r["category"] == "Perfume & fragrances" and not r["size_volume"]:
        resale -= 40; r["_flags"].append("perfume size/concentration not stated - cannot compare or explain the offer")
    c4 = 0.4 * band + 0.4 * resale + 0.2 * bt
    # C5 relevance / promo suitability
    c5 = 0.7 * CATW.get(r["category"], 30) + 0.3 * (100 if im.get("image_ok") == "yes" else 0)
    # C6 availability / practicality
    av = (rc.get("retailer_availability") or "").lower()
    if (rc.get("result") == "price_match" or r.get("_price_from_retailer")) and av.startswith("instock"): c6 = 100
    elif rc.get("result") == "price_match": c6 = 80
    elif r["source"] == "centrepoint" and r["availability_source_claim"] == "InStock": c6 = 70
    elif r["retailer_domain"] in BLOCKED_DOMAINS: c6 = 15
    else: c6 = 30
    W = S["deal_weights"]; comps_d = {"price_adv": c1, "discount_saving": c2, "desirability": c3, "commercial": c4, "relevance": c5, "availability": c6}
    deal = sum(W[k] * comps_d[k] for k in W) / sum(W.values())
    # ---- confidence ----
    res = rc.get("result", ""); mv = r.get("morning_verification", "")
    if res == "price_match": k1 = 100
    elif r.get("_price_from_retailer"): k1 = 90   # current price read from the retailer page today (lower than the aggregator showed)
    elif mv == "price_match" and not res: k1 = 85        # confirmed at the retailer this morning, not re-checked
    elif r["source"] == "centrepoint" and not res: k1 = 60  # price read from the retailer's own listing page, PDP not re-opened
    else: k1 = 0
    k2 = stage_b(r)
    k3 = (40 if r["product_url"].startswith("http") else 0)
    if domain_matches(r["retailer"], r["retailer_domain"]): k3 += 30
    ov = f(rc.get("title_token_overlap"))
    if ov is not None: k3 += 30 if ov >= 0.6 else 15 if ov >= 0.4 else 0
    k4 = (50 if im.get("image_ok") == "yes" else 0) + (50 if rc.get("image_consistent", "").startswith("yes") else 25 if r["source"] == "centrepoint" else 0)
    if res == "price_match" and av: k5 = 100
    elif r["source"] == "centrepoint" and r["availability_source_claim"]: k5 = 70
    elif r["availability_source_claim"]: k5 = 20
    else: k5 = 0
    ts = rc.get("checked_at") or r["collected_at"]
    try:
        age_h = (NOW - datetime.datetime.fromisoformat(ts)).total_seconds() / 3600
    except Exception: age_h = 999
    posted = r.get("posted_date") or ""
    k6 = 100 if age_h <= 8 else 70 if age_h <= 24 else 40
    if posted and not posted.startswith("10 December"): k6 -= 20 if re.match(r"(8|9) December", posted) else 40
    k7 = 100 if exact else 50 if prob else (15 if pp else 0)
    CW = S["confidence_weights"]; comps_c = {"price_verified": k1, "identity": k2, "url_identity": clamp(k3), "image": k4, "availability": k5, "freshness": clamp(k6), "comparison": k7}
    conf = sum(CW[k] * comps_c[k] for k in CW) / sum(CW.values())
    if "low title overlap" in rc.get("notes", ""): conf = min(conf, 50); r["_flags"].append("retailer page title differs - possible product mismatch")
    r.update({("d_" + k): round(v, 1) for k, v in comps_d.items()}); r.update({("c_" + k): round(v, 1) for k, v in comps_c.items()})
    return round(deal, 1), round(conf, 1)

DOMAIN_ALIASES = {"Sun & Sand Sports": "sssports", "Lulu": "luluhypermarket", "ACE": "aceuae", "Damas": "damasjewellery", "Reef Perfumes": "reefperfumes",
                  "Centrepoint": "centrepointstores", "Danubehome": "danubehome", "Homes R Us": "homesrus", "Virgin Megastore": "virginmegastore", "Sharaf DG": "sharafdg"}
def domain_matches(retailer, domain):
    core = DOMAIN_ALIASES.get(retailer) or re.sub(r"[^a-z0-9]", "", retailer.lower())
    return bool(core) and core in (domain or "").replace(".", "").replace("-", "")
def classify(r):
    T = CFG["thresholds"]
    if r["_reject"]: return "REJECT"
    d, c = r["deal_score"], r["confidence"]
    has_comp = r.get("price_advantage_pct") not in ("unknown", "", None)
    if d >= T["top"][0] and c >= T["top"][1] and (has_comp or not T.get("top_requires_comparable")): return "TOP DEAL"
    if d >= T["top"][0] and c >= T["top"][1]: r["_flags"].append("TOP-level scores but no comparable price - capped at GOOD")
    if d >= T["good"][0] and c >= T["good"][1]: return "GOOD DEAL"
    if d >= T["review_min_deal"]: return "REVIEW"
    r["_reject"].append(f"deal score {d} below {T['review_min_deal']} - not attractive enough")
    return "REJECT"

rows = [dict(r) for r in U]
# variant groups: same retailer + same title once colour words are removed (e.g. one speaker in 4 colours)
from identity import COLORS
def vgroup(r):
    t = norm(r["title"])
    for c in COLORS: t = re.sub(r"\b" + re.escape(c) + r"\b", "", t)
    return r["retailer"] + "|" + re.sub(r"\s+", " ", t).strip()
stage_a(rows)
pool = [r for r in rows if r.get("title") and f(r["current_price"])]
for r in rows:
    if not r.get("title"):
        r.update(deal_score=0, confidence=0, classification="REJECT"); continue
    r["deal_score"], r["confidence"] = score(r, pool)
    if CFG["scoring"].get("confidence_gate") and r["confidence"] < CFG["scoring"]["confidence_gate"]: r["_flags"].append("confidence below gate")
    r["classification"] = classify(r)
    r["variant_group"] = vgroup(r)
# shortlist: TOP/GOOD, best of each variant group, optional per-retailer cap
cand = sorted([r for r in rows if r["classification"] in ("TOP DEAL", "GOOD DEAL")], key=lambda r: (-r["deal_score"], -r["confidence"]))
short, per, vg = [], Counter(), set()
for r in cand:
    if r["variant_group"] in vg: r["shortlist_note"] = "other colour of a shortlisted item"; continue
    if per[r["retailer"]] >= CFG.get("per_retailer_cap", 99): r["shortlist_note"] = "retailer cap"; continue
    vg.add(r["variant_group"]); per[r["retailer"]] += 1; short.append(r)
for i, r in enumerate(short, 1): r["shortlist_rank"] = i
keep = ["uid","classification","shortlist_rank","deal_score","confidence","category","title","brand","brand_tier","model","model_code","variant","identity_level",
        "retailer","retailer_domain","current_price","previous_price_retailer_claimed","computed_discount_pct","saving_aed","price_advantage_pct",
        "price_advantage_basis","competitive","d_price_adv","d_discount_saving","d_desirability","d_commercial","d_relevance","d_availability",
        "c_price_verified","c_identity","c_url_identity","c_image","c_availability","c_freshness","c_comparison","community_votes","source","source_set",
        "product_url","aggregator_url","image_url","collected_at","flags","reject_reasons","comparables","verification_result","verification_at","variant_group"]
for r in rows:
    r["flags"] = "; ".join(r.get("_flags", [])); r["reject_reasons"] = "; ".join(r.get("_reject", []))
    r["comparables"] = json.dumps(r.get("_comps", []), ensure_ascii=False) if r.get("_comps") else ""
    rc = r.get("_rc", {}); r["verification_result"] = rc.get("result") or (("morning: " + r["morning_verification"]) if r.get("morning_verification") else "not checked")
    r["verification_at"] = rc.get("checked_at") or r.get("morning_verified_at", "")
    r.setdefault("shortlist_rank", "")
with open(OUT / "scored.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=keep, extrasaction="ignore"); w.writeheader(); w.writerows(sorted(rows, key=lambda r: (r["shortlist_rank"] == "", r["shortlist_rank"] or 0, -r["deal_score"])))
deals = [r for r in rows if r.get("title") and not (r["source"] == "centrepoint" and not r["previous_price_retailer_claimed"])]
m = {"config": CFG["name"], "records_in": len(U), "deal_records": len(deals),
     "classification": dict(Counter(r["classification"] for r in deals)), "shortlist_size": len(short),
     "shortlist_verified_price": sum(1 for r in short if r["c_price_verified"] >= 85),
     "shortlist_exact_identity": sum(1 for r in short if r["identity_level"].startswith("exact")),
     "shortlist_by_category": dict(Counter(r["category"] for r in short)), "shortlist_by_retailer": dict(Counter(r["retailer"] for r in short)),
     "top_good_by_category": dict(Counter(r["category"] for r in deals if r["classification"] in ("TOP DEAL", "GOOD DEAL"))),
     "review_by_category": dict(Counter(r["category"] for r in deals if r["classification"] == "REVIEW")),
     "reject_reasons": dict(Counter(re.sub(r"[\d.]+", "N", x.split(" (")[0].split(" - ")[0]) for r in deals for x in r.get("_reject", []))),
     "with_comparable": sum(1 for r in deals if r.get("_comps")), "shortlist": [r["uid"] for r in short]}
json.dump(m, open(OUT / "metrics.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in m.items() if k != "shortlist"}, ensure_ascii=False))
for r in short[:40]:
    print(f'{r["shortlist_rank"]:>2} {r["classification"][:4]} D{r["deal_score"]:5.1f} C{r["confidence"]:5.1f} | {r["category"][:14]:14} | {r["retailer"][:12]:12} | {r["title"][:55]:55} | {r["current_price"]} was {r["previous_price_retailer_claimed"]} | {r["verification_result"][:22]}')
