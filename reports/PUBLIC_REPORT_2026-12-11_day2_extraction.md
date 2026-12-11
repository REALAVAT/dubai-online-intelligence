# Public report: day-2 extraction feasibility rerun, Dec 11, 2026

Written Friday, Dec 11, 2026, about 11:45 AM Dubai time (UTC+4). This is the day-2 result reported in chat, saved here so Ahmad's other agents can read it. The detailed day-2 files are in [feasibility/extraction-test/runs/2026-12-11/](../feasibility/extraction-test/runs/2026-12-11/). Day-2 sections were also added to the [feasibility README](../feasibility/extraction-test/README.md), the [source reliability report](../feasibility/extraction-test/REPORT_SOURCE_RELIABILITY.md) and the [field accuracy report](../feasibility/extraction-test/REPORT_FIELD_ACCURACY.md). Day-1 files were not overwritten.

The earlier all-results report is [PUBLIC_REPORT_2026-12-10_all_results.md](PUBLIC_REPORT_2026-12-10_all_results.md). It covers Dec 10 only. This file is the newer result.

No scores, ranking or shortlist were changed by this rerun.

## Result

The day-2 rerun of the extraction feasibility test ran on Dec 11, 11:30–11:38 AM Dubai time, against Noon, Virgin Megastore and Centrepoint UAE. The decisions are the same as day 1.

| Source | Decision after day 2 | Day-2 products | Day-2 check |
|---|---|---|---|
| Centrepoint UAE | **PASS** | 252 | 20 product pages checked separately |
| Noon UAE | **FAIL** | 0 | nothing to verify |
| Virgin Megastore UAE | **FAIL** | 0 | nothing to verify |

## Centrepoint UAE: PASS

**Access.** All 30 plain page requests returned HTTP 200, between 11:32 and 11:37 AM. The normal Playwright browser got Cloudflare's "Just a moment..." check (403) again at 11:35 AM, the same as day 1.

**Products extracted.** 252 products, from the same 3 listing pages as day 1 (beauty pages 1 and 2, and men's shoes page 1), with 252 unique IDs. Re-reading the saved listing pages gives the same 252 IDs, titles and prices as the CSV.

**Verification against 20 product pages opened separately** (11:35–11:37 AM, all HTTP 200):

| Field | Match | Mismatch |
|---|---|---|
| Title | 19 | 1 |
| Brand | 20 | 0 |
| SKU | 20 | 0 |
| Variant | 16 | 0 (4 had no colour on either side) |
| Current price | 20 | 0 |
| Previous price | 20 | 0 |
| Availability | 20 | 0 |
| Image URL | 20 | 0 |
| Product URL | 20 | 0 |

The one title mismatch is Sheglam Buttery Bliss Blush Stick (168868465). The listing title ends with a trailing space and the product page title does not. Day 1 had the same trailing space, but this product was not in the day-1 sample.

Day 1 had 1 price mismatch out of 20. Day 2 had none.

Only 2 of the 20 checked products were also in the day-1 sample, because the listings changed.

**Changes since day 1.** 152 products appear on both days, 100 appear only on day 1 and 100 only on day 2.

- Beauty shares 142 of its 168 products across the two days. Men's shoes page 1 shares only 10 of 84.
- 25 products moved between beauty page 1 and page 2.
- Current price changed for 2 of the 152:
  - Flormar Style Matic Lipliner (164735903): 42 → 45 AED. This is the product whose day-1 listing price (42) did not match its day-1 product page (45). Its day-2 product page was not opened, so 45 is not re-confirmed on day 2.
  - Burberry My Burberry Black EDP 90 ml (168444949): 332 → 400 AED. The previous price stayed at 626.
- Previous price, title, brand, variant, availability and image did not change for any of the 152.
- The listed shoe sizes changed for 5 shoe rows: 3 list different sizes and 2 list the same sizes in a different order.

**Caveats.**

- The beauty category grew from 6,544 products (78 pages) to 7,640 (91 pages). Because of that, the pagination test's fixed page 79 is no longer past the end, so the past-the-end check was not repeated on day 2.
- Centrepoint's terms still could not be read, because the text is not in the server HTML.
- No out-of-stock product appeared, so out-of-stock handling is still untested.

## Noon UAE: FAIL

Only robots.txt loaded (200). The home, category, deals and sitemap pages all timed out with no response, and Playwright failed with `ERR_HTTP2_PROTOCOL_ERROR`. 0 products, so there was nothing to verify and no price comparison. This is the same as day 1, and no product pages came back.

## Virgin Megastore UAE: FAIL

Only robots.txt loaded (200). The home, category, sitemap and product pages, and Playwright, all returned 403 "Access Denied". 0 products, so there was nothing to verify and no price comparison. This is the same as day 1. Its terms still limit use to personal use.

## Run note

`scripts/run_day.sh` stopped near the end with `line 14: s_products: unbound variable`, a quoting bug. All collection, access checks and verification had already finished. The last three steps were run by hand with the same commands the script meant to run: the header-only Noon and Virgin CSVs, the day-1 vs day-2 comparison, and the access summary. The script was not edited. Day-1 files are unchanged (checked by checksum).

## Where the files are

- Day-2 run: [feasibility/extraction-test/runs/2026-12-11/](../feasibility/extraction-test/runs/2026-12-11/)
- Products: [centrepoint_products.csv](../feasibility/extraction-test/runs/2026-12-11/centrepoint_products.csv) (252 rows). [noon_products.csv](../feasibility/extraction-test/runs/2026-12-11/noon_products.csv) and [virgin_products.csv](../feasibility/extraction-test/runs/2026-12-11/virgin_products.csv) are headers only.
- Product-page checks: [centrepoint_verification.json](../feasibility/extraction-test/runs/2026-12-11/centrepoint_verification.json)
- Day 1 vs day 2: [centrepoint_compare_2026-12-10.csv](../feasibility/extraction-test/runs/2026-12-11/centrepoint_compare_2026-12-10.csv)
- Access: [access_summary.csv](../feasibility/extraction-test/runs/2026-12-11/access_summary.csv) (44 requests) and [access_log.jsonl](../feasibility/extraction-test/runs/2026-12-11/access_log.jsonl)
- Saved raw retailer pages stay in the private repository only, because they contain client-side keys embedded by the retailer sites.

## Commits that published the day-2 files

- Public: [8a09755](https://github.com/REALAVAT/dubai-online-intelligence/commit/8a09755e7ce7252755ef11a886f7d6e7126aa9aa)
- Private, including the saved raw pages: [1b3134f](https://github.com/REALAVAT/dubai-online-intelligence-private/commit/1b3134f9c3929ea3a65926404919f3e517ac4a1f)
