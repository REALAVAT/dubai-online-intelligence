"""Pre-screen (offline): which NEW records could reach GOOD at all under the unchanged pipeline if their retailer page confirmed
price, stock and image? Simulates a best-case retailer check for new records only, in a scratch copy (prescreen/). Only these
candidates are then really verified on the retailer page - verifying every listing would mean hundreds of extra requests.
The simulated checks are never used for the reported results."""
import csv, pathlib, shutil, subprocess, sys, json
ROOT = pathlib.Path(__file__).resolve().parent.parent; REPO = ROOT.parent
PS = ROOT / "prescreen"; (PS / "scripts").mkdir(parents=True, exist_ok=True); (PS / "data").mkdir(exist_ok=True)
for fn in ("pipeline.py", "identity.py"): shutil.copy(ROOT / "scripts" / fn, PS / "scripts" / fn)
shutil.copy(ROOT / "data/universe.csv", PS / "data/universe.csv")
new = list(csv.DictReader(open(ROOT / "data/new_records.csv")))
img = list(csv.DictReader(open(REPO / "deal-optimization/data/image_checks.csv")))
rc = list(csv.DictReader(open(REPO / "deal-optimization/data/retailer_checks.csv")))
for r in new:
    if not r["previous_price_retailer_claimed"]: continue
    img.append({"uid": r["uid"], "image_url": r["image_url"], "checked_at": "simulated", "status": "200", "content_type": "image/jpeg", "image_ok": "yes", "image_host": "", "note": "SIMULATED"})
    rc.append({"uid": r["uid"], "retailer": r["retailer"], "retailer_domain": r["retailer_domain"], "title": r["title"], "product_url": r["product_url"], "listed_price": r["current_price"],
               "checked_at": "2026-12-10T18:00:00+04:00", "http_status": "200", "result": "price_match", "result_class": "confirmed", "retailer_price": r["current_price"],
               "retailer_availability": "InStock", "title_token_overlap": "1.0", "page_brand": r["brand"], "image_consistent": "yes", "notes": "SIMULATED best case"})
for name, rows in (("image_checks.csv", img), ("retailer_checks.csv", rc)):
    keys = list(dict.fromkeys(k for x in rows for k in x.keys()))
    with open(PS / "data" / name, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(rows)
subprocess.run([sys.executable, str(PS / "scripts/pipeline.py"), str(REPO / "deal-optimization/configs/FINAL_CONFIG.json"), str(PS / "out")], check=True, capture_output=True)
S = list(csv.DictReader(open(PS / "out/scored.csv")))
newids = {r["uid"] for r in new}
cand = [r for r in S if r["uid"] in newids and r["classification"] in ("TOP DEAL", "GOOD DEAL")]
near = [r for r in S if r["uid"] in newids and r["classification"] == "REVIEW" and float(r["deal_score"]) >= 70]
open(ROOT / "data/verify_candidates.txt", "w").write("\n".join(r["uid"] for r in cand + near) + "\n")
from collections import Counter
print("best-case GOOD/TOP among new:", len(cand), Counter(r["retailer"] for r in cand), Counter(r["category"] for r in cand))
print("near-miss REVIEW deal>=70:", len(near))
