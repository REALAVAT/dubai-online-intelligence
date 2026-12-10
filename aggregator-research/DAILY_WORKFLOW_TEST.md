# Daily workflow test (10 December 2026, Dubai time)

Scripts: [scripts/collect_dealoasis.py](scripts/collect_dealoasis.py) (step 1), [scripts/analyze.py](scripts/analyze.py) (category mapping, duplicate flags, verification join), and [scripts/daily_workflow.py](scripts/daily_workflow.py) (steps 2–6). Logs: [evidence/daily_workflow_log_2026-12-10.json](evidence/daily_workflow_log_2026-12-10.json) and the first run in evidence/daily_workflow_log_2026-12-10_run1.json.

## What ran, with real timings

| Step | What it did | Result | Time |
|---|---|---|---|
| 1 Collect | Read DealOasis sitemap.xml and fetched the 130 newest deal pages, 5 s apart | 130 records, all HTTP 200 | 12:03:12 → 12:17:26 (**14 min 14 s**, nearly all of it the polite delay) |
| (side check) | Verified a 30-record sample at retailers | 21 match, 0 mismatch, 9 not checkable | 12:17:52 → 12:21:23 (3.5 min) |
| 2 Dedupe | Same retailer URL, then same retailer + title | 130 → 130 (0 duplicates) | <1 s |
| 3 Filter | Kept the 9 priority categories (keyword mapping on title and category); price AED 30–5,000; was-price present; discount ≥ 30% | 130 → 89. Dropped: 11 not a priority category (baby, grocery), 29 discount below 30%, 1 price outside range | <1 s |
| 4 Rank | Score = discount % + category weight (beauty, perfume and cosmetics +15; electronics and laptops +10; appliances +5); at most 3 per retailer | 15 candidates | <1 s |
| 5 Verify | Re-opened each candidate's retailer page once. Domains already blocked today were not requested again. | 10 confirmed, 5 blocked (Ounass 3, Amazon 1, Virgin 1) | run 1: 12:22:27 → 12:24:03 (96 s); run 2: 12:24:51 → 12:25:58 (68 s) |
| 6 Shortlist | Confirmed deals first; blocked ones flagged for a manual check | **10 deals, all confirmed at the retailer** | <1 s |

**Total automated time:** about 16 minutes, with no human input. A daily run only needs the new deals since the last run, about 15–234 per day according to the sitemap.

Run 2 is the final run. It was repeated after the category keywords were fixed: a "Camera Crossbody Bag" had been put under electronics. Run 2 did not request the blocked domains again.

## Today's shortlist (real, confirmed at the retailer, 12:24–12:25 Dubai time)

| # | Category | Product | Retailer | Now (AED) | Was (AED) | Discount | Re-checked at retailer |
|---|---|---|---|---|---|---|---|
| 1 | Fashion | [Urban Outfitters Green Bdg Trail Star Utility Skirt](https://www.azadea.com/en/buy-urban-outfitters-green-bdg-trail-star-utility-skirt/A3_104403753_0030.html) | Azadea | 59 | 239 | 75.3% | price_confirmed 12:24 |
| 2 | Sports & lifestyle | [ASICS Men's VERSABLAST 4 Running Shoes Black](https://en-ae.sssports.com/asics-mens-versablast-4-running-shoes/AS1011B984-005.html) | Sun & Sand Sports | 179 | 370 | 51.6% | price_confirmed 12:25 |
| 3 | Sports & lifestyle | [PUMA Phase Small 13L Backpack Youth](https://ae.puma.com/ae/en/pd/puma-phase-small-13l-backpack-youth/091323.html) | Puma | 49 | 99 | 50.5% | price_confirmed 12:25 |
| 4 | Sports & lifestyle | [Nike Kylian Mbapp Academy Football White](https://en-ae.sssports.com/nike-kylian-mbapp-academy-football/NKIO9392-100.html) | Sun & Sand Sports | 89 | 179 | 50.3% | price_confirmed 12:25 |
| 5 | Fashion | [F1® Abu Dhabi Graphic Tee Men](https://ae.puma.com/ae/en/pd/f1-abu-dhabi-graphic-tee-men/634548.html) | Puma | 99 | 199 | 50.3% | price_confirmed 12:25 |
| 6 | Fashion | [Nike Shox TL Women's Shoes](https://www.nike.ae/en/shox-tl-womens-shoes/NKIU7553-054.html) | Nike | 449 | 899 | 50.1% | price_confirmed 12:25 |
| 7 | Fashion | [Self-Portrait Chainmail clutch bag](https://www.levelshoes.com/self-portrait-chainmail-clutch-bag-brown-satin-women-clutches-alpjhx.html) | Levelshoes | 1380 | 2760 | 50.0% | price_confirmed 12:25 |
| 8 | Fashion | [Kevin Durant Nike Men's Long-Sleeve Base Layer Top](https://www.nike.ae/en/kevin-durant-nike-mens-long-sleeve-base-layer-top/NKII0715-010.html) | Nike | 199 | 379 | 47.5% | price_confirmed 12:25 |
| 9 | Fashion | [Nike Shox Ride 2 Men's Shoes](https://www.nike.ae/en/shox-ride-2-mens-shoes/NKIR0047-001.html) | Nike | 499 | 949 | 47.4% | price_confirmed 12:25 |
| 10 | Home & living | [Dario Office Table-Natural Oak/White](https://www.danubehome.com/ae/en/p/dario-office-table-natural-oak-white-812800600101) | Danubehome | 239 | 449 | 46.8% | price_confirmed 12:25 |


CSV: [REAL_AGGREGATOR_DATA/daily_shortlist_2026-12-10.csv](REAL_AGGREGATOR_DATA/daily_shortlist_2026-12-10.csv). All 15 candidates with their re-check results: [REAL_AGGREGATOR_DATA/daily_candidates_recheck_2026-12-10.csv](REAL_AGGREGATOR_DATA/daily_candidates_recheck_2026-12-10.csv).

## What is still manual

| Task | Why | Estimate per day |
|---|---|---|
| Decide whether each shortlisted item is worth buying and posting | Only a person can judge resale appeal. The ranking only uses discount and category. | 10–15 min for 10 items |
| Check sizes, colours and stock | DealOasis gives no variant or real stock data, and fashion deals depend on sizes | 1–2 min per item you want to buy |
| Check deals from blocked retailers (Amazon, Noon, Sharaf DG, Virgin, Ounass) | Their pages block automatic checks. Opening them in your own phone browser is fine. | 1–2 min each; 5 today |
| Beauty, perfume and electronics deals | DealOasis had only 1 perfume, 1 personal-care and 19 electronics deals in 130, and the electronics were mostly at blocked retailers. Today's shortlist has **none** of these priority categories. | Still needs manual browsing, or a permitted source (see RECOMMENDED_DATA_STRATEGY.md) |

**Estimate:** about 20–30 minutes a day to turn the automated list into Stories for fashion, sportswear and home. That is instead of opening 19 retailer sites. For beauty, perfume and electronics, this workflow does **not** yet remove manual browsing.

## Limitations seen in this test

1. One source and one day. Repeatability across days is not measured yet. The sitemap shows daily batches from 2 to 10 Dec (15–234 deals a day), but that is DealOasis's history, not our repeated run.
2. The category mix depends on what DealOasis posts. Today was fashion-heavy: 68 of 130 after mapping.
3. "Was" prices are the retailer's own claims. The discount is not independently verified history.
4. The category mapping is keyword-based and may misfile some items. Two errors were caught and fixed during the test.
5. The ranking rules (≥30% discount, AED 30–5,000, category weights) are a demonstration and need tuning to Ahmad's buying criteria.
