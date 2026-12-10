# Dubai Online Intelligence: status for review

Last updated: Thursday, Dec 10, 2026, 5:18 PM Dubai time (UTC+4)

This file replaces the 10:50 AM version, which only covered Phase 0 and Phase 1.

## Latest result: category-priority refinement of the shortlist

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
- **Day-1 retailer extraction feasibility test (11:47 AM):** [feasibility/extraction-test/](feasibility/extraction-test/). Centrepoint worked, Noon timed out and Virgin returned 403. The day-2 rerun is scheduled for Dec 11 at 11:30 AM Dubai time.
- **Phase 2 review (11:25 AM):** [PHASE2_REVIEW.md](PHASE2_REVIEW.md). The Phase 2 engine was built but stored 0 real prices. Main application work was stopped by Ahmad.
- **Live data check (11:19 AM):** [LIVE_DATA_CHECK.md](LIVE_DATA_CHECK.md)
- **Phase 0 and Phase 1:** [ENVIRONMENT.md](ENVIRONMENT.md), [SOURCE_AUDIT.md](SOURCE_AUDIT.md), [SOURCE_AUDIT_MATRIX.csv](SOURCE_AUDIT_MATRIX.csv)

## What is not in this public repository

The saved raw HTML pages from DealOasis and the retailers are kept only in the private repository, because they contain client-side keys embedded by the retailer sites. All extracted data, CSVs, reports, scripts and logs are here.
