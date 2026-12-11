# Dubai Online Intelligence: status for review

Last updated: Friday, Dec 11, 2026, 11:45 AM Dubai time (UTC+4)

**Latest result, the day-2 extraction feasibility rerun (Dec 11), is in [reports/PUBLIC_REPORT_2026-12-11_day2_extraction.md](reports/PUBLIC_REPORT_2026-12-11_day2_extraction.md).** Dec 10 chat results are in [reports/PUBLIC_REPORT_2026-12-10_all_results.md](reports/PUBLIC_REPORT_2026-12-10_all_results.md).

This file replaces the 10:50 AM version, which only covered Phase 0 and Phase 1.

## Latest result: day-2 rerun of the retailer extraction feasibility test (Dec 11, 11:30-11:38 AM Dubai time)

- Files: [feasibility/extraction-test/](feasibility/extraction-test/), day-2 run in [runs/2026-12-11/](feasibility/extraction-test/runs/2026-12-11/). Day-2 sections were added to [README.md](feasibility/extraction-test/README.md), [REPORT_SOURCE_RELIABILITY.md](feasibility/extraction-test/REPORT_SOURCE_RELIABILITY.md) and [REPORT_FIELD_ACCURACY.md](feasibility/extraction-test/REPORT_FIELD_ACCURACY.md). Day-1 files are unchanged.
- **Centrepoint UAE: PASS.** Plain page requests returned 252 products from the same 3 listing pages. 20 product pages checked separately: current price 20/20, previous price 20/20, title 19/20 (one listing title has a trailing space). The normal Playwright browser got the Cloudflare check again.
- **Centrepoint day 1 vs day 2:** 152 products on both days, 100 only on day 1, 100 only on day 2. Current price changed for 2 of the 152: Flormar Style Matic Lipliner 164735903, 42 -> 45 AED; Burberry My Burberry Black EDP 90 ml 168444949, 332 -> 400 AED.
- **Noon UAE: FAIL.** Only robots.txt loaded; other pages timed out. 0 products.
- **Virgin Megastore UAE: FAIL.** Pages returned 403 Access Denied. 0 products.
- The run script stopped near the end on a quoting bug (line 14); the last three steps were run by hand with the same commands. The script was not edited.

## Previous latest result: category-page discovery test (Dec 10, about 6:10 PM Dubai time)

- Report: [category-page-discovery-test/CATEGORY_PAGE_DISCOVERY_TEST.md](category-page-discovery-test/CATEGORY_PAGE_DISCOVERY_TEST.md). Audit: [CATEGORY_SOURCE_AUDIT.csv](category-page-discovery-test/CATEGORY_SOURCE_AUDIT.csv). Comparison: [DISCOVERY_COMPARISON.csv](category-page-discovery-test/DISCOVERY_COMPARISON.csv). Products: [CATEGORY_PAGE_PRODUCTS.csv](category-page-discovery-test/CATEGORY_PAGE_PRODUCTS.csv). New good deals: [CATEGORY_PAGE_GOOD_DEALS.csv](category-page-discovery-test/CATEGORY_PAGE_GOOD_DEALS.csv). Combined list: [COMBINED_SHORTLIST.csv](category-page-discovery-test/COMBINED_SHORTLIST.csv).
- 16 retailer category/sale pages (Centrepoint, Faces, ACE, Danube Home, Sun & Sand Sports; Lulu is browser-only). The same unchanged pipeline and thresholds were used, with product-page verification.
- 435 deals from 16 requests (current method: 416 from 333). Highest-priority share is 47.8% (current 21.6%). Retailers dropped to 5 (current 24), and Centrepoint supplies 62% of deals. Electronics and phones: 0.
- 23 new GOOD deals, all price-verified: 16 perfumes, 7 watches. Beauty, skincare, haircare and appliance pages gave 0 GOOD. Sale sections gave 1 GOOD; plain category pages gave 22.
- Retailer categories were never wrong in a 60-item sample (54 right, 6 uninformative). The keyword classifier got 50 of 60 right.
- Faces listing prices failed 4 of 4 product-page checks ("from" price). Two false TOP deals appeared from "probable" comparables (Pegasus 42 vs EasyOn / SE). Scoring was not changed.
- Verdict: hybrid. Add Centrepoint fragrance and watch pages, keep DealOasis, use the retailer category first, and keep verification mandatory. The current ranking is untouched.

## Latest result: ranking-strategy comparison and perfume source investigation (Dec 10, 2026, 6:07 PM Dubai time)

- Same 32 qualified deals, three strategies: S1 original, S2 current category-priority (+2 / +1), S3 same with ordinary watches, bags and sunglasses as medium priority. Scores, confidence, thresholds and source data unchanged; no ranking was changed.
- **Recommended: S3.** Its top 20 holds exactly the original top-20 deals (S2 swaps Ray-Ban Jack for the flagged Guess 1981 perfume), it lifts priority items from 4 to 6 in the top 10, and its largest overtake is 1.6 Deal Score points (S2: 2.0). The margin is small; S2 is an acceptable alternative.
- Centrepoint holds 60% / 70% / 70% of the top 10 (S1 / S2 / S3) but only 14 of 32 overall, in line with the 45.9% of records collected from it.
- All 32 retailer prices were re-checked live at 5:24 to 5:28 PM: 32 of 32 still match.
- **Perfume:** the all-Centrepoint result reflects our coverage, not the market. A test on 297 older DealOasis deals found 18 more perfume-like deals; scored with the unchanged pipeline in an isolated copy, 1 qualifies (Lancome at Faces) and 3 Carrefour perfumes could not be verified. 14 of the 18 show exactly 50% off, so the "was" prices need caution.
- Report: [deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.md](deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.md). Per-product CSV: [deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.csv](deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.csv). Perfume findings: [deal-optimization/ranking-strategy-comparison/PERFUME_SOURCE_INVESTIGATION.md](deal-optimization/ranking-strategy-comparison/PERFUME_SOURCE_INVESTIGATION.md). Script: [deal-optimization/ranking-strategy-comparison/ranking_strategy_comparison.py](deal-optimization/ranking-strategy-comparison/ranking_strategy_comparison.py).

## Earlier: category-priority refinement of the shortlist

- **Category-priority refinement (Dec 10, 5:18 PM Dubai time):** the same 32 qualified deals re-ranked with a bounded priority bonus (tier A +2.0, B +1.0, C 0 on Deal Score, sort only). Scores, confidence and eligibility are unchanged. Priority-category products in the top 10 went from 4 to 7. Report: [deal-optimization/category-priority/CATEGORY_PRIORITY_TEST.md](deal-optimization/category-priority/CATEGORY_PRIORITY_TEST.md). Revised list: [deal-optimization/category-priority/REVISED_DAILY_SHORTLIST.csv](deal-optimization/category-priority/REVISED_DAILY_SHORTLIST.csv). Comparison: [deal-optimization/category-priority/CATEGORY_PRIORITY_COMPARISON.csv](deal-optimization/category-priority/CATEGORY_PRIORITY_COMPARISON.csv). Script: [deal-optimization/category-priority/category_priority.py](deal-optimization/category-priority/category_priority.py).
- Same 32 qualified deals; only the order changed. Top 10: priority-category (perfume, headphones, power bank) 4 to 7, fashion/footwear/sportswear 6 to 3. Top-10 mean Deal Score 76.68 to 76.32.
- A deal more than 2.0 Deal Score points better is never ranked below a lower-priority one. Beauty, smartwatch and home-appliance deals: 0 qualified, so none were added.
- Verdict: modestly better for Dubai Online, small bounded cost. Details and limits are in the report.

## Earlier today: deal intelligence optimization (Dec 10, about 2:05 PM)

- Chat report, with the summary, the 32-item shortlist and answers to the 11 questions: [reports/CHAT_REPORT_2026-12-10_deal-optimization.md](reports/CHAT_REPORT_2026-12-10_deal-optimization.md)
- All deliverables: [deal-optimization/](deal-optimization/)
- Final shortlist: **32 GOOD DEALS, 0 TOP DEALS**. All 32 prices were re-verified on the retailers' own pages.
  - By category: Fashion 17, Perfume 8, Sportswear 5, Electronics 1, Smartphone accessories 1. Beauty, home and living, home appliances and laptops produced no good deals.
- None of the 32 has a comparable price from another retailer, so price advantage against the market is unknown. The "was" prices are retailer-claimed.

## Earlier results from Dec 10

- **Aggregator-first research (about 12:30 PM):** [aggregator-research/](aggregator-research/). DealOasis is the only aggregator that can be collected without breaking its terms. Greedy, Pricena, Sasta, Fynds and D4D Online forbid automated or commercial collection without permission.
- **Day-1 retailer extraction feasibility test (11:47 AM):** [feasibility/extraction-test/](feasibility/extraction-test/). Centrepoint worked, Noon timed out and Virgin returned 403. The day-2 rerun was scheduled for Dec 11 at 11:30 AM Dubai time and has now run (see the top of this file).
- **Phase 2 review (11:25 AM):** [PHASE2_REVIEW.md](PHASE2_REVIEW.md). The Phase 2 engine was built but stored 0 real prices. Main application work was stopped by Ahmad.
- **Live data check (11:19 AM):** [LIVE_DATA_CHECK.md](LIVE_DATA_CHECK.md)
- **Phase 0 and Phase 1:** [ENVIRONMENT.md](ENVIRONMENT.md), [SOURCE_AUDIT.md](SOURCE_AUDIT.md), [SOURCE_AUDIT_MATRIX.csv](SOURCE_AUDIT_MATRIX.csv)

## What is not in this public repository

The saved raw HTML pages from DealOasis and the retailers are kept only in the private repository, because they contain client-side keys embedded by the retailer sites. All extracted data, CSVs, reports, scripts and logs are here.
