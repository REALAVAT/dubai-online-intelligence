# Deal intelligence optimization (Dec 10, 2026)

This folder holds the filtering and scoring system for Dubai Online's daily deal shortlist, and the 6 test rounds used to tune it. It uses real data collected on December 10, 2026: 582 records, of which 416 are deals. Times are Dubai time (UTC+4).

**Result:** 32 GOOD DEALS (0 TOP DEALS). Every shortlisted price was re-verified on the retailer's own page at 13:55–13:58.
- Precision is 87.5%, judged by an analyst. The baseline was 30–40%.
- Price advantage against other retailers is **unknown**, because no legitimate comparable-price source exists yet.

## Start here
- [FINAL_RECOMMENDATION.md](FINAL_RECOMMENDATION.md): the shortlist, category results, answers to the 11 questions, and limitations
- [FINAL_DEAL_SHORTLIST.csv](FINAL_DEAL_SHORTLIST.csv) and [FINAL_CATEGORY_SHORTLISTS.csv](FINAL_CATEGORY_SHORTLISTS.csv)
- [DEAL_FILTERING_METHODOLOGY.md](DEAL_FILTERING_METHODOLOGY.md): Stages A–E
- [SCORING_MODEL.md](SCORING_MODEL.md): Deal Score and Data Confidence
- [FILTER_OPTIMIZATION_RESULTS.md](FILTER_OPTIMIZATION_RESULTS.md): what each round changed
- [OPTIMIZATION_TEST_LOG.md](OPTIMIZATION_TEST_LOG.md): every configuration and its numbers
- [SOURCE_QUALITY_REPORT.md](SOURCE_QUALITY_REPORT.md): DealOasis, Centrepoint, Greedy, Pricena, Sasta, Fynds, D4D Online
- [VERIFICATION_RESULTS.csv](VERIFICATION_RESULTS.csv): 469 verification checks (30 morning, 407 in Round 4, 32 final)
- [REJECTED_DEALS_ANALYSIS.csv](REJECTED_DEALS_ANALYSIS.csv): every REJECT and REVIEW, with its reasons

## Layout
- `configs/`: every tested configuration. `FINAL_CONFIG.json` is the chosen one.
- `scripts/`:
  - `pipeline.py`: Stages A–E, scores and classification
  - `identity.py`: brand, model, variant and category extraction
  - `run_rounds.py`, `baseline.py`, `evaluate.py`, `sensitivity.py`
  - collectors and verifiers: `snapshot_dealoasis.py`, `verify_retailers.py`, `check_images.py`, `centrepoint/`
  - `make_deliverables.py`
- `data/`: today's snapshots, `universe.csv`, retailer, image and final re-checks, and the analyst labels. **The labels are judgements.**
- `results/`: per-round summaries and the final scored set. Per-config scored CSVs can be regenerated and are not committed.
- `evidence/`: access logs. Raw HTML is in the private repository only (see RAW_FILES_PRIVATE.txt).

## Re-run
```
cd deal-optimization/scripts
python3 build_universe.py                              # records -> data/universe.csv
python3 pipeline.py ../configs/FINAL_CONFIG.json ../results/FINAL
python3 make_deliverables.py
```

## Rules followed
- Real data only. Unknowns are marked unknown. "Was" prices are labelled retailer-claimed.
- Raw datasets were never overwritten.
- No CAPTCHA, Cloudflare or 403 bypassing, and no repeated retries.
- Greedy, Pricena, Sasta, Fynds and D4D were not collected again.
- Centrepoint was collected only from the same 3 public pages already used in the feasibility test.
- Nothing was purchased and no platform was contacted.
