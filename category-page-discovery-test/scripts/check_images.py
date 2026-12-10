"""Stage A/B image check: does each record's image URL return an image? One HEAD (GET if HEAD is refused) per URL, 1 s apart, no retries.
Usage: check_images.py OUT.csv   (checks every universe record with a claimed previous price, i.e. every deal candidate)"""
import sys, csv, pathlib, requests, time, json
from urllib.parse import urlparse
from common_do import HEADERS, now, ROOT, LOG
U = [r for r in csv.DictReader(open(ROOT / "data/universe.csv")) if r["previous_price_retailer_claimed"] or r["source"] == "dealoasis"]
OUT = sys.argv[1]
done = {r["uid"]: r for r in csv.DictReader(open(OUT))} if pathlib.Path(OUT).exists() else {}
rows = list(done.values())
for r in U:
    if r["uid"] in done or not r.get("title"): continue
    u = r["image_url"]; o = {"uid": r["uid"], "image_url": u, "checked_at": now(), "status": "", "content_type": "", "image_ok": "", "image_host": urlparse(u).netloc, "note": ""}
    if not u.startswith("http"):
        o.update(image_ok="no", note="missing or invalid image URL"); rows.append(o); continue
    try:
        x = requests.head(u, headers=HEADERS, timeout=20, allow_redirects=True)
        if x.status_code in (403, 405) or not x.headers.get("content-type"):
            x = requests.get(u, headers=HEADERS, timeout=20, stream=True); x.close(); o["note"] = "GET (HEAD refused)"
        o.update(status=x.status_code, content_type=x.headers.get("content-type", ""))
        o["image_ok"] = "yes" if x.status_code == 200 and x.headers.get("content-type", "").startswith("image") else ("blocked" if x.status_code in (401, 403, 429) else "no")
    except Exception as e:
        o.update(image_ok="unknown", note=repr(e)[:120])
    with open(LOG, "a") as fh: fh.write(json.dumps({"ts": o["checked_at"], "platform": "image_check", "url": u, "status": o["status"], "content_type": o["content_type"]}) + "\n")
    rows.append(o); time.sleep(1)
with open(OUT, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import Counter
print(len(rows), Counter(r["image_ok"] for r in rows))
