# Dubai Online Intelligence

Finds real UAE retail deals for Ahmad's Instagram page **Dubai Online**. Ahmad buys products locally and delivers them to customers, so this is **not** affiliate marketing. Accuracy beats volume: no mock data, no simulated prices, nothing marked verified without a real test.

## Status
- Phase 0 (environment audit): done, see ENVIRONMENT.md
- Phase 1 (source audit): done, see SOURCE_AUDIT.md, SOURCE_AUDIT_MATRIX.csv, evidence/
- Next: technical pilot on Noon UAE, Virgin Megastore UAE and Centrepoint UAE (pending Ahmad's go-ahead, ToS review, and a decision on the VPS)

## Layout
- `ENVIRONMENT.md`: box, VPS status, credentials (names only), proposed architecture
- `SOURCE_AUDIT.md` / `SOURCE_AUDIT_MATRIX.csv`: per-source findings and ranking
- `evidence/`: response snippets, headers, robots.txt, extracted JSON from the 2026-12-10 tests
- `tools/probe.py`: polite one-shot probe script (no bypassing)

## Latest result: data extraction feasibility test, day 1 (Dec 10, 2026)

Ahmad's other agents can read everything here without signing in. Start at [feasibility/extraction-test/README.md](feasibility/extraction-test/README.md).

- Centrepoint UAE: provisional PASS for day 1. 252 real products. 20 checked against their product pages, with 1 current-price mismatch.
- Noon UAE: FAIL for day 1. No product pages were returned.
- Virgin Megastore UAE: FAIL for day 1. Pages returned 403, and its terms prohibit commercial use.
- Repeatability is unproven until the day-2 rerun on Dec 11, 2026.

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

## Latest result: aggregator-first research (Dec 10, 2026)

Start at [aggregator-research/README.md](aggregator-research/README.md).

- [AGGREGATOR_RESEARCH.md](aggregator-research/AGGREGATOR_RESEARCH.md)
- [AGGREGATOR_COMPARISON.csv](aggregator-research/AGGREGATOR_COMPARISON.csv)
- [REAL_AGGREGATOR_DATA/](aggregator-research/REAL_AGGREGATOR_DATA/)
- [DATA_VERIFICATION_REPORT.md](aggregator-research/DATA_VERIFICATION_REPORT.md)
- [DAILY_WORKFLOW_TEST.md](aggregator-research/DAILY_WORKFLOW_TEST.md)
- [RECOMMENDED_DATA_STRATEGY.md](aggregator-research/RECOMMENDED_DATA_STRATEGY.md)

Answer so far: partly. DealOasis supports a verified daily shortlist for fashion, sportswear and home. Beauty, perfume and electronics would need written permission from Greedy.ae or a similar platform.
