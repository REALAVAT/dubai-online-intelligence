"""Run a list of configs through pipeline.py and evaluate.py and store a comparison table.
Usage: run_rounds.py ROUND_LABEL CONFIG.json [CONFIG.json ...]  -> results/<ROUND_LABEL>/<config-name>/ + results/<ROUND_LABEL>/summary.json"""
import sys, json, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
lab = sys.argv[1]; out = ROOT / "results" / lab; out.mkdir(parents=True, exist_ok=True)
summ = []
for c in sys.argv[2:]:
    name = json.load(open(c))["name"]
    d = out / name
    p = subprocess.run([sys.executable, str(ROOT / "scripts/pipeline.py"), c, str(d)], capture_output=True, text=True, cwd=ROOT / "scripts")
    if p.returncode: print(p.stderr[-2000:]); sys.exit(1)
    (d / "pipeline_stdout.txt").write_text(p.stdout)
    e = subprocess.run([sys.executable, str(ROOT / "scripts/evaluate.py"), str(d)], capture_output=True, text=True, cwd=ROOT / "scripts")
    if e.returncode: print(e.stderr[-2000:]); sys.exit(1)
    ev = json.loads(e.stdout); m = json.load(open(d / "metrics.json"))
    ev["config_file"] = str(pathlib.Path(c).resolve().relative_to(ROOT)); ev["classification"] = m["classification"]; ev["top_good_by_category"] = m["top_good_by_category"]
    ev["shortlist_by_category"] = m["shortlist_by_category"]; ev["reject_reasons"] = m["reject_reasons"]
    summ.append(ev)
json.dump(summ, open(out / "summary.json", "w"), indent=1, ensure_ascii=False)
keys = ["run","stageA_passed","G_recall_stageA_pct","precision_at_10","precision_at_20","top10_misleading","top10_price_verified","top_good_count",
        "top_good_precision","top_good_false_positive_pct","shortlist_size","shortlist_verified_price","shortlist_exact_identity","G_recall_shortlist_pct"]
print(" | ".join(keys))
for s in summ: print(" | ".join(str(s.get(k)) for k in keys))
