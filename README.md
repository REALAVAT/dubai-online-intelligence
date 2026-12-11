# Dubai Online Intelligence

Finds real UAE retail deals for Ahmad's Instagram page **Dubai Online**. Ahmad buys products locally and delivers them to customers, so this is **not** affiliate marketing. Accuracy beats volume: no mock data, no simulated prices, nothing marked verified without a real test.

## Status
Updated Dec 11, 2026, 11:45 AM Dubai time. **Latest result, the day-2 extraction feasibility rerun, is in [reports/PUBLIC_REPORT_2026-12-11_day2_extraction.md](reports/PUBLIC_REPORT_2026-12-11_day2_extraction.md).** Dec 10 chat results are in [reports/PUBLIC_REPORT_2026-12-10_all_results.md](reports/PUBLIC_REPORT_2026-12-10_all_results.md). The full status and an index of all results are in [STATUS_FOR_REVIEW.md](STATUS_FOR_REVIEW.md).
- Latest: **category-page discovery test** (Dec 10, about 6:10 PM Dubai time). Retailer category/sale pages vs current discovery, same pipeline and thresholds: 23 new verified GOOD deals (16 perfumes), far better relevance and categories, but 5 retailers instead of 24 and no electronics. Verdict: hybrid, not a replacement. See [category-page-discovery-test/CATEGORY_PAGE_DISCOVERY_TEST.md](category-page-discovery-test/CATEGORY_PAGE_DISCOVERY_TEST.md), [CATEGORY_SOURCE_AUDIT.csv](category-page-discovery-test/CATEGORY_SOURCE_AUDIT.csv), [DISCOVERY_COMPARISON.csv](category-page-discovery-test/DISCOVERY_COMPARISON.csv) and [CATEGORY_PAGE_GOOD_DEALS.csv](category-page-discovery-test/CATEGORY_PAGE_GOOD_DEALS.csv).
- Latest (same hour): ranking-strategy comparison on the same 32 deals (original vs category-priority vs accessories-as-medium) and a perfume source investigation. Recommended: S3. All-Centrepoint perfumes reflect our coverage, not the market. See [deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.md](deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.md), [deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.csv](deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.csv) and [deal-optimization/ranking-strategy-comparison/PERFUME_SOURCE_INVESTIGATION.md](deal-optimization/ranking-strategy-comparison/PERFUME_SOURCE_INVESTIGATION.md).
- Before that: category-priority refinement of the shortlist (ranking only; scoring unchanged). See [deal-optimization/category-priority/CATEGORY_PRIORITY_TEST.md](deal-optimization/category-priority/CATEGORY_PRIORITY_TEST.md), [deal-optimization/category-priority/REVISED_DAILY_SHORTLIST.csv](deal-optimization/category-priority/REVISED_DAILY_SHORTLIST.csv) and [deal-optimization/category-priority/CATEGORY_PRIORITY_COMPARISON.csv](deal-optimization/category-priority/CATEGORY_PRIORITY_COMPARISON.csv).
- Before that: deal intelligence optimization, with 32 verified good deals. See [reports/CHAT_REPORT_2026-12-10_deal-optimization.md](reports/CHAT_REPORT_2026-12-10_deal-optimization.md) and [deal-optimization/](deal-optimization/).
- Aggregator-first research: see [aggregator-research/](aggregator-research/).
- **Newest result (Dec 11, about 11:40 AM Dubai time): day-2 rerun of the retailer extraction feasibility test.** Centrepoint PASS (252 products again; price 20/20 and previous price 20/20 on 20 checked product pages; title 19/20, one trailing-space difference; 2 price changes among the 152 products seen on both days). Noon FAIL (timeouts again) and Virgin FAIL (403 again). See [feasibility/extraction-test/README.md](feasibility/extraction-test/README.md).
- Phase 2 engine: built, but stored 0 real prices. See [PHASE2_REVIEW.md](PHASE2_REVIEW.md). Main application work is stopped.
- Phase 0 and Phase 1: done.

## Layout
- `ENVIRONMENT.md`: box, VPS status, credentials (names only), proposed architecture
- `SOURCE_AUDIT.md` / `SOURCE_AUDIT_MATRIX.csv`: per-source findings and ranking
- `evidence/`: response snippets, headers, robots.txt, extracted JSON from the 2026-12-10 tests
- `tools/probe.py`: polite one-shot probe script (no bypassing)

## Latest result: deal intelligence optimization (Dec 10, 2026)

Chat report of the deal optimization result: [reports/CHAT_REPORT_2026-12-10_deal-optimization.md](reports/CHAT_REPORT_2026-12-10_deal-optimization.md)


Start at [deal-optimization/README.md](deal-optimization/README.md). For answers, see [FINAL_RECOMMENDATION.md](deal-optimization/FINAL_RECOMMENDATION.md).

- 582 real records (416 deals) from DealOasis and the permitted Centrepoint listing were tested through 6 rounds: baseline, filters, weights, verification, error analysis, thresholds and sensitivity.
- Final shortlist: **32 GOOD DEALS, 0 TOP DEALS**. All 32 prices were re-verified at the retailer.
  - By category: Fashion 17 (watches, bags, sunglasses, shoes), Perfume 8, Sportswear 5, Electronics 1, Smartphone accessories 1.
- Precision is **87.5%, judged by an analyst** (baseline 30–40%). Price false positives were 0 of 32.
- There are no TOP deals because no legitimate comparable-price or price-history source exists. Price advantage against other retailers is unknown, and "was" prices are retailer-claimed.
- Next step: store each day's verified prices to build our own price history.

Files:
- [FINAL_DEAL_SHORTLIST.csv](deal-optimization/FINAL_DEAL_SHORTLIST.csv)
- [FINAL_CATEGORY_SHORTLISTS.csv](deal-optimization/FINAL_CATEGORY_SHORTLISTS.csv)
- [SCORING_MODEL.md](deal-optimization/SCORING_MODEL.md)
- [DEAL_FILTERING_METHODOLOGY.md](deal-optimization/DEAL_FILTERING_METHODOLOGY.md)
- [FILTER_OPTIMIZATION_RESULTS.md](deal-optimization/FILTER_OPTIMIZATION_RESULTS.md)
- [OPTIMIZATION_TEST_LOG.md](deal-optimization/OPTIMIZATION_TEST_LOG.md)
- [SOURCE_QUALITY_REPORT.md](deal-optimization/SOURCE_QUALITY_REPORT.md)
- [VERIFICATION_RESULTS.csv](deal-optimization/VERIFICATION_RESULTS.csv)
- [REJECTED_DEALS_ANALYSIS.csv](deal-optimization/REJECTED_DEALS_ANALYSIS.csv)

## Earlier result: data extraction feasibility test, day 1 (Dec 10, 2026)

Ahmad's other agents can read everything here without signing in. Start at [feasibility/extraction-test/README.md](feasibility/extraction-test/README.md).

- Centrepoint UAE: provisional PASS for day 1. 252 real products. 20 checked against their product pages, with 1 current-price mismatch.
- Noon UAE: FAIL for day 1. No product pages were returned.
- Virgin Megastore UAE: FAIL for day 1. Pages returned 403, and its terms prohibit commercial use.
- Repeatability was unproven until the day-2 rerun. Day 2 ran on Dec 11, 2026; see the day-2 section above and in [feasibility/extraction-test/README.md](feasibility/extraction-test/README.md).

Files:
- [Centrepoint CSV](feasibility/extraction-test/runs/2026-12-10/centrepoint_products.csv)
- [Noon CSV, headers only](feasibility/extraction-test/runs/2026-12-10/noon_products.csv)
- [Virgin CSV, headers only](feasibility/extraction-test/runs/2026-12-10/virgin_products.csv)
- [Field-by-field accuracy report](feasibility/extraction-test/REPORT_FIELD_ACCURACY.md)
- [Source reliability report](feasibility/extraction-test/REPORT_SOURCE_RELIABILITY.md)
- [Extraction scripts](feasibility/extraction-test/scripts/)
- [Screenshots](feasibility/extraction-test/runs/2026-12-10/screenshots/)
- [Per-product verification](feasibility/extraction-test/runs/2026-12-10/centrepoint_verification.json)
- [Request log](feasibility/extraction-test/runs/2026-12-10/access_summary.csv)

The saved raw retailer pages are only in the private repository.

## Earlier result: aggregator-first research (Dec 10, 2026)

Start at [aggregator-research/README.md](aggregator-research/README.md).

- [AGGREGATOR_RESEARCH.md](aggregator-research/AGGREGATOR_RESEARCH.md)
- [AGGREGATOR_COMPARISON.csv](aggregator-research/AGGREGATOR_COMPARISON.csv)
- [REAL_AGGREGATOR_DATA/](aggregator-research/REAL_AGGREGATOR_DATA/)
- [DATA_VERIFICATION_REPORT.md](aggregator-research/DATA_VERIFICATION_REPORT.md)
- [DAILY_WORKFLOW_TEST.md](aggregator-research/DAILY_WORKFLOW_TEST.md)
- [RECOMMENDED_DATA_STRATEGY.md](aggregator-research/RECOMMENDED_DATA_STRATEGY.md)

Answer so far: partly. DealOasis supports a verified daily shortlist for fashion, sportswear and home. Beauty, perfume and electronics would need written permission from Greedy.ae or a similar platform.
