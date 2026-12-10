# COPY of feasibility/extraction-test/scripts/verify_centrepoint.py (logic unchanged). Output: deal-optimization/data/centrepoint/runs/<label>/
"""Independent verification for Centrepoint: open each sampled product page separately (new HTTP GET of
its PDP URL) and compare every captured listing field with what the product page itself shows.
PDP evidence used, in order of authority:
  1. displayed: the server-rendered price block (id="details-price": current, then struck previous price),
     the <h1> title, and visible "Color :" label
  2. pdp_state: productPageReducerBL in __NEXT_DATA__ (variant priceInfo, options, assets, brand)
  3. pdp_jsonld: schema.org Product/Offer on the PDP (recorded; not used as truth - see report)
Usage: verify_centrepoint.py DAY [N_PER_PAGE]"""
import sys, re, json, csv, base64, html as H
from common import get, jsonld_blocks, now, day_dir

def state_of(h):
    m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)<\/script>', h, re.S)
    return json.loads(base64.b64decode(json.loads(m.group(1))["props"]["initialState"]).decode("utf-8")) if m else None

def text(fragment):
    t = re.sub(r"<script.*?<\/script>|<style.*?</style>", " ", fragment, flags=re.S)
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", t))).strip()

def num(x):
    try: return float(x)
    except: return None

def displayed(h):
    out = {"title": "", "cur": None, "prev": None, "color": ""}
    m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
    if m: out["title"] = text(m.group(1))
    m = re.search(r'id="details-price">(.*?)</div></div></div>', h, re.S)
    if m:
        nums = re.findall(r">[^<0-9]*?([0-9][0-9,]*(?:\.[0-9]+)?)\s*<", m.group(1) + "<")
        if nums: out["cur"] = num(nums[0].replace(",", ""))
        if len(nums) > 1: out["prev"] = num(nums[1].replace(",", ""))
    i = h.find('id="details-price"')
    if i > 0:
        seg = text(h[i:i + 8000]); m2 = re.search(r"Color : ([^<]*?)(?: Size :| <| Product Details|$)", seg)
        if m2: out["color"] = m2.group(1).strip()[:60]
    return out

def pick_sample(rows, n):
    by = {}
    for r in rows: by.setdefault(r["listing_page"], []).append(r)
    out = []
    for page, rs in by.items():
        k = len(rs); chosen = [rs[i] for i in sorted({0, k // 4, k // 2, (3 * k) // 4, k - 1})]
        chosen += [r for r in rs if r["previous_price"]][:2]
        seen = set()
        for r in chosen[:max(n, 5) + 2]:
            if r["sku"] not in seen: seen.add(r["sku"]); out.append(r)
    return out

FIELDS_CHECKED = ["title", "brand", "sku", "variant", "current_price", "previous_price", "availability", "image_url", "product_url"]

def main(day, n, offline=False):
    global get
    if offline:  # re-parse PDP responses already fetched by an earlier verification run of the same day
        def get(url, day_, source, save_as=None, **k):
            p = day_dir(day_) / "raw" / source / save_as
            return (200, p.read_text(), "") if p.exists() else (None, "", "not saved")
    rows = list(csv.DictReader(open(day_dir(day) / "centrepoint_products.csv")))
    sample = pick_sample(rows, n)
    results = []
    for r in sample:
        st, h, err = get(r["product_url"], day, "centrepoint", save_as=f"pdp_{r['sku']}.html")
        fetched = [x.get("at") for x in (json.loads(l) for l in open(day_dir(day) / "access_log.jsonl")) if x.get("event") == "http_get" and x.get("url") == r["product_url"]]
        res = {"listing_sku": r["sku"], "listing_url": r["product_url"], "listing_page": r["listing_page"], "pdp_status": st, "pdp_fetched_at": fetched[-1] if fetched else "", "compared_at": now(), "checks": {}}
        if st != 200 or "__NEXT_DATA__" not in h:
            res["error"] = err or f"status {st}" + (" cloudflare challenge" if "Just a moment" in h else ""); results.append(res); continue
        d = ((state_of(h) or {}).get("productPageReducerBL", {}) or {}).get("data", {}) or {}
        pj = next((b for b in jsonld_blocks(h) if isinstance(b, dict) and b.get("@type") == "Product"), {})
        off = pj.get("offers", {}) if isinstance(pj.get("offers"), dict) else {}
        disp = displayed(h)
        variants = d.get("variants") or []
        vmatch = [v for v in variants if str(v.get("sku")) == r["sku"] or (v.get("optionValues") or {}).get("Color") == r["sku"]]
        state_prices = sorted({(v.get("priceInfo") or {}).get("price", {}).get("amount") for v in vmatch} - {None}) if vmatch else \
            ([(d.get("priceInfo") or {}).get("price", {}).get("amount")] if d.get("productType") == "STANDARD" else [])
        color_label = shade = ""
        for o in d.get("options") or []:
            ac = o.get("attributeChoice") or {}
            for av in ac.get("allowedValues", []):
                if str(av.get("value")) == r["sku"]:
                    if ac.get("attributeName") == "Color": color_label = av.get("label", "")
                    if ac.get("attributeName") == "ShadeColor": shade = av.get("label", "")
        assets = [str(a.get("url", "")).split("?")[0].rsplit("/", 1)[-1] for a in d.get("assets") or []]
        img = r["image_url"].split("?")[0].rsplit("/", 1)[-1]
        jl_av = str(off.get("availability", "")).replace("https://schema.org/", "")
        c = res["checks"]
        c["title"] = {"listing": r["title"], "pdp_displayed": disp["title"], "match": r["title"] == disp["title"]}
        c["brand"] = {"listing": r["brand"], "pdp_state": (d.get("brand") or {}).get("displayValue"), "pdp_jsonld": (pj.get("brand") or {}).get("name"),
                      "match": r["brand"] == (d.get("brand") or {}).get("displayValue")}
        c["sku"] = {"listing": r["sku"], "pdp_url_id": r["product_url"].rsplit("/", 1)[-1], "pdp_variant_found": bool(vmatch) or d.get("productType") == "STANDARD",
                    "match": r["product_url"].rsplit("/", 1)[-1] == r["sku"] and (bool(vmatch) or d.get("productType") == "STANDARD")}
        c["variant"] = {"listing": r["variant"], "pdp_color_option": color_label, "pdp_shade": shade, "pdp_displayed_color": disp["color"],
                        "match": (r["variant"] == ("Color: " + color_label)) if (r["variant"] or color_label) else None}
        c["current_price"] = {"listing": num(r["current_price"]), "pdp_displayed": disp["cur"], "pdp_state_variant_prices": state_prices, "pdp_jsonld": off.get("price"),
                              "match": num(r["current_price"]) == disp["cur"]}
        c["previous_price"] = {"listing": num(r["previous_price"]), "pdp_displayed": disp["prev"], "match": num(r["previous_price"]) == disp["prev"]}
        c["availability"] = {"listing": r["availability"], "pdp_jsonld": jl_av, "match": r["availability"] == jl_av}
        c["image_url"] = {"listing_file": img, "in_pdp_assets": img in assets, "n_assets": len(assets), "match": img in assets}
        c["product_url"] = {"pdp_status": st, "match": st == 200}
        c["_jsonld_price_equals_displayed"] = off.get("price") is not None and num(off.get("price")) == disp["cur"]
        c["_sale_end"] = next(((v.get("priceInfo") or {}).get("activeEndDate") for v in vmatch if (v.get("priceInfo") or {}).get("priceType") == "salePrice"), None)
        res["pdp_sizes"] = [av.get("label") for o in d.get("options") or [] if (o.get("attributeChoice") or {}).get("attributeName") == "Size" for av in o["attributeChoice"]["allowedValues"]]
        results.append(res)
    (day_dir(day) / "centrepoint_verification.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))
    print("checked", len(results), "errors", sum(1 for x in results if x.get("error")))
    for f in FIELDS_CHECKED:
        vals = [x["checks"][f]["match"] for x in results if f in x.get("checks", {})]
        print(f"{f:15s} match {vals.count(True):3d}  mismatch {vals.count(False):3d}  n/a {vals.count(None)}")
    print("pdp jsonld price == displayed price:", sum(1 for x in results if x.get("checks", {}).get("_jsonld_price_equals_displayed")), "of", len(results))
    for x in results:
        bad = {f: x["checks"][f] for f in FIELDS_CHECKED if x.get("checks", {}).get(f, {}).get("match") is False}
        if bad or x.get("error"): print("MISMATCH", x["listing_sku"], x.get("error"), json.dumps(bad, ensure_ascii=False)[:600])

if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 5, "--offline" in sys.argv)
