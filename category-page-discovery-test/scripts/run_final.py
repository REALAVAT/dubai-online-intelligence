"""Final run (offline). Same pipeline.py and FINAL_CONFIG.json as deal-optimization (copied unchanged), on the combined universe
(existing 582 records + new category-page records) with the existing checks + today's real checks of the new records.
Run 1 (main): new records use the retailer's category (mapped) as initial classification.
Run 2 (sensitivity): new records use our keyword classifier instead. Thresholds identical in both."""
import csv, pathlib, shutil, subprocess, sys, json
ROOT = pathlib.Path(__file__).resolve().parent.parent; REPO = ROOT.parent
CFG = REPO / "deal-optimization/configs/FINAL_CONFIG.json"
def rd(p): return list(csv.DictReader(open(p)))
def wr(p, rows):
    keys = list(dict.fromkeys(k for x in rows for k in x.keys()))
    with open(p, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(rows)
img = rd(REPO / "deal-optimization/data/image_checks.csv") + rd(ROOT / "data/new_image_checks.csv")
rc = rd(REPO / "deal-optimization/data/retailer_checks.csv") + rd(ROOT / "data/new_retailer_checks.csv")
wr(ROOT / "data/image_checks.csv", img); wr(ROOT / "data/retailer_checks.csv", rc)
subprocess.run([sys.executable, str(ROOT / "scripts/pipeline.py"), str(CFG), str(ROOT / "results/combined_retailer_category")], check=True)
# sensitivity copy with keyword categories for new records
V = ROOT / "results/_variant_keyword_category"; (V / "scripts").mkdir(parents=True, exist_ok=True); (V / "data").mkdir(exist_ok=True)
for fn in ("pipeline.py", "identity.py"): shutil.copy(ROOT / "scripts" / fn, V / "scripts" / fn)
new = {r["uid"]: r for r in rd(ROOT / "data/new_records.csv")}
U = rd(ROOT / "data/universe.csv")
for r in U:
    if r["uid"] in new: r["category"] = new[r["uid"]]["keyword_category"]
wr(V / "data/universe.csv", U); wr(V / "data/image_checks.csv", img); wr(V / "data/retailer_checks.csv", rc)
subprocess.run([sys.executable, str(V / "scripts/pipeline.py"), str(CFG), str(ROOT / "results/combined_keyword_category")], check=True)
print("FINAL RUNS DONE")
