#!/usr/bin/env bash
# Re-run the exact day-1 collection on another day. Usage: scripts/run_day.sh 2026-12-11
# Needs: python3 venv at .venv with playwright requests (see README). Polite: ~4 s between requests.
set -u
DAY="$1"; cd "$(dirname "$0")"; P=../.venv/bin/python
$P probe_access.py "$DAY"
$P access_check_blocked.py "$DAY"
$P pw_probe.py "$DAY" noon home https://www.noon.com/uae-en/
$P pw_probe.py "$DAY" virgin home https://www.virginmegastore.ae/en
$P pw_probe.py "$DAY" centrepoint beauty_p1 https://www.centrepointstores.com/ae/en/c/beautyandpersonalcare
$P collect_centrepoint.py "$DAY"
$P verify_centrepoint.py "$DAY" 5
$P centrepoint_pagination_terms.py "$DAY"
for s in noon virgin; do [ -f "../runs/$DAY/[object Object]_products.csv" ] || $P -c "import csv,sys;sys.path.insert(0,'.');from common import FIELDS,day_dir;csv.DictWriter(open(day_dir('$DAY')/'[object Object]_products.csv','w',newline=''),fieldnames=FIELDS).writeheader()"; done
$P compare_days.py 2026-12-10 "$DAY" centrepoint
$P access_summary.py "$DAY"
# If Noon or Virgin return product pages on that day, a collector for them still has to be written;
# day 1 had no page to model one on (see REPORT_SOURCE_RELIABILITY.md).
