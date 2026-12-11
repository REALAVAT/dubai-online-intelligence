# UAE Data Extraction Feasibility Test — Day 1 (10 Dec 2026)

Standalone test, separate from the Phase 2 engine (not modified). The question: can we repeatedly collect clean, accurate product and price data from Noon UAE, Virgin Megastore UAE and Centrepoint UAE?

All times are Dubai time (UTC+04:00). The test computer's internet address is an Emirates Internet (AS5384) address in Dubai.

## Day-1 decision (repeatability is only proven after day 2)

| Source | Day-1 decision | Real products extracted | Independently checked |
|---|---|---|---|
| Centrepoint UAE | **PASS (day 1, provisional)** — plain page requests only; the Playwright browser got a Cloudflare check | 252 (3 listing pages) | 20 product pages, 9 fields each; 1 price mismatch out of 20 |
| Noon UAE | **FAIL (day 1)** | 0 | none (no product page loaded) |
| Virgin Megastore UAE | **FAIL (day 1)** | 0 | none (all pages 403); terms also forbid commercial use |

See `REPORT_SOURCE_RELIABILITY.md` and `REPORT_FIELD_ACCURACY.md`.

## Files
- `runs/2026-12-10/centrepoint_products.csv` — 252 real rows
- `runs/2026-12-10/noon_products.csv`, `virgin_products.csv` — headers only (no data could be collected; nothing invented)
- `runs/2026-12-10/centrepoint_verification.json` — per-product, per-field comparison with the product page
- `runs/2026-12-10/centrepoint_pages.json`, `centrepoint_pagination_terms.json` — page counts and pagination test
- `runs/2026-12-10/access_log.jsonl`, `access_summary.csv` — every request with time and HTTP status
- `runs/2026-12-10/screenshots/` — `pdp_168462657.png` and `pdp_12298986Black.png`: saved Centrepoint product-page responses rendered with JavaScript off (the banner shows the fetch time); `blocked_*.png`: the Cloudflare check and the Virgin 403 seen by Playwright at 11:30
- `runs/2026-12-10/raw/<source>/` — saved raw responses (**private repository only**; large retailer HTML is not published in the public copy)
- `scripts/` — the actual scripts (see below)

## Scripts
- `common.py` — HTTP helper (ordinary browser user agent, 4 s between requests, logs every request), JSON-LD parser
- `probe_access.py` — robots.txt, home and one listing page per source
- `pw_probe.py` — normal headless Chromium (Playwright default settings, no stealth), screenshot, passive JSON/XHR capture
- `access_check_blocked.py` — one request each to Noon/Virgin deal, category, sitemap and product pages; stops on block
- `collect_centrepoint.py` — the collector (fixed page list so day 2 repeats it exactly)
- `verify_centrepoint.py` — opens each sampled product page separately and compares every field
- `centrepoint_pagination_terms.py` — pagination edges, terms page read attempt
- `render_evidence.py` — screenshots of saved product-page responses (JavaScript off, banner shows fetch time)
- `compare_days.py` — day-1 vs day-2 price/field changes
- `run_day.sh DAY` — runs the whole day again

Setup: `python3 -m venv .venv && .venv/bin/pip install playwright requests beautifulsoup4 lxml && .venv/bin/python -m playwright install --with-deps chromium`

## Rules followed
No CAPTCHA solving, no stealth plugins, no proxies, no identity switching. When a page answered with a challenge, 403 or a dropped connection, it was recorded and that path was stopped. About 4 seconds between requests; 63 requests in total on day 1.


## Day 2 (11 Dec 2026, 11:30–11:38 AM Dubai time)

| Source | Decision after day 2 | Day-2 products | Day-2 check |
|---|---|---|---|
| Centrepoint UAE | **PASS** (plain page requests worked on both days; Playwright blocked by Cloudflare on both days) | 252 | 20 product pages: price 20/20, previous price 20/20, title 19/20 (trailing space only) |
| Noon UAE | **FAIL** (timeouts again) | 0 | none |
| Virgin Megastore UAE | **FAIL** (403 again) | 0 | none |

Centrepoint day 1 vs day 2: 152 products on both days, 100 only on day 1, 100 only on day 2; 2 current-price changes among the 152.

Day-2 files:
- `runs/2026-12-11/centrepoint_products.csv` — 252 rows
- `runs/2026-12-11/noon_products.csv`, `virgin_products.csv` — headers only
- `runs/2026-12-11/centrepoint_verification.json` — per-product, per-field check
- `runs/2026-12-11/centrepoint_compare_2026-12-10.csv` — per-product comparison with day 1
- `runs/2026-12-11/centrepoint_pages.json`, `centrepoint_pagination_terms.json`
- `runs/2026-12-11/access_log.jsonl`, `access_summary.csv` — 44 requests
- `runs/2026-12-11/raw/` — saved raw responses (private repository only)

`scripts/run_day.sh` stopped near the end because of a quoting bug on its line 14 (`$s_products` with `set -u`); the last three steps were run by hand with the same commands. The script was not edited.
