"""Shared helpers for the category-page discovery test. Same access rules as deal-optimization/scripts/common_do.py:
plain GET, one identity, polite delay (5 s), no retries, robots.txt checked before every page, a block is recorded and never bypassed."""
import datetime, json, re, time, pathlib, hashlib, urllib.robotparser
import requests
from urllib.parse import urlparse
ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = ROOT.parent
DUBAI = datetime.timezone(datetime.timedelta(hours=4))
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
HEADERS = {"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en-US,en;q=0.9"}
RAW = ROOT / "evidence" / "raw"          # raw HTML: private repo only
LOG = ROOT / "evidence" / "access_log.jsonl"
BLOCK = re.compile(r"Access Denied|Just a moment|cf-chl|Attention Required|captcha|Security Checkpoint|Pardon Our Interruption", re.I)
_robots = {}

def now():
    return datetime.datetime.now(DUBAI).isoformat(timespec="seconds")

def safe(url):
    s = re.sub(r"[^A-Za-z0-9]+", "_", url.split("://", 1)[-1])[:100]
    return s + "_" + hashlib.md5(url.encode()).hexdigest()[:6]

def log(rec):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps(rec, ensure_ascii=False)[:240], flush=True)



# ---- wildcard-aware robots.txt check (Google/RFC 9309 style: '*' and '$', longest match wins, Allow wins ties) ----
# urllib.robotparser does not understand '*' inside paths, so every rule from all 'User-agent: *' groups is applied here.
def _rules_for_star(body):
    rules, agents, in_rules = [], [], False
    for raw in body.splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line: continue
        k, v = [x.strip() for x in line.split(":", 1)]; k = k.lower()
        if k == "user-agent":
            if in_rules: agents, in_rules = [], False
            agents.append(v)
        elif k in ("allow", "disallow"):
            in_rules = True
            if "*" in agents and v: rules.append((k, v))
    return rules
def _match(rule, path):
    pat = re.escape(rule).replace(r"\*", ".*")
    if pat.endswith(r"\$"): pat = pat[:-2] + "$"
    return re.match(pat, path) is not None
def robots_ok(url):
    u = urlparse(url); base = u.scheme + "://" + u.netloc
    if base not in _robots:
        try:
            r = requests.get(base + "/robots.txt", headers=HEADERS, timeout=20)
            body = r.text if r.status_code == 200 else ""; _robots[base] = (_rules_for_star(body), r.status_code)
            log({"ts": now(), "platform": u.netloc, "purpose": "robots", "url": base + "/robots.txt", "status": r.status_code, "bytes": len(r.text)})
        except Exception as e:
            _robots[base] = ([], None); log({"ts": now(), "platform": u.netloc, "purpose": "robots", "url": base + "/robots.txt", "status": None, "error": repr(e)[:200]})
        time.sleep(2)
    rules, st = _robots[base]
    path = u.path + ("?" + u.query if u.query else "")
    best = None
    for k, v in rules:
        if _match(v, path) and (best is None or len(v) > len(best[1]) or (len(v) == len(best[1]) and k == "allow")): best = (k, v)
    return (best is None or best[0] == "allow"), st

def get(url, platform, purpose, timeout=30, save=True, delay=5):
    ok, rst = robots_ok(url)
    if not ok:
        log({"ts": now(), "platform": platform, "purpose": purpose, "url": url, "status": "not_requested_robots_disallow", "robots_status": rst})
        return "robots", "", "", ""
    t = now()
    try:
        r = requests.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
        status, body, final, ctype, err = r.status_code, r.text, r.url, r.headers.get("content-type", ""), ""
    except Exception as e:
        status, body, err, final, ctype = None, "", repr(e)[:300], "", ""
    path = ""
    if save and body:
        d = RAW / platform; d.mkdir(parents=True, exist_ok=True)
        p = d / (safe(url) + ".html"); p.write_text(body); path = str(p.relative_to(ROOT))
    blocked = bool(status in (401, 403, 429, 503) or (status == 200 and BLOCK.search(body[:20000]) and "application/ld+json" not in body[:300000] and "__NEXT_DATA__" not in body))
    log({"ts": t, "platform": platform, "purpose": purpose, "method": "GET", "url": url, "final_url": final, "status": status, "blocked": blocked,
         "content_type": ctype, "bytes": len(body), "error": err, "saved": path})
    time.sleep(delay)
    return status, body, final, ctype

def jsonld(html):
    out = []
    for m in re.finditer(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)<\/script>', html, re.S | re.I):
        try: out.append(json.loads(m.group(1).strip()))
        except Exception: pass
    return out
