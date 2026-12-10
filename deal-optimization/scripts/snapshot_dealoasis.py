"""Fresh DealOasis snapshot (afternoon of 2026-12-10). robots.txt allows /deal/ for all agents; one GET per page, 5 s apart, no retries.
Collects the newest N deals in the sitemap plus every deal of the morning dataset that is no longer among them,
so the snapshot shows (a) new deals and (b) whether morning deals are still published (sitemap presence, HTTP status, votes).
Field parsing is identical to aggregator-research/scripts/collect_dealoasis.py. The morning raw CSV is only read, never written.
Usage: snapshot_dealoasis.py N OUTCSV [OFFSET]   (OFFSET>0: collect sitemap positions OFFSET..OFFSET+N-1, older deals, no morning extras)"""
import sys, re, csv, html as H
from urllib.parse import urlparse
from common_do import get, jsonld, text, now, REPO
N = int(sys.argv[1]); OUT = sys.argv[2]; OFF = int(sys.argv[3]) if len(sys.argv) > 3 else 0
MORNING = REPO / "aggregator-research/REAL_AGGREGATOR_DATA/dealoasis_deals_2026-12-10.csv"
FIELDS = ["platform","record_id","title","brand","model","variant","current_price","previous_price","discount_pct_displayed","currency",
          "retailer","retailer_domain","retailer_product_url","aggregator_url","category","image_url","availability_jsonld",
          "posted_date_displayed","sitemap_lastmod_utc","community_votes","no_deal_votes","in_morning_dataset","in_sitemap_now",
          "collected_at","source_url","http_status","notes"]
st, sm, _, _ = get("https://dealoasis.me/sitemap.xml", "dealoasis", "snapshot_sitemap")
pairs = re.findall(r"<loc>(https://dealoasis.me/deal/[^<]+)</loc>\s*(?:<lastmod>([^<]*)</lastmod>)?", sm)
pairs.sort(key=lambda x: x[1] or "", reverse=True)
insm = {u: lm for u, lm in pairs}
morning = [r["aggregator_url"] for r in csv.DictReader(open(MORNING))]
todo = [u for u, _ in pairs[OFF:OFF + N]]
if OFF == 0: todo += [u for u in morning if u not in todo]
rows = []
for url in todo:
    st, b, final, _ = get(url, "dealoasis", "snapshot_deal")
    r = {k: "" for k in FIELDS}
    r.update(platform="dealoasis", record_id=url.rsplit("/",1)[-1], aggregator_url=url, source_url=url, sitemap_lastmod_utc=insm.get(url, ""),
             collected_at=now(), http_status=st, in_morning_dataset="yes" if url in morning else "no", in_sitemap_now="yes" if url in insm else "no")
    if st != 200 or not b:
        r["notes"] = "page not loaded"; rows.append(r); continue
    prod = next((x for x in jsonld(b) if isinstance(x, dict) and x.get("@type") == "Product"), None)
    t = text(b)
    m = re.search(r"<title>(.*?)</title>", b, re.S)
    title_tag = H.unescape(m.group(1)).strip() if m else ""
    jl_price = None
    if prod:
        r["title"] = prod.get("name","")
        br = prod.get("brand"); r["brand"] = (br.get("name","") if isinstance(br, dict) else (br or ""))
        r["category"] = prod.get("category","")
        img = prod.get("image",""); r["image_url"] = img[0] if isinstance(img, list) and img else img
        off = prod.get("offers") or {}
        r["retailer_product_url"] = off.get("url","")
        r["availability_jsonld"] = (off.get("availability","") or "").rsplit("/",1)[-1]
        r["currency"] = off.get("priceCurrency","")
        jl_price = off.get("lowPrice") or off.get("price")
    else:
        r["notes"] += "no Product JSON-LD; "
    mt = re.search(r"AED ([\d,]+(?:\.\d+)?)(?: AED ([\d,]+(?:\.\d+)?))?(?: -(\d+)% off)?", t[t.find("← Back"):] if "← Back" in t else t)
    if mt:
        r["current_price"] = mt.group(1).replace(",",""); r["previous_price"] = (mt.group(2) or "").replace(",","")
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
    mn = re.search(r"No Deal (\d+) vote", t); r["no_deal_votes"] = mn.group(1) if mn else ""
    if re.search(r"\b(expired|deal ended|no longer available|sold out)\b", t, re.I): r["notes"] += "expiry wording on page; "
    rows.append(r)
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
print("rows", len(rows))
