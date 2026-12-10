"""Category-page discovery test - collector. Reads a fixed, small list of retailer category / sale pages with one plain GET each
(robots.txt checked first, 5 s apart, no retries, blocks recorded). Extracts only values present in the server HTML.
Writes data/category_page_products.csv and data/page_stats.json. Raw HTML -> evidence/raw (private repo only).
Retailer category = the retailer's own breadcrumb / analytics category / page category, kept verbatim in retailer_category."""
import re, json, csv, base64, html as H, sys
from common_cpd import get, jsonld, now, ROOT

PAGES = [  # (retailer, page_type, page_label, url)
 ("Centrepoint", "category", "Beauty > Fragrance p1", "https://www.centrepointstores.com/ae/en/c/beautyandpersonalcare-fragrance?p=1"),
 ("Centrepoint", "category", "Beauty > Fragrance p2", "https://www.centrepointstores.com/ae/en/c/beautyandpersonalcare-fragrance?p=2"),
 ("Centrepoint", "category", "Beauty > Makeup p1", "https://www.centrepointstores.com/ae/en/c/beautyandpersonalcare-makeup?p=1"),
 ("Centrepoint", "category", "Beauty > Skincare p1", "https://www.centrepointstores.com/ae/en/c/beautyandpersonalcare-skin?p=1"),
 ("Centrepoint", "category", "Beauty > Haircare p1", "https://www.centrepointstores.com/ae/en/c/beautyandpersonalcare-hair?p=1"),
 ("Centrepoint", "category", "Men > Watches p1", "https://www.centrepointstores.com/ae/en/c/men-watchesandjewellery-watches?p=1"),
 ("Faces", "sale", "Beauty sale p1", "https://www.faces.ae/en/beauty-sale"),
 ("Faces", "sale", "Beauty sale p2", "https://www.faces.ae/en/beauty-sale?start=48"),
 ("Faces", "category", "Perfume p1", "https://www.faces.ae/en/perfume"),
 ("ACE", "sale", "Offers > Small appliances", "https://www.aceuae.com/en/category/offers/home-appliances-offers/Small-Appliances"),
 ("ACE", "sale", "Offers > Clearance deals", "https://www.aceuae.com/en/category/offers/clearance-deals"),
 ("Danubehome", "category", "Electronics & appliances > Kitchen appliances", "https://www.danubehome.com/ae/en/c/electronics-and-appliances/kitchen-appliances"),
 ("Danubehome", "sale", "Sale", "https://www.danubehome.com/ae/en/c/sale"),
 ("Sun & Sand Sports", "sale", "Sale > Shoes (contrast)", "https://en-ae.sssports.com/sale/shoes"),
 ("Lulu", "sale", "Deals", "https://gcc.luluhypermarket.com/en-ae/deals/"),
 ("Lulu", "category", "Electronics", "https://gcc.luluhypermarket.com/en-ae/electronics/"),
]
DOM = {"Centrepoint": "centrepointstores.com", "Faces": "faces.ae", "ACE": "aceuae.com", "Danubehome": "danubehome.com",
       "Sun & Sand Sports": "en-ae.sssports.com", "Lulu": "gcc.luluhypermarket.com"}
F = ["retailer","retailer_domain","page_type","page_label","page_url","position","title","brand","sku","current_price","previous_price",
     "retailer_discount_shown","availability","retailer_category","product_url","image_url","collected_at","extraction_method","notes"]
def num(x):
    try: return float(str(x).replace(",", "").replace("\u202f", "").strip())
    except: return None
def s(v): return "" if v is None else str(v)
def unent(x): return H.unescape(x or "")

def centrepoint(b):
    m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)<\/script>', b, re.S)
    if not m: return [], "no __NEXT_DATA__"
    st = json.loads(base64.b64decode(json.loads(m.group(1))["props"]["initialState"]).decode("utf-8"))
    hits = st["algoliaProductReducer"]["data"].get("hits", []); out = []
    for h in hits:
        was, price = h.get("wasPrice"), h.get("price")
        bc = h.get("breadcrumbCategories") or []
        cat = " > ".join(x.split("#", 1)[1] if "#" in x else x for x in bc) if isinstance(bc, list) else s(bc)
        color = (h.get("color") or {}).get("en") if isinstance(h.get("color"), dict) else h.get("color")
        out.append(dict(title=s(h.get("title")), brand=s(h.get("brand")), sku=s(h.get("sku") or h.get("pid")), current_price=s(price),
            previous_price=s(was) if (was is not None and price is not None and num(was) and num(price) and num(was) > num(price)) else "",
            retailer_discount_shown="", availability=("InStock" if str(h.get("inStock")) == "1" else ("OutOfStock" if str(h.get("inStock")) == "0" else "")),
            retailer_category=cat, product_url="https://www.centrepointstores.com/ae/en" + h["url"] if h.get("url") else "",
            image_url=s(h.get("thumb_image")), extraction_method="embedded_state algolia hits (same as feasibility collector)", notes=("color=" + color) if color else ""))
    return out, ""

def sfcc_tiles(b, kind):
    """Faces / Sun & Sand Sports (Salesforce Commerce Cloud) product tiles: analytics JSON on the tile + displayed sale price."""
    out = []
    starts = [m.start() for m in re.finditer(r'<div class="(?:js-product-tile-container product|product)[^"]*" data-pid="', b)]
    for i, st in enumerate(starts):
        seg = b[st: starts[i + 1] if i + 1 < len(starts) else st + 30000]
        ga = re.search(r'data-gtm-enhanced(?:ecommerce|-ecommerce)-impression="([^"]+)"', seg)
        if not ga: continue
        g = json.loads(unent(ga.group(1))); g = g[0] if isinstance(g, list) else g
        link = re.search(r'<a[^>]+href="(/(?:en/)?[^"]*?(?:/p/|\.html)[^"]*)"', seg)
        img = re.search(r'<img[^>]+class="[^"]*tile-image[^"]*"[^>]+src="([^"]+)"', seg) or re.search(r'<img[^>]+src="(https://[^"]+)"', seg)
        cats = " > ".join(x for x in [g.get("item_category"), g.get("item_category2"), g.get("item_category3"), g.get("item_category4")] if x)
        if kind == "faces":
            sale = re.search(r'<span class="value" content="([\d.]+)"', seg)
            cur = num(sale.group(1)) if sale else None; lst = num(g.get("price"))
            disc = num(g.get("discount")) or 0
            on_sale = "price-on-sale" in seg
            # the analytics 'price' is the list price of ONE variant; accept it as the previous price only when the tile is styled
            # as on sale AND list price - analytics discount equals the displayed price (otherwise it can be another size's price)
            prev = lst if (on_sale and disc > 0 and lst and cur and abs((lst - disc) - cur) <= 1) else None
            badge = re.search(r'custom-badge[^>]*>\s*([^<]{1,30})<', seg)
            rng = "price shown as range ('from') - several sizes/shades" if re.search(r'price-range-from-txt', seg) else ""
            title = (s(g.get("item_brand")) + " " + s(g.get("item_name"))).strip()
            base = "https://www.faces.ae"
            av = "InStock" if g.get("item_in_stock") is True else ("OutOfStock" if g.get("item_in_stock") is False else "")
        else:
            cur = num(g.get("price")); lst = num(g.get("item_original_price"))
            prev = lst if (lst and cur and lst > cur) else None
            badge = None; rng = ""
            title = (s(g.get("item_brand")) + " " + s(g.get("item_name"))).strip()
            base = "https://en-ae.sssports.com"; av = ""
            col = g.get("item_variant"); rng = ("color=" + col) if col else ""
        out.append(dict(title=title, brand=s(g.get("item_brand")), sku=s(g.get("item_variant_id") or g.get("item_variant") or g.get("item_id")) if kind != "faces" else s(g.get("item_variant") or g.get("item_id")),
            current_price=f"{cur:g}" if cur else "", previous_price=f"{prev:g}" if prev else "", retailer_discount_shown=(badge.group(1).strip() if badge else ""),
            availability=av, retailer_category=cats, product_url=(base + unent(link.group(1))) if link else "", image_url=unent(img.group(1)) if img else "",
            extraction_method="SFCC tile analytics JSON + displayed price", notes=rng))
    return out, ("" if out else "no product tiles parsed")

def ace(b, page_label):
    out = []
    for m in re.finditer(r'<a target="_self"[^>]+href="(/en/products/[^"]+)"', b):
        seg = b[m.start(): m.start() + 9000]
        nxt = seg.find('<a target="_self"', 10)
        if nxt > 0: seg = seg[:nxt]
        name = re.search(r'PLPProductCard_productName[^>]*>\s*<h3[^>]*>([^<]*)</h3>\s*<p[^>]*>([^<]*)</p>', seg)
        prices = re.findall(r'<span class="([^"]*)"[^>]*>AED\s*([\d,.]+)</span>', seg.replace("\u202f", " "))
        if not name or not prices: continue
        cur = num(prices[0][1]); prev = next((num(p) for c, p in prices[1:] if "strikethrough" in c), None)
        img = re.search(r'<img[^>]+src="([^"]+)"', seg)
        out.append(dict(title=unent(name.group(2)).strip(), brand=unent(name.group(1)).strip(), sku=m.group(1).rstrip("/").rsplit("/", 1)[-1],
            current_price=f"{cur:g}" if cur else "", previous_price=f"{prev:g}" if (prev and cur and prev > cur) else "", retailer_discount_shown="",
            availability="", retailer_category="Offers > " + page_label.split("> ")[-1], product_url="https://www.aceuae.com" + unent(m.group(1)),
            image_url=unent(img.group(1)) if img else "", extraction_method="server-rendered product cards (HTML)", notes="retailer category = offers page only (cards carry no category)"))
    return out, ("" if out else "no product cards parsed")

def danube(b):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)<\/script>', b, re.S)
    if not m: return [], "no __NEXT_DATA__"
    nd = json.loads(m.group(1)); out = []
    for row in nd["props"]["pageProps"].get("productListArray") or []:
        for col in row.get("columns") or []:
            p = col.get("product") if isinstance(col, dict) else None
            if not p: continue
            fl = p.get("fields") or {}
            cur = num((p.get("selectedPrice") or {}).get("specialPrice")); was = num((p.get("defaultPrice") or {}).get("specialPrice"))
            img = (p.get("images") or [{}])[0].get("value", "")
            cats = " > ".join(x for x in [fl.get("categoryLevel1"), fl.get("categoryLevel2"), fl.get("categoryLevel3")] if x)
            url = "https://www.danubehome.com/ae/en/p/" + fl["url_key"] if fl.get("url_key") else ""
            out.append(dict(title=s(fl.get("name")), brand=s(fl.get("brand")), sku=s(p.get("sku")), current_price=f"{cur:g}" if cur else "",
                previous_price=f"{was:g}" if (was and cur and was > cur) else "", retailer_discount_shown=s(fl.get("discount_badge")),
                availability=("" if (p.get("selectedPrice") or {}).get("salableQty") in (None,) else ""), retailer_category=cats,
                product_url=url, image_url=("https:" + img) if img.startswith("//") else img, extraction_method="__NEXT_DATA__ productListArray",
                notes=("offer ends " + s(((p.get("selectedPrice") or {}).get("offerPeriod") or {}).get("endDate"))) if ((p.get("selectedPrice") or {}).get("offerPeriod")) else ""))
    return out, ("" if out else "no products in productListArray")

rows, stats = [], []
OFFLINE = "--offline" in sys.argv   # re-parse the pages saved by the live run (no network)
from common_cpd import RAW, safe
prev_stats = {x["url"]: x for x in json.load(open(ROOT / "data/page_stats.json"))} if OFFLINE else {}
for retailer, ptype, label, url in PAGES:
    if OFFLINE:
        p = RAW / DOM[retailer] / (safe(url) + ".html"); ps = prev_stats.get(url, {})
        st, b, fin = ps.get("status"), (p.read_text() if p.exists() else ""), ps.get("final_url", "")
    else:
        st, b, fin, ct = get(url, DOM[retailer], "category_page")
    ts = prev_stats.get(url, {}).get("at") if OFFLINE else now()
    rec = {"retailer": retailer, "page_type": ptype, "page_label": label, "url": url, "status": st, "final_url": fin, "bytes": len(b), "at": ts}
    items, note = [], ""
    if st == "robots": note = "not requested - robots.txt disallows"
    elif st != 200: note = f"HTTP {st}"
    else:
        try:
            if retailer == "Centrepoint": items, note = centrepoint(b)
            elif retailer == "Faces": items, note = sfcc_tiles(b, "faces")
            elif retailer == "Sun & Sand Sports": items, note = sfcc_tiles(b, "sss")
            elif retailer == "ACE": items, note = ace(b, label)
            elif retailer == "Danubehome": items, note = danube(b)
            elif retailer == "Lulu":
                items = []; note = "product grid not in server HTML (client-rendered; the site's /api/ is disallowed by robots.txt) - not collected"
        except Exception as e:
            note = "parse error: " + repr(e)[:200]
    for k, it in enumerate(items, 1):
        it.update(retailer=retailer, retailer_domain=DOM[retailer], page_type=ptype, page_label=label, page_url=url, position=k, collected_at=ts); rows.append(it)
    rec.update(products=len(items), with_previous_price=sum(1 for i in items if i["previous_price"]), note=note); stats.append(rec)
    print(json.dumps(rec, ensure_ascii=False), flush=True)
(ROOT / "data").mkdir(exist_ok=True)
with open(ROOT / "data/category_page_products.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=F); w.writeheader(); w.writerows(rows)
json.dump(stats, open(ROOT / "data/page_stats.json", "w"), indent=1, ensure_ascii=False)
print("DONE rows", len(rows))
