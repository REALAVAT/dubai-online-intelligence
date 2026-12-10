"""Shared helpers for deal-optimization. Same access rules as aggregator-research/scripts/common.py:
plain GET, one identity, polite delay, no retries, a block is recorded and never bypassed."""
import datetime, json, re, time, pathlib, hashlib, sys
import requests
ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = ROOT.parent
DUBAI = datetime.timezone(datetime.timedelta(hours=4))
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
HEADERS = {"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-US,en;q=0.9"}
RAW = ROOT / "evidence" / "raw"
LOG = ROOT / "evidence" / "access_log.jsonl"
BLOCK = re.compile(r"Access Denied|Just a moment|cf-chl|Attention Required|captcha|Security Checkpoint|Pardon Our Interruption", re.I)

def now():
    return datetime.datetime.now(DUBAI).isoformat(timespec="seconds")

def safe(url):
    s = re.sub(r"[^A-Za-z0-9]+", "_", url.split("://", 1)[-1])[:100]
    return s + "_" + hashlib.md5(url.encode()).hexdigest()[:6]

def get(url, platform, purpose, timeout=30, save=True, delay=5, method="GET"):
    t = now()
    try:
        if method == "HEAD":
            r = requests.head(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
            status, body, final, ctype = r.status_code, "", r.url, r.headers.get("content-type", "")
        else:
            r = requests.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
            status, body, final, ctype = r.status_code, r.text, r.url, r.headers.get("content-type", "")
        err = ""
    except Exception as e:
        status, body, err, final, ctype = None, "", repr(e)[:300], "", ""
    path = ""
    if save and body:
        d = RAW / platform; d.mkdir(parents=True, exist_ok=True)
        p = d / (safe(url) + ".html"); p.write_text(body); path = str(p.relative_to(ROOT))
    rec = {"ts": t, "platform": platform, "purpose": purpose, "method": method, "url": url, "final_url": final, "status": status,
           "content_type": ctype, "bytes": len(body), "error": err, "saved": path}
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps(rec, ensure_ascii=False)[:220], flush=True)
    time.sleep(delay)
    return status, body, final, ctype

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
