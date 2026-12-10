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
