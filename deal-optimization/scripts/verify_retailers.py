"""Round 4 - independent re-check of candidate products on the ORIGINAL retailer page.
Rules: one plain GET per page, 5 s apart, no retries; domains that blocked or did not respond earlier today (morning access log) are
NOT requested again; a domain that blocks during this run is not requested again in this run. Blocks are recorded, never bypassed.
Separates verification failures (blocked / no response / no machine-readable price) from product problems
(price changed, page gone, redirected away, out of stock, different product).
Usage: verify_retailers.py UIDS_FILE OUT.csv     (UIDS_FILE: one uid per line)"""
import sys, csv, json, re, pathlib
from urllib.parse import urlparse
from common_do import get, jsonld, now, BLOCK, ROOT
sys.path.insert(0, str(ROOT / "scripts" / "centrepoint"))
from verify_centrepoint import displayed, state_of   # copied Centrepoint PDP parser (same logic as the feasibility test)
from identity import norm

U = {r["uid"]: r for r in csv.DictReader(open(ROOT / "data/universe.csv"))}
uids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
OUT = sys.argv[2]
done = {r["uid"] for r in csv.DictReader(open(OUT))} if pathlib.Path(OUT).exists() else set()
prev_rows = list(csv.DictReader(open(OUT))) if pathlib.Path(OUT).exists() else []

# domains blocked / unresponsive earlier today (morning aggregator research log + this folder's log)
blocked = {}
for lp in [pathlib.Path("/workspace/aggregator-research/evidence/access_log.jsonl"), ROOT / "evidence/access_log.jsonl"]:
    if not lp.exists(): continue
    for l in open(lp):
        x = json.loads(l)
        if x.get("platform") not in ("retailer_verify", "retailer_recheck"): continue
        dom = urlparse(x["url"]).netloc.lower().removeprefix("www.")
        if x.get("status") in (401, 403, 429, 503) or x.get("status") is None:
            blocked.setdefault(dom, f"{x.get('status')} at {x['ts']}")
for v in csv.DictReader(open("/workspace/aggregator-research/REAL_AGGREGATOR_DATA/dealoasis_verification_sample_2026-12-10.csv")):
    if (v.get("reviewed_result") or v["result"]) in ("blocked", "no_response"):
        blocked.setdefault(urlparse(v["retailer_product_url"]).netloc.lower().removeprefix("www."), v["result"] + " in morning verification at " + v["checked_at"])
F = ["uid","retailer","retailer_domain","title","product_url","listed_price","checked_at","http_status","final_url","result","result_class",
     "retailer_price","retailer_previous_price_shown","retailer_availability","page_title","title_token_overlap","page_brand","page_sku",
     "page_color","page_image","image_consistent","sale_end","notes"]
def f(x):
    try: return float(str(x).replace(",", ""))
    except: return None
def overlap(a, b):
    A = set(norm(a).split()) - {"for","the","and","with","in","of","men","women","s"}; B = set(norm(b).split())
    return round(len(A & B) / max(1, len(A)), 2)
def imgkey(u):
    u = (u or "").split("?")[0]
    return re.sub(r"\.(jpg|jpeg|png|webp)$", "", u.rsplit("/", 1)[-1].lower())

rows = prev_rows
for uid in uids:
    if uid in done: continue
    r = U[uid]; url = r["product_url"]; dom = r["retailer_domain"].removeprefix("www.")
    o = {k: "" for k in F}
    o.update(uid=uid, retailer=r["retailer"], retailer_domain=dom, title=r["title"][:120], product_url=url, listed_price=r["current_price"], checked_at=now())
    if not url.startswith("http"):
        o.update(result="invalid_url", result_class="product_problem"); rows.append(o); continue
    if dom in blocked:
        o.update(result="not_requested_domain_blocked_today", result_class="verification_failure", notes="domain blocked/unresponsive earlier today: " + blocked[dom])
        rows.append(o); continue
    st, b, final, ctype = get(url, "retailer_recheck", "round4_verify", timeout=25)
    o.update(http_status=st, final_url=final, checked_at=now())
    lp = f(r["current_price"])
    if st is None:
        o.update(result="no_response", result_class="verification_failure"); blocked[dom] = "no response in this run"
    elif st in (401, 403, 429, 503) or (st == 200 and BLOCK.search(b[:20000]) and "application/ld+json" not in b[:200000] and "__NEXT_DATA__" not in b):
        o.update(result="blocked", result_class="verification_failure"); blocked[dom] = f"{st} in this run"
    elif st in (404, 410):
        o.update(result="page_gone", result_class="product_problem")
    elif st != 200:
        o.update(result=f"http_{st}", result_class="verification_failure")
    else:
        ptitle = ""
        m = re.search(r"<title[^>]*>(.*?)</title>", b, re.S); ptitle = re.sub(r"\s+", " ", m.group(1)).strip()[:150] if m else ""
        prices, avail, brand, sku, color, image, prevshown, sale_end = [], "", "", "", "", "", "", ""
        if dom == "centrepointstores.com" and "__NEXT_DATA__" in b:
            disp = displayed(b)
            if disp["cur"] is not None: prices.append(disp["cur"])
            ptitle = disp["title"] or ptitle; color = disp["color"]
            lpp = f(r["previous_price_retailer_claimed"])
            if disp["prev"] is not None: prevshown = "yes" if (lpp is not None and abs(disp["prev"] - lpp) < 0.01) else f"different ({disp['prev']:g})"
            elif lpp: prevshown = "not shown on product page"
            dd = ((state_of(b) or {}).get("productPageReducerBL", {}) or {}).get("data", {}) or {}
            brand = (dd.get("brand") or {}).get("displayValue") or ""
            assets = [str(a.get("url", "")) for a in dd.get("assets") or []]
            image = assets[0] if assets else ""
            o["image_consistent"] = "yes" if imgkey(r["image_url"]) in [imgkey(a) for a in assets] else ("no" if assets else "unknown")
            for v in dd.get("variants") or []:
                if str(v.get("sku")) == r["sku"]:
                    pi = v.get("priceInfo") or {}
                    if pi.get("priceType") == "salePrice": sale_end = pi.get("activeEndDate") or ""
            for blk in jsonld(b):
                if isinstance(blk, dict) and blk.get("@type") == "Product":
                    off = blk.get("offers") if isinstance(blk.get("offers"), dict) else {}
                    avail = str(off.get("availability", "")).rsplit("/", 1)[-1]; sku = str(blk.get("sku", ""))
        else:
            A = {"avail": "", "brand": "", "sku": "", "color": "", "image": ""}
            def walk(x):
                if isinstance(x, dict):
                    t = x.get("@type")
                    if t == "Product" or (isinstance(t, list) and "Product" in t):
                        bb = x.get("brand"); A["brand"] = A["brand"] or ((bb.get("name") if isinstance(bb, dict) else bb) or "")
                        A["sku"] = A["sku"] or str(x.get("sku") or x.get("mpn") or x.get("productID") or "")
                        A["color"] = A["color"] or str(x.get("color") or "")
                        im = x.get("image"); im = im[0] if isinstance(im, list) and im else im
                        if isinstance(im, dict): im = im.get("url") or im.get("contentUrl")
                        A["image"] = A["image"] or (im or "")
                    if t in ("Offer", "AggregateOffer") or (isinstance(t, list) and "Offer" in t):
                        for k in ("price", "lowPrice"):
                            if f(x.get(k)): prices.append(f(x.get(k)))
                        A["avail"] = A["avail"] or str(x.get("availability", "")).rsplit("/", 1)[-1]
                    for v in x.values(): walk(v)
                elif isinstance(x, list):
                    for v in x: walk(v)
            for blk in jsonld(b): walk(blk)
            avail, brand, sku, color, image = A["avail"], A["brand"], A["sku"], A["color"], A["image"]
            for mm in re.finditer(r'<meta[^>]+(?:property|itemprop|name)="(?:product:price:amount|og:price:amount|price)"[^>]+content="([\d.,]+)"', b):
                if f(mm.group(1)): prices.append(f(mm.group(1)))
            if not image:
                mm = re.search(r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"', b); image = mm.group(1) if mm else ""
            if image:
                ik = imgkey(r["image_url"]); pk = imgkey(image)
                same_id = bool(r["model_code"]) and r["model_code"].lower().replace("-", "") in (image.lower().replace("-", "").replace("_", "") + r["image_url"].lower().replace("-", ""))
                o["image_consistent"] = "yes" if (ik and (ik == pk or ik in b)) else ("yes (same product id)" if same_id else "no")
            pp = f(r["previous_price_retailer_claimed"])
            if pp:
                pvs = {f"{pp:g}", f"{pp:.2f}", f"{pp:,.0f}", f"{pp:,.2f}"}
                prevshown = "yes" if any(re.search(r"(?<![\d.])" + re.escape(x) + r"(?![\d])", b) for x in pvs) else "not found in HTML"
        o.update(page_title=ptitle, title_token_overlap=overlap(r["title"], ptitle), page_brand=str(brand)[:40], page_sku=sku[:40], page_color=str(color)[:40],
                 page_image=image[:200], retailer_availability=avail, sale_end=sale_end, retailer_previous_price_shown=prevshown or o["retailer_previous_price_shown"])
        fu = urlparse(final or url)
        moved = fu.path.rstrip("/") != urlparse(url).path.rstrip("/") and (len(fu.path) < 12 or "/c/" in fu.path or "search" in fu.path)
        if moved:
            o.update(result="redirected_away_from_product", result_class="product_problem")
        elif not prices:
            o.update(result="no_machine_readable_price", result_class="verification_failure")
        else:
            match = [p for p in prices if lp is not None and abs(p - lp) <= max(0.5, lp * 0.005)]
            o["retailer_price"] = match[0] if match else prices[0]
            if len(set(prices)) > 1: o["notes"] += "page prices: " + ",".join(f"{p:g}" for p in sorted(set(prices)))[:120] + "; "
            if avail.lower() in ("outofstock", "soldout", "discontinued"):
                o.update(result="out_of_stock", result_class="product_problem")
            elif match:
                o.update(result="price_match", result_class="confirmed")
            else:
                o.update(result="price_changed_or_mismatch", result_class="product_problem")
            if o["title_token_overlap"] != "" and float(o["title_token_overlap"]) < 0.4 and dom != "amazon.ae":
                o["notes"] += "low title overlap with retailer page - possible different product; "
    rows.append(o)
    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=F); w.writeheader(); w.writerows(rows)
with open(OUT, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=F); w.writeheader(); w.writerows(rows)
from collections import Counter
print(Counter(x["result"] for x in rows)); print("blocked domains:", blocked)
