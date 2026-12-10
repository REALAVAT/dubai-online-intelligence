"""Shared helpers for the UAE extraction feasibility test. No evasion: plain requests / normal Playwright."""
import datetime, json, os, re, time, hashlib, pathlib
import requests

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent / "data" / "centrepoint"  # copy of feasibility common.py; output redirected so feasibility raw runs are never overwritten
DUBAI = datetime.timezone(datetime.timedelta(hours=4))
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
HEADERS = {"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-US,en;q=0.9"}
DELAY = 4  # seconds between requests

def now():
    return datetime.datetime.now(DUBAI).isoformat(timespec="seconds")

def day_dir(day):
    d = ROOT / "runs" / day
    d.mkdir(parents=True, exist_ok=True)
    return d

def log(day, source, event, **kw):
    rec = {"ts": now(), "source": source, "event": event, **kw}
    with open(day_dir(day) / "access_log.jsonl", "a") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps(rec, ensure_ascii=False)[:300])

def get(url, day, source, timeout=30, save_as=None):
    t = now()
    try:
        r = requests.get(url, headers=HEADERS, timeout=timeout)
        status, body, err = r.status_code, r.text, ""
    except Exception as e:
        status, body, err = None, "", repr(e)[:300]
    log(day, source, "http_get", url=url, status=status, bytes=len(body), error=err, at=t)
    if save_as and body:
        p = day_dir(day) / "raw" / source
        p.mkdir(parents=True, exist_ok=True)
        (p / save_as).write_text(body)
    time.sleep(DELAY)
    return status, body, err

def jsonld_blocks(html):
    out = []
    for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)<\/script>', html, re.S | re.I):
        try:
            out.append(json.loads(m.group(1).strip()))
        except Exception:
            pass
    return out

FIELDS = ["source","title","brand","model","sku","variant","current_price","previous_price","currency","availability","seller","product_url","image_url","collected_at","listing_page","method"]
