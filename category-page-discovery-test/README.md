# Category-page discovery test (Dec 10, 2026)

Tests whether retailers' own category and sale pages work better than the current discovery method (DealOasis + 3 Centrepoint listing pages). Start with [CATEGORY_PAGE_DISCOVERY_TEST.md](CATEGORY_PAGE_DISCOVERY_TEST.md).

Re-run offline from saved data: `cd scripts && python3 collect_category_pages.py --offline && python3 build_cpd_universe.py && python3 run_final.py && python3 compare.py && python3 categorization_check.py`. The live steps are `collect_category_pages.py` (no flag), `terms_scan.py` and `verify_new.py`; they make real requests.

Raw HTML (evidence/raw) is kept in the private repository only.
