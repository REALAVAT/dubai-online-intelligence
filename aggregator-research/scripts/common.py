"""Shared helpers for the aggregator research. No evasion: plain requests, one identity, polite delays, no retries of blocked URLs."""
import datetime, json, re, time, pathlib, hashlib
import requests

ROOT = pathlib.Path(__file__).resolve().parent.parent
DUBAI = datetime.timezone(datetime.timedelta(hours=4))
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
HEADERS = {"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-US,en;q=0.9"}
DELAY = 5  # seconds between requests
RAW = ROOT / "evidence" / "raw"
LOG = ROOT / "evidence" / "access_log.jsonl"

def now():
    return datetime.datetime.now(DUBAI).isoformat(timespec="seconds")

def safe(url):
    s = re.sub(r"[^A-Za-z0-9]+", "_", url.split("://", 1)[-1])[:120]
    return s + "_" + hashlib.md5(url.encode()).hexdigest()[:6]

def get(url, platform, purpose, timeout=30, save=True, delay=DELAY, headers=None):
    t = now()
    try:
        r = requests.get(url, headers=headers or HEADERS, timeout=timeout, allow_redirects=True)
        status, body, err, final = r.status_code, r.text, "", r.url
    except Exception as e:
        status, body, err, final = None, "", repr(e)[:300], ""
    path = ""
    if save and body:
        d = RAW / platform; d.mkdir(parents=True, exist_ok=True)
        p = d / (safe(url) + ".html"); p.write_text(body); path = str(p.relative_to(ROOT))
    rec = {"ts": t, "platform": platform, "purpose": purpose, "url": url, "final_url": final, "status": status, "bytes": len(body), "error": err, "saved": path}
    with open(LOG, "a") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps(rec, ensure_ascii=False)[:260])
    time.sleep(delay)
    return status, body, final

def jsonld(html):
    out = []
    for m in re.finditer(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)<\/script>', html, re.S | re.I):
        try: out.append(json.loads(m.group(1).strip()))
        except Exception: pass
    return out

def text(html):
    from bs4 import BeautifulSoup
    s = BeautifulSoup(html, "html.parser")
    for x in s(["script", "style", "noscript"]): x.decompose()
    return re.sub(r"\s+", " ", s.get_text(" ")).strip()


# ---- retailer price helpers (shared by verify_against_retailers.py and daily_workflow.py) ----
def prices_from(html):
    out = []
    def walk(o):
        if isinstance(o, dict):
            t = o.get("@type")
            if t in ("Offer", "AggregateOffer") or (isinstance(t, list) and "Offer" in t):
                for k in ("price", "lowPrice"):
                    if o.get(k) not in (None, ""): out.append(("jsonld_" + k, str(o[k]), o.get("availability", "")))
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    for b in jsonld(html): walk(b)
    for m in re.finditer(r'<meta[^>]+(?:property|itemprop|name)="(?:product:price:amount|og:price:amount|price)"[^>]+content="([\d.,]+)"', html):
        out.append(("meta_price", m.group(1).replace(",", ""), ""))
    return out

BLOCK = re.compile(r"Access Denied|Just a moment|cf-chl|Attention Required|captcha|Security Checkpoint|Pardon Our Interruption", re.I)
