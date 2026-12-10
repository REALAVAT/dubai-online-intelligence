# COPY of feasibility/extraction-test/scripts/collect_centrepoint.py (logic unchanged). Output: deal-optimization/data/centrepoint/runs/<label>/
"""Centrepoint UAE listing collector (plain HTTP GET of public category pages, polite delay).
Two extraction methods from the same server response:
  A) embedded_state: __NEXT_DATA__ -> props.initialState (base64 JSON) -> algoliaProductReducer.data.hits
     (this is the same search-API payload the site's JS would otherwise fetch as XHR)
  B) jsonld: <script type=application/ld+json> WebPage.mainEntity.ItemList of Product/Offer
Only values present in the source are written; missing values stay empty.
Usage: collect_centrepoint.py DAY"""
import sys, re, json, base64, csv
from common import get, jsonld_blocks, now, day_dir, log, FIELDS

BASE = "https://www.centrepointstores.com/ae/en"
PAGES = [  # fixed list so day 2 repeats exactly the same collection
    ("beautyandpersonalcare", 1), ("beautyandpersonalcare", 2), ("men-shoes", 1),
]
EXTRA = ["sizes_listed", "in_stock_flag", "jsonld_price", "jsonld_availability", "page_total_products", "page_total_pages"]

def state_of(html):
    m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)<\/script>', html, re.S)
    if not m:
        return None
    nd = json.loads(m.group(1))
    return json.loads(base64.b64decode(nd["props"]["initialState"]).decode("utf-8"))

def s(v):
    return "" if v is None else str(v)

def main(day):
    rows, pagestats = [], []
    for cid, p in PAGES:
        url = f"{BASE}/c/{cid}?p={p}"
        fname = f"listing_{cid}_p{p}.html"
        st, html, err = get(url, day, "centrepoint", save_as=fname)
        ts = now()
        rec = {"url": url, "status": st, "error": err, "bytes": len(html)}
        if st != 200 or "__NEXT_DATA__" not in html:
            rec["note"] = "blocked/challenge or no data" + (" (cloudflare challenge)" if "Just a moment" in html else "")
            pagestats.append(rec); continue
        state = state_of(html)
        data = state["algoliaProductReducer"]["data"]
        hits = data.get("hits", [])
        # JSON-LD ItemList keyed by URL
        jl = {}
        for b in jsonld_blocks(html):
            if isinstance(b, dict) and b.get("@type") == "WebPage":
                for it in b.get("mainEntity", {}).get("itemListElement", []):
                    item = it.get("item", {})
                    jl[item.get("url")] = item
        rec.update({"hits": len(hits), "jsonld_items": len(jl), "nbHits": data.get("nbHits"), "nbPages": data.get("nbPages"), "page": data.get("page")})
        pagestats.append(rec)
        for h in hits:
            purl = BASE + h["url"] if h.get("url") else ""
            j = jl.get(purl, {})
            off = j.get("offers", {}) if isinstance(j.get("offers"), dict) else {}
            was, price = h.get("wasPrice"), h.get("price")
            color = (h.get("color") or {}).get("en") if isinstance(h.get("color"), dict) else h.get("color")
            rows.append({
                "source": "centrepoint", "title": s(h.get("title")), "brand": s(h.get("brand")), "model": "",
                "sku": s(h.get("sku") or h.get("pid")), "variant": ("Color: " + color) if color else "",
                "current_price": s(price), "previous_price": s(was) if (was is not None and price is not None and was != price) else "",
                "currency": "AED" if off.get("priceCurrency") == "AED" else s(h.get("currency")),
                "availability": ("InStock" if h.get("inStock") == 1 else ("OutOfStock" if h.get("inStock") == 0 else "")),
                "seller": "", "product_url": purl, "image_url": s(h.get("thumb_image")), "collected_at": ts,
                "listing_page": url, "method": "embedded_state(+jsonld cross-check)",
                "sizes_listed": "|".join(x for x in (h.get("sizeAll") or []) if isinstance(x, str)),
                "in_stock_flag": s(h.get("inStock")), "jsonld_price": s(off.get("price")),
                "jsonld_availability": s(off.get("availability")).replace("https://schema.org/", ""),
                "page_total_products": s(data.get("nbHits")), "page_total_pages": s(data.get("nbPages")),
            })
    out = day_dir(day) / "centrepoint_products.csv"
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS + EXTRA); w.writeheader(); w.writerows(rows)
    (day_dir(day) / "centrepoint_pages.json").write_text(json.dumps(pagestats, indent=1))
    print("rows", len(rows)); print(json.dumps(pagestats, indent=1))

if __name__ == "__main__":
    main(sys.argv[1])
