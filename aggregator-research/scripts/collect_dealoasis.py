"""Collect the newest N DealOasis deal pages listed in its public sitemap (robots.txt allows /deal/ for all agents;
terms contain no automated-collection clause). One GET per page, 5 s apart, no retries. Usage: collect_dealoasis.py N OUTCSV"""
import sys, re, csv, json, html as H
from urllib.parse import urlparse
from common import get, jsonld, text, now, RAW

N = int(sys.argv[1]); OUT = sys.argv[2]
FIELDS = ["platform","record_id","title","brand","model","variant","current_price","previous_price","discount_pct_displayed","currency",
          "retailer","retailer_domain","retailer_product_url","aggregator_url","category","image_url","availability_jsonld",
          "posted_date_displayed","sitemap_lastmod_utc","community_votes","collected_at","source_url","http_status","notes"]

st, sm, _ = get("https://dealoasis.me/sitemap.xml", "dealoasis", "collect_sitemap")
pairs = re.findall(r"<loc>(https://dealoasis.me/deal/[^<]+)</loc>\s*(?:<lastmod>([^<]*)</lastmod>)?", sm)
pairs.sort(key=lambda x: x[1] or "", reverse=True)
rows = []
for url, lastmod in pairs[:N]:
    st, b, final = get(url, "dealoasis", "collect_deal")
    r = {k: "" for k in FIELDS}
    r.update(platform="dealoasis", record_id=url.rsplit("/",1)[-1], aggregator_url=url, source_url=url, sitemap_lastmod_utc=lastmod,
             collected_at=now(), http_status=st, currency="")
    if st != 200 or not b:
        r["notes"] = "page not loaded"; rows.append(r); continue
    prod = next((x for x in jsonld(b) if isinstance(x, dict) and x.get("@type") == "Product"), None)
    t = text(b)
    m = re.search(r"<title>(.*?)</title>", b, re.S)
    title_tag = H.unescape(m.group(1)).strip() if m else ""
    if prod:
        r["title"] = prod.get("name","")
        br = prod.get("brand")
        r["brand"] = (br.get("name","") if isinstance(br, dict) else (br or ""))
        r["category"] = prod.get("category","")
        img = prod.get("image",""); r["image_url"] = img[0] if isinstance(img, list) and img else img
        off = prod.get("offers") or {}
        r["retailer_product_url"] = off.get("url","")
        r["availability_jsonld"] = (off.get("availability","") or "").rsplit("/",1)[-1]
        r["currency"] = off.get("priceCurrency","")
        lp = off.get("lowPrice") or off.get("price")
        jl_price = lp
    else:
        jl_price = None
        r["notes"] += "no Product JSON-LD; "
    # visible price block, e.g. "AED 419 AED 599 -30% off <title>"
    mt = re.search(r"AED ([\d,]+(?:\.\d+)?)(?: AED ([\d,]+(?:\.\d+)?))?(?: -(\d+)% off)?", t[t.find("← Back"):] if "← Back" in t else t)
    if mt:
        r["current_price"] = mt.group(1).replace(",","")
        r["previous_price"] = (mt.group(2) or "").replace(",","")
        r["discount_pct_displayed"] = mt.group(3) or ""
        if not r["currency"]: r["currency"] = "AED"
    if jl_price and r["current_price"] and float(jl_price) != float(r["current_price"]):
        r["notes"] += f"JSON-LD lowPrice {jl_price} differs from visible price; "
    if not r["current_price"] and jl_price and float(jl_price) > 0:
        r["current_price"] = str(jl_price); r["notes"] += "price from JSON-LD only; "
    ma = re.search(r": AED [\d,.]+ at (.+?)(?: \||$)", title_tag) or re.search(r" at ([^|]+?)(?: \||$)", title_tag)
    if ma: r["retailer"] = ma.group(1).strip()
    if r["retailer_product_url"]: r["retailer_domain"] = urlparse(r["retailer_product_url"]).netloc.lower().removeprefix("www.")
    md = re.search(r"schedule (\d{1,2} \w+ \d{4})", t); r["posted_date_displayed"] = md.group(1) if md else ""
    mv = re.search(r"Deal (\d+)°", t); r["community_votes"] = mv.group(1) if mv else ""
    rows.append(r)
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
print("rows", len(rows))
