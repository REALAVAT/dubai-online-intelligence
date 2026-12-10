"""Turn the category-page products into universe records (same schema and the same Stage B identity functions as
deal-optimization/scripts/build_universe.py), and build the combined universe = existing 582 records + new records.
Category used for scoring = the retailer's own category mapped to our taxonomy (initial classification); when the retailer category
is not informative (ACE 'Clearance deals'), the existing keyword classifier is used and flagged. keyword_category is kept for comparison.
Writes data/new_records.csv, data/universe.csv (combined), data/universe_new_only.csv"""
import csv, re, pathlib, sys
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent; REPO = ROOT.parent
sys.path.insert(0, str(ROOT / "scripts"))
from identity import find_brand, brand_tier, url_code, attrs, model_name, category, norm
OLD = list(csv.DictReader(open(REPO / "deal-optimization/data/universe.csv")))
F = list(OLD[0].keys()); EXTRA = ["retailer_category", "retailer_category_mapped", "keyword_category", "category_basis", "page_type", "page_label", "also_on_pages"]
P = list(csv.DictReader(open(ROOT / "data/category_page_products.csv")))
def f(x):
    try: return float(x)
    except: return None
def map_retailer_cat(rc, retailer):
    c = rc.lower()
    if re.search(r"fragrance|perfume", c): return "Perfume & fragrances"
    if re.search(r"makeup|skin|hair|bath|personal care|beauty", c): return "Beauty & skincare"
    if re.search(r"watch|jewell", c): return "Fashion"
    if retailer == "Sun & Sand Sports":
        return "Sportswear & lifestyle" if re.search(r"running|training|football|basketball|sport", c) and "sports fashion" not in c else "Fashion"
    if re.search(r"kitchen appliances|small appliances|home appliances|appliances", c): return "Home appliances"
    if re.search(r"^furniture|home decor|bedding|dining|storage|outdoor|garden", c): return "Home & living"   # before 'tv': 'Furniture > Living Room > TV & Media Units' is furniture
    if re.search(r"\btv\b|television|audio|electronics", c): return "Electronics"
    if re.search(r"kitchen|bath|living", c): return "Home & living"
    return ""
CODE = {"Centrepoint": "CP", "Faces": "FC", "ACE": "AC", "Danubehome": "DH", "Sun & Sand Sports": "SS"}
out, seen = [], {}
for r in P:
    key = (r["retailer"], r["sku"] or r["product_url"])
    if key in seen:
        seen[key]["also_on_pages"] = (seen[key]["also_on_pages"] + "; " + r["page_label"]).strip("; "); continue
    o = {k: "" for k in F + EXTRA}
    src = "centrepoint" if r["retailer"] == "Centrepoint" else "category_page"
    o.update(uid=f"CPD-{CODE[r['retailer']]}-{r['sku']}", source=src, source_set="category_page_test_" + r["page_type"], source_record_id=r["sku"],
             aggregator_url=r["page_url"], title=r["title"], retailer=r["retailer"], retailer_domain=r["retailer_domain"], current_price=r["current_price"],
             previous_price_retailer_claimed=r["previous_price"], displayed_discount_pct=re.sub(r"\D", "", r["retailer_discount_shown"]) if "%" in r["retailer_discount_shown"] else "",
             product_url=r["product_url"], image_url=r["image_url"], availability_source_claim=r["availability"], collected_at=r["collected_at"], sku=r["sku"],
             source_category=r["retailer_category"], notes=r["notes"], retailer_category=r["retailer_category"], page_type=r["page_type"], page_label=r["page_label"])
    if r["notes"].startswith("color="): o["color"] = r["notes"][6:].lower(); o["variant"] = "color=" + o["color"]
    o["brand"], o["brand_source"] = find_brand(r["title"], "", r["brand"]) if r["brand"] else find_brand(r["title"], r["retailer"], "")
    o["model_code"] = url_code(o["product_url"], o["retailer_domain"]) if r["retailer"] != "Centrepoint" else ""
    a = attrs(o["title"])
    for k in ("color", "size", "size_volume", "capacity", "generation"):
        if not o.get(k): o[k] = a[k]
    if not o["model_code"]: o["model_code"] = a["model_code"]
    o["brand_tier"] = brand_tier(o["brand"]) or ""
    o["model"] = model_name(o["title"], o["brand"])
    cur, prev = f(o["current_price"]), f(o["previous_price_retailer_claimed"])
    if cur is not None and prev and prev > cur:
        o["computed_discount_pct"] = round((prev - cur) / prev * 100, 1); o["saving_aed"] = round(prev - cur, 2)
    vv = [o["color"] and "color=" + o["color"], o["size"] and "size=" + o["size"], o["size_volume"] and "volume=" + o["size_volume"], o["capacity"] and "capacity=" + o["capacity"], o["generation"] and "gen=" + o["generation"]]
    o["variant"] = o["variant"] or "; ".join(x for x in vv if x)
    kc = category(o["title"], "Beauty" if re.search(r"beauty|fragrance|perfume", r["retailer_category"], re.I) else "")
    mc = map_retailer_cat(r["retailer_category"], r["retailer"])
    o["keyword_category"], o["retailer_category_mapped"] = kc, mc
    o["category"], o["category_basis"] = (mc, "retailer category") if mc else (kc, "keyword classifier (retailer category not informative)")
    seen[key] = o; out.append(o)
# overlap with the existing universe (same retailer URL)
old_urls = {r["product_url"].split("?")[0].rstrip("/").lower(): r["uid"] for r in OLD if r.get("product_url")}
for o in out:
    u = o["product_url"].split("?")[0].rstrip("/").lower()
    if u in old_urls: o["notes"] = (o["notes"] + f"; already in current universe as {old_urls[u]}").strip("; ")
with open(ROOT / "data/new_records.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=F + EXTRA); w.writeheader(); w.writerows(out)
with open(ROOT / "data/universe.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=F, extrasaction="ignore"); w.writeheader(); w.writerows(OLD + [o for o in out if f(o["current_price"])])   # listings with no readable price are not scored (extraction failure, counted in the report)
print("raw rows", len(P), "unique new records", len(out), "already in current universe", sum(1 for o in out if "already in current universe" in o["notes"]))
print(Counter(o["retailer"] for o in out)); print("discounted", Counter(o["retailer"] for o in out if o["previous_price_retailer_claimed"]))
print("category basis", Counter(o["category_basis"] for o in out)); print(Counter(o["category"] for o in out if o["previous_price_retailer_claimed"]))
