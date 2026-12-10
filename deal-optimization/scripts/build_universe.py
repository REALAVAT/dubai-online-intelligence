"""Build the unified record set (Stage B fields) from real collected data only. Raw inputs are read, never modified:
  - aggregator-research/REAL_AGGREGATOR_DATA/dealoasis_deals_2026-12-10.csv  (morning, 130)
  - aggregator-research/REAL_AGGREGATOR_DATA/dealoasis_verification_sample_2026-12-10.csv (morning retailer checks, 30)
  - data/dealoasis_snapshot_2026-12-10_pm.csv   (afternoon re-read of the same 130 deal pages)
  - data/dealoasis_older_deals_2026-12-10_pm.csv (next 200 deals in the DealOasis sitemap, posted before the morning set)
  - data/centrepoint/runs/2026-12-10_pm/centrepoint_products.csv (Centrepoint public listing, same 3 pages as the feasibility test)
Writes data/universe.csv"""
import csv, json, re, pathlib
from collections import Counter
from urllib.parse import urlparse
from identity import find_brand, brand_tier, url_code, attrs, model_name, category, norm
ROOT = pathlib.Path(__file__).resolve().parent.parent; REPO = ROOT.parent
AR = REPO / "aggregator-research/REAL_AGGREGATOR_DATA"
def rd(p):
    p = pathlib.Path(p); return list(csv.DictReader(open(p))) if p.exists() else []
morning = rd(AR / "dealoasis_deals_2026-12-10.csv")
mver = {r["record_id"]: r for r in rd(AR / "dealoasis_verification_sample_2026-12-10.csv")}
pm = {r["record_id"]: r for r in rd(ROOT / "data/dealoasis_snapshot_2026-12-10_pm.csv")}
older = rd(ROOT / "data/dealoasis_older_deals_2026-12-10_pm.csv")
cp = rd(ROOT / "data/centrepoint/runs/2026-12-10_pm/centrepoint_products.csv")
cp_morning = {r["sku"]: r for r in rd(REPO / "feasibility/extraction-test/runs/2026-12-10/centrepoint_products.csv")}

F = ["uid","source","source_set","source_record_id","aggregator_url","title","brand","brand_source","brand_tier","model","model_code","sku",
     "category","source_category","variant","color","size","size_volume","capacity","generation","retailer","retailer_domain",
     "current_price","previous_price_retailer_claimed","displayed_discount_pct","computed_discount_pct","saving_aed","product_url","image_url",
     "availability_source_claim","community_votes","no_deal_votes","posted_date","collected_at","morning_price","pm_price","pm_http_status",
     "pm_in_sitemap","price_changed_since_morning","morning_verification","morning_verified_price","morning_verified_at","notes"]
def f(x):
    try: return float(x)
    except: return None
def mk(src, sset, r):
    o = {k: "" for k in F}
    o.update(source=src, source_set=sset)
    return o
out = []
def fill_common(o):
    a = attrs(o["title"])
    for k in ("color","size","size_volume","capacity","generation"): 
        if not o.get(k): o[k] = a[k]
    if not o["model_code"]: o["model_code"] = a["model_code"]
    o["brand_tier"] = brand_tier(o["brand"]) or ""
    o["model"] = model_name(o["title"], o["brand"])
    cur, prev = f(o["current_price"]), f(o["previous_price_retailer_claimed"])
    if cur is not None and prev and prev > cur:
        o["computed_discount_pct"] = round((prev - cur) / prev * 100, 1); o["saving_aed"] = round(prev - cur, 2)
    vv = [o["color"] and "color=" + o["color"], o["size"] and "size=" + o["size"], o["size_volume"] and "volume=" + o["size_volume"],
          o["capacity"] and "capacity=" + o["capacity"], o["generation"] and "gen=" + o["generation"]]
    if not o["variant"]: o["variant"] = "; ".join(x for x in vv if x)
    return o

for sset, rows in (("dealoasis_morning", morning), ("dealoasis_older", older)):
    for r in rows:
        if sset == "dealoasis_older" and r.get("http_status") != "200": 
            o = mk("dealoasis", sset, r); o.update(uid="DO-" + r["record_id"][:8], source_record_id=r["record_id"], aggregator_url=r["aggregator_url"], notes="deal page not loaded", collected_at=r["collected_at"]); out.append(o); continue
        p = pm.get(r["record_id"], {}) if sset == "dealoasis_morning" else r
        o = mk("dealoasis", sset, r)
        o.update(uid="DO-" + r["record_id"][:8], source_record_id=r["record_id"], aggregator_url=r["aggregator_url"], title=r["title"],
                 retailer=r["retailer"], retailer_domain=r["retailer_domain"], current_price=(p.get("current_price") or r["current_price"]),
                 previous_price_retailer_claimed=(p.get("previous_price") or r["previous_price"]) if (p.get("current_price") or "") else r["previous_price"],
                 displayed_discount_pct=r["discount_pct_displayed"], product_url=r["retailer_product_url"], image_url=r["image_url"],
                 availability_source_claim=r["availability_jsonld"], community_votes=(p.get("community_votes") or r["community_votes"]),
                 no_deal_votes=p.get("no_deal_votes",""), posted_date=r["posted_date_displayed"], source_category=r["category"],
                 collected_at=(p.get("collected_at") or r["collected_at"]), notes=r.get("notes",""))
        if sset == "dealoasis_morning":
            o["morning_price"] = r["current_price"]; o["pm_price"] = p.get("current_price",""); o["pm_http_status"] = p.get("http_status","not re-read")
            o["pm_in_sitemap"] = p.get("in_sitemap_now","")
            if p.get("current_price") and f(p["current_price"]) != f(r["current_price"]): o["price_changed_since_morning"] = "yes"
            v = mver.get(r["record_id"])
            if v: o.update(morning_verification=v.get("reviewed_result") or v["result"], morning_verified_price=v["retailer_price_found"], morning_verified_at=v["checked_at"])
        else:
            o["pm_http_status"] = r["http_status"]; o["pm_in_sitemap"] = r.get("in_sitemap_now","")
        o["brand"], o["brand_source"] = find_brand(o["title"], o["retailer"], r.get("brand",""))
        o["model_code"] = url_code(o["product_url"], o["retailer_domain"]); o["sku"] = o["model_code"]
        o["category"] = category(o["title"], o["source_category"])
        out.append(fill_common(o))

for r in cp:
    o = mk("centrepoint", "centrepoint_listing_pm", r)
    o.update(uid="CP-" + r["sku"], source_record_id=r["sku"], title=r["title"], retailer="Centrepoint", retailer_domain="centrepointstores.com",
             current_price=r["current_price"], previous_price_retailer_claimed=r["previous_price"], product_url=r["product_url"], image_url=r["image_url"],
             availability_source_claim=r["availability"], collected_at=r["collected_at"], sku=r["sku"], model_code="", source_category=r["listing_page"].split("/c/")[1].split("?")[0],
             variant=r["variant"].replace("Color: ", "color="), color=r["variant"].replace("Color: ", "").lower() if r["variant"] else "")
    o["brand"], o["brand_source"] = find_brand(r["title"], "", r["brand"])
    m = cp_morning.get(r["sku"])
    if m:
        o["morning_price"] = m["current_price"]; o["pm_price"] = r["current_price"]
        if f(m["current_price"]) != f(r["current_price"]): o["price_changed_since_morning"] = "yes"
    o["category"] = category(r["title"], "Beauty" if "beauty" in o["source_category"] else "Fashion")
    if "men-shoes" in o["source_category"] and o["category"] == "Fashion" and re.search(r"sport|running|training", r["title"], re.I): o["category"] = "Sportswear & lifestyle"
    out.append(fill_common(o))

seen = Counter()
for o in out:   # make uid unique (the same Centrepoint SKU can be listed twice across pages)
    seen[o["uid"]] += 1
    if seen[o["uid"]] > 1: o["uid"] = o["uid"] + "-" + str(seen[o["uid"]]); o["notes"] = (o["notes"] + " repeated listing of the same SKU;").strip()
with open(ROOT / "data/universe.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=F); w.writeheader(); w.writerows(out)
from collections import Counter
print(len(out), Counter(o["source_set"] for o in out))
print(Counter(o["category"] for o in out if o["previous_price_retailer_claimed"]))
print("brand known", sum(1 for o in out if o["brand"]), "of", len(out), Counter(o["brand_source"] for o in out))
