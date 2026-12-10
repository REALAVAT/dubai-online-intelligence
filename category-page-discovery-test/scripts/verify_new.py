"""Real retailer-page verification for the new records (same verify_retailers.py logic, unchanged), plus image checks.
Targets = every new record that could reach GOOD in the pre-screen + near misses, plus a fixed random sample of 4 discounted
records per non-Centrepoint retailer (to measure how reliable each new listing source is). robots.txt is checked for every PDP."""
import csv, random, subprocess, sys, json, time, pathlib, requests
from urllib.parse import urlparse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common_cpd import robots_ok, ROOT, now, log
from common_do import HEADERS
new = {r["uid"]: r for r in csv.DictReader(open(ROOT / "data/new_records.csv"))}
uni = {r["uid"] for r in csv.DictReader(open(ROOT / "data/universe.csv"))}
cand = [l.strip() for l in open(ROOT / "data/verify_candidates.txt") if l.strip()]
random.seed(42); sample = []
for ret in ("Faces", "ACE", "Danubehome", "Sun & Sand Sports"):
    pool = sorted(u for u, r in new.items() if r["retailer"] == ret and r["previous_price_retailer_claimed"] and u in uni and u not in cand and "already in current universe" not in r["notes"])
    sample += random.sample(pool, min(4, len(pool)))
targets, skipped = [], []
for u in cand + sample:
    ok, _ = robots_ok(new[u]["product_url"])
    (targets if ok else skipped).append(u)
open(ROOT / "data/verify_targets.txt", "w").write("\n".join(targets) + "\n")
json.dump({"candidates": cand, "reliability_sample": sample, "robots_disallowed": skipped}, open(ROOT / "data/verify_targets.json", "w"), indent=1)
print("targets", len(targets), "robots-disallowed", skipped, flush=True)
# image checks (same rule as deal-optimization/scripts/check_images.py: HEAD, GET if HEAD refused, 1 s apart, no retries)
rows = []
for u in targets:
    url = new[u]["image_url"]; o = {"uid": u, "image_url": url, "checked_at": now(), "status": "", "content_type": "", "image_ok": "", "image_host": urlparse(url).netloc, "note": ""}
    if not url.startswith("http"): o.update(image_ok="no", note="missing or invalid image URL"); rows.append(o); continue
    try:
        x = requests.head(url, headers=HEADERS, timeout=20, allow_redirects=True)
        if x.status_code in (403, 405) or not x.headers.get("content-type"):
            x = requests.get(url, headers=HEADERS, timeout=20, stream=True); x.close(); o["note"] = "GET (HEAD refused)"
        o.update(status=x.status_code, content_type=x.headers.get("content-type", ""))
        o["image_ok"] = "yes" if x.status_code == 200 and x.headers.get("content-type", "").startswith("image") else ("blocked" if x.status_code in (401, 403, 429) else "no")
    except Exception as e: o.update(image_ok="unknown", note=repr(e)[:120])
    log({"ts": o["checked_at"], "platform": "image_check", "url": url, "status": o["status"], "content_type": o["content_type"]})
    rows.append(o); time.sleep(1)
with open(ROOT / "data/new_image_checks.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("images", json.dumps({k: sum(1 for r in rows if r["image_ok"] == k) for k in ("yes", "no", "blocked", "unknown")}), flush=True)
subprocess.run([sys.executable, str(ROOT / "scripts/verify_retailers.py"), str(ROOT / "data/verify_targets.txt"), str(ROOT / "data/new_retailer_checks.csv")], check=True)
print("VERIFY DONE", flush=True)
