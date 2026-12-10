#!/usr/bin/env python3
"""Polite, bounded scan of DealOasis deal pages beyond the 330 already used, to see whether DealOasis lists
perfume deals from retailers other than Centrepoint. Only /deal/ pages (robots.txt: Allow /deal/). One GET per page,
5 s apart, no retries, plain requests, no raw HTML saved (only extracted fields). Usage: dealoasis_perfume_scan.py START END
(START/END are positions in the sitemap sorted newest-first; the existing dataset covers positions 1-330)."""
import sys, re, csv, json, time, html as H, datetime, os, requests
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "data")
START, END = int(sys.argv[1]), int(sys.argv[2])
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
D = datetime.timezone(datetime.timedelta(hours=4))
now = lambda: datetime.datetime.now(D).isoformat(timespec="seconds")
log = open(os.path.join(DATA, "dealoasis_scan_access_log.jsonl"), "a")
def get(url):
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=30); st, b = r.status_code, r.text
    except Exception as e:
        st, b = None, ""
    log.write(json.dumps({"ts": now(), "url": url, "status": st, "bytes": len(b)}) + "\n"); log.flush(); time.sleep(5); return st, b
st, robots = get("https://dealoasis.me/robots.txt")
open(os.path.join(DATA, "dealoasis_robots_2026-12-10.txt"), "w").write(robots)
assert st == 200 and re.search(r"Allow:\s*/deal/", robots) and not re.search(r"Disallow:\s*/deal", robots), "robots.txt does not allow /deal/"
st, sm = get("https://dealoasis.me/sitemap.xml")
pairs = re.findall(r"<loc>(https://dealoasis.me/deal/[^<]+)</loc>\s*(?:<lastmod>([^<]*)</lastmod>)?", sm)
pairs.sort(key=lambda x: x[1] or "", reverse=True)
out = os.path.join(DATA, "dealoasis_extra_scan.csv")
F = ["sitemap_pos", "lastmod_utc", "aggregator_url", "http_status", "title", "brand", "do_category", "retailer", "current_price", "retailer_product_url", "collected_at"]
rows = []
for i, (url, lm) in enumerate(pairs, 1):
    if i < START or i > END: continue
    st, b = get(url)
    r = dict.fromkeys(F, ""); r.update(sitemap_pos=i, lastmod_utc=lm, aggregator_url=url, http_status=st, collected_at=now())
    if st == 200:
        for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', b, re.S):
            try: j = json.loads(m.group(1))
            except Exception: continue
            for p in (j if isinstance(j, list) else [j]):
                if isinstance(p, dict) and p.get("@type") == "Product":
                    br = p.get("brand"); off = p.get("offers") or {}
                    r.update(title=p.get("name", ""), brand=br.get("name", "") if isinstance(br, dict) else (br or ""), do_category=p.get("category", ""),
                             retailer_product_url=off.get("url", ""), current_price=off.get("lowPrice") or off.get("price") or "")
        t = re.search(r"<title>(.*?)</title>", b, re.S)
        if t:
            ma = re.search(r" at ([^|]+?)(?: \||$)", H.unescape(t.group(1)))
            if ma: r["retailer"] = ma.group(1).strip()
    rows.append(r)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=F); w.writeheader(); w.writerows(rows)
print("done", len(rows))
