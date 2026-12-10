# Counterfactual: other-retailer perfume deals scored with the unchanged pipeline

Purpose: test whether perfume deals from retailers other than Centrepoint would have qualified, without changing any existing file, score, threshold or the published shortlist.

Steps (Dec 10, 2026, about 5:58 to 6:05 PM Dubai time, UTC+4):
1. `../dealoasis_perfume_scan.py 331 630` read 297 further public DealOasis deal pages (robots.txt allows /deal/; one GET every 5 seconds; extracted fields only, no raw HTML kept): `../data/dealoasis_extra_scan.csv`.
2. The 18 perfume-like deals (keyword match on title, brand or retailer) are listed in `candidate_urls.txt`.
3. An isolated copy of `deal-optimization/` was made under /tmp (excluding raw evidence). `setup_isolated_copy.py` patched only the copy: `snapshot_dealoasis.py` was changed to read the 18 URLs, and `build_universe.py` to append the new rows.
4. In the copy: re-read the 18 DealOasis pages (`snapshot_perfume.py`), rebuild the universe, check images (`check_images.py`), check prices on the retailers' own pages (`verify_retailers.py`; the same rules, blocked domains not retried), and score with `configs/FINAL_CONFIG.json` (`pipeline.py`).
5. Reproducibility check: the 582 existing records came out identical in universe fields, Deal Score, confidence and classification (0 changes).
6. `perfume_counterfactual_scored.csv` holds the 18 new rows. `access_log.jsonl` lists every request made (no blocks).

Not done: the 18 deals were not added to the shortlist, to `universe.csv`, or to any published file.
