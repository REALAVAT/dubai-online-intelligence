"""Access re-check for Noon and Virgin Megastore (plain HTTP GET, one request per URL, stop on block).
Records status and block markers only; no retries with other identities. Usage: access_check_blocked.py DAY"""
import sys, re
from common import get
day = sys.argv[1]
URLS = [
  ("noon", "https://www.noon.com/uae-en/top-deals-of-the-week-ae/", "deals.html"),
  ("noon", "https://www.noon.com/uae-en/electronics-and-mobiles/", "category.html"),
  ("noon", "https://www.noon.com/uae-en/sitemap.xml", "sitemap.xml"),
  ("virgin", "https://www.virginmegastore.ae/sitemap.xml", "sitemap.xml"),
  ("virgin", "https://www.virginmegastore.ae/en/electronics-accessories/smart-watches-health-fitness/activity-trackers/whoop-5-0-peak-with-12-month-membership---24-7-activity-tracker---obsidian/p/1035459", "pdp_1035459.html"),
]
for src, u, fn in URLS:
    st, body, err = get(u, day, src, timeout=45, save_as=fn)
    title = (re.search(r"<title>(.*?)</title>", body, re.S | re.I) or [None, ""])[1].strip()[:80] if body else ""
    print(src, st, len(body), repr(title), err[:120], u)
