"""Offline analysis (no network): duplicates, field completeness, category mapping, cross-platform matching against the
single Greedy /deals.md, Pricena price-drops page and Fynds /api/offers responses read during Phase A, and previous-price
check inside the saved retailer pages. Writes REAL_AGGREGATOR_DATA/dealoasis_deals_2026-12-10_enriched.csv and evidence/analysis.json"""
import csv, json, re, glob
from collections import Counter
from common import ROOT, text, jsonld
D = ROOT / "REAL_AGGREGATOR_DATA"
rows = list(csv.DictReader(open(D / "dealoasis_deals_2026-12-10.csv")))
ver = {r["record_id"]: r for r in csv.DictReader(open(D / "dealoasis_verification_sample_2026-12-10.csv"))}

PRI = [
 ("Perfumes", r"\b(perfume|parfum|eau de|edp|edt|cologne|fragrance|oud|attar|bakhoor)\b"),
 ("Home & living", r"\b(sofa|bed|crib|mattress|pillow|duvet|towel|curtain|rug|lamp|chair|table|cabinet|drawers?|chest of|wardrobe|cookware|pan|pot|dinner|bowl|mug|storage|rack|shed|decor|candle|vase|shelf)\b"),
 ("Beauty & skincare", r"\b(serum|moisturi[sz]er|cleanser|skincare|skin care|sunscreen|spf|toner|mask|cream|lotion)\b"),
 ("Cosmetics & personal care", r"\b(lipstick|mascara|foundation|makeup|eyeliner|concealer|shampoo|conditioner|razor|trimmer|hair removal|ipl|epilator|toothbrush|hair dryer|straightener|deodorant|nail)\b"),
 ("Sports & lifestyle", r"\b(running|training|trainer|football|yoga|gym|dumbbell|bike|bicycle|tennis|padel|sportswear|rowing machine|treadmill|tracksuit|backpack)\b"),
 ("Fashion", r"\b(dress|shirt|t-shirt|tee|jeans|trousers|pants|skirt|jacket|coat|hoodie|sweater|sneakers?|shoes?|boots?|sandals?|heels|bag|handbag|wallet|sunglasses|top|blazer|shorts|loafers|slippers|mules|abaya|jumpsuit|cardigan)\b"),
 ("Electronics & smartphones", r"\b(iphone|galaxy|smartphone|phone|airpods|earbuds|headphones?|speaker|tv|television|camera|smartwatch|watch \d|playstation|ps5|gopro|smart ring|action camera|xbox|nintendo|tablet|ipad|soundbar|console)\b"),
 ("Laptops & accessories", r"\b(laptop|macbook|notebook|monitor|keyboard|mouse|ssd|hard drive|router|printer|charger|power bank|usb|hub)\b"),
 ("Home appliances", r"\b(fridge|refrigerator|washer|washing machine|dryer|air fryer|microwave|oven|vacuum|dishwasher|blender|kettle|coffee machine|espresso|air conditioner|fan|iron|cooker)\b"),
]
def pri_cat(r):
    t = (r["title"] + " " + r.get("category","")).lower()
    for name, pat in PRI:
        if re.search(pat, t): return name
    c = r.get("category","")
    return {"Fashion":"Fashion","Electronics":"Electronics & smartphones","Home & Garden":"Home & living","Sports":"Sports & lifestyle"}.get(c, "Other / not priority")

def norm(s):
    s = s.lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    stop = {"for","the","and","with","in","of","a","men","women","unisex","new","ml","by"}
    return {w for w in s.split() if w not in stop and len(w) > 1}
def jacc(a, b):
    return len(a & b) / max(1, len(a | b))

# comparison lists from the single Phase A reads (not exported as datasets)
others = []
g = open(glob.glob(str(ROOT / "evidence/raw/greedy/greedy_ae_deals_md*"))[0]).read()
for l in g.splitlines():
    m = re.match(r"\| \[(.+?)\]\((.+?)\) \| (.+?) \| AED ([\d,.]+) \|", l)
    if m: others.append(("greedy", m.group(1), m.group(3), m.group(4).replace(",","")))
fy = json.load(open(glob.glob(str(ROOT / "evidence/raw/fynds/fynds_ae_api_offers_*"))[0]))
for p in fy["products"]: others.append(("fynds", p["name"], p.get("store_name",""), str(p.get("lowest_price",""))))
pt = text(open(glob.glob(str(ROOT / "evidence/raw/pricena/*pricedrops*"))[0]).read())
for m in re.finditer(r"Price was AED ([\d,.]+) \((\d+)% drop\) (.+?) AED ([\d,.]+) \d+%", pt):
    others.append(("pricena", m.group(3)[:150], "", m.group(4).replace(",","")))
oc = Counter(o[0] for o in others)

# duplicates
url_c = Counter(r["retailer_product_url"] for r in rows)
title_c = Counter((r["retailer"], " ".join(sorted(norm(r["title"])))) for r in rows)
matches = []
out = []
for r in rows:
    r = dict(r)
    r["priority_category"] = pri_cat(r)
    r["duplicate_of_url"] = "yes" if url_c[r["retailer_product_url"]] > 1 else ""
    r["duplicate_same_title_same_retailer"] = "yes" if title_c[(r["retailer"], " ".join(sorted(norm(r["title"]))))] > 1 else ""
    try:
        cp, pp = float(r["current_price"]), float(r["previous_price"]) if r["previous_price"] else None
        r["discount_pct_computed"] = round((pp - cp) / pp * 100, 1) if pp else ""
    except: r["discount_pct_computed"] = ""
    v = ver.get(r["record_id"])
    r["verification_status"] = v["result"] if v else "not_checked"
    r["verified_at"] = v["checked_at"] if v else ""
    # previous price visible in saved retailer page?
    r["retailer_page_shows_previous_price"] = ""
    if v and v["result"] == "price_match" and r["previous_price"]:
        files = glob.glob(str(ROOT / "evidence/raw/retailer_verify/*"))
        from common import safe
        f = ROOT / "evidence/raw/retailer_verify" / (safe(r["retailer_product_url"]) + ".html")
        if f.exists():
            h = f.read_text()
            pv = r["previous_price"]; pvs = {pv, pv + ".0", pv + ".00", f"{float(pv):,.0f}", f"{float(pv):,.2f}"}
            r["retailer_page_shows_previous_price"] = "yes" if any(re.search(r"(?<![\d.])" + re.escape(x) + r"(?![\d])", h) for x in pvs) else "not found in HTML"
    best = None
    nr = norm(r["title"])
    for o in others:
        s = jacc(nr, norm(o[1]))
        if best is None or s > best[0]: best = (s, o)
    r["best_cross_platform_match"] = f"{best[1][0]}: {best[1][1][:80]} @ {best[1][2]} AED {best[1][3]} (similarity {best[0]:.2f})" if best and best[0] >= 0.5 else ""
    if best and best[0] >= 0.5: matches.append((r["title"], r["retailer"], r["current_price"], best))
    out.append(r)
F = list(out[0].keys())
with open(D / "dealoasis_deals_2026-12-10_enriched.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=F); w.writeheader(); w.writerows(out)
fields = ["title","brand","model","variant","current_price","previous_price","discount_pct_displayed","retailer","retailer_product_url","category","image_url","availability_jsonld","posted_date_displayed"]
res = {
 "records": len(rows),
 "field_fill": {k: sum(1 for r in rows if r[k]) for k in fields},
 "retailers": Counter(r["retailer"] for r in rows).most_common(),
 "dealoasis_category": Counter(r["category"] for r in rows).most_common(),
 "priority_category": Counter(r["priority_category"] for r in out).most_common(),
 "dup_url": sum(1 for r in out if r["duplicate_of_url"]), "dup_title": sum(1 for r in out if r["duplicate_same_title_same_retailer"]),
 "discount_display_vs_computed_mismatch": [ (r["title"][:60], r["discount_pct_displayed"], r["discount_pct_computed"]) for r in out if r["discount_pct_displayed"] and r["discount_pct_computed"] != "" and abs(float(r["discount_pct_displayed"]) - float(r["discount_pct_computed"])) > 1.5],
 "discount_buckets": Counter(("<20" if d < 20 else "20-39" if d < 40 else "40-59" if d < 60 else "60+") for d in [float(r["discount_pct_computed"]) for r in out if r["discount_pct_computed"] != ""]),
 "comparison_lists": oc, "cross_matches_ge_0.5": [(m[0][:70], m[1], m[2], m[3][1][0], m[3][1][1][:70], m[3][1][2], m[3][1][3], round(m[3][0], 2)) for m in matches],
 "verification": Counter(r["verification_status"] for r in out),
 "prev_price_on_retailer_page": Counter(r["retailer_page_shows_previous_price"] for r in out if r["retailer_page_shows_previous_price"]),
}
json.dump(res, open(ROOT / "evidence/analysis.json", "w"), indent=1, default=str)
print(json.dumps(res, indent=1, default=str)[:6000])
