"""Round 6 stability test: perturb each Deal Score weight of the chosen config by +/-5 points and each GOOD threshold by +/-2,
re-run the pipeline, and measure how much the shortlist changes (Jaccard overlap with the chosen shortlist).
Usage: sensitivity.py CONFIG.json"""
import json, sys, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
base = json.load(open(sys.argv[1])); out = ROOT / "results/R6_sensitivity"; out.mkdir(parents=True, exist_ok=True)
def run(cfg, tag):
    p = out / f"{tag}.json"; json.dump(cfg, open(p, "w"), indent=1)
    subprocess.run([sys.executable, str(ROOT / "scripts/pipeline.py"), str(p), str(out / tag)], capture_output=True, cwd=ROOT / "scripts", check=True)
    e = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/evaluate.py"), str(out / tag)], capture_output=True, text=True, cwd=ROOT / "scripts", check=True).stdout)
    return set(json.load(open(out / tag / "metrics.json"))["shortlist"]), e
ref, e0 = run(base, "base")
res = [{"variant": "base", "size": len(ref), "jaccard_vs_base": 1.0, "precision": e0["shortlist_precision"], "fp_pct": e0["shortlist_false_positive_pct"]}]
for k in base["scoring"]["deal_weights"]:
    for dlt in (-5, 5):
        c = json.loads(json.dumps(base)); c["scoring"]["deal_weights"][k] = max(0, c["scoring"]["deal_weights"][k] + dlt); c["name"] = f"{k}{dlt:+d}"
        s, e = run(c, c["name"])
        res.append({"variant": c["name"], "size": len(s), "jaccard_vs_base": round(len(s & ref) / max(1, len(s | ref)), 2), "precision": e["shortlist_precision"], "fp_pct": e["shortlist_false_positive_pct"]})
for dlt in (-2, 2):
    c = json.loads(json.dumps(base)); c["thresholds"]["good"][0] += dlt; c["name"] = f"good_deal_threshold{dlt:+d}"
    s, e = run(c, c["name"])
    res.append({"variant": c["name"], "size": len(s), "jaccard_vs_base": round(len(s & ref) / max(1, len(s | ref)), 2), "precision": e["shortlist_precision"], "fp_pct": e["shortlist_false_positive_pct"]})
json.dump(res, open(out / "summary.json", "w"), indent=1)
for r in res: print(r)
