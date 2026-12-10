"""Summarise runs/DAY/access_log.jsonl into runs/DAY/access_summary.csv (every request with its status)."""
import sys, json, csv
from common import day_dir
day = sys.argv[1]
recs = [json.loads(l) for l in open(day_dir(day) / "access_log.jsonl")]
with open(day_dir(day) / "access_summary.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["time_dubai", "source", "method", "url", "http_status", "bytes", "error_or_title"])
    for r in recs:
        w.writerow([r.get("at", r["ts"]), r["source"], r["event"], r.get("url"), r.get("status"), r.get("bytes", r.get("html_bytes")), (r.get("error") or r.get("title") or "")[:160]])
from collections import Counter
print(Counter((r["source"], r["event"], r.get("status")) for r in recs))
