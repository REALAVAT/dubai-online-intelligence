# Perfume source investigation: why all 8 qualified perfumes come from Centrepoint

Written Thursday, Dec 10, 2026, 6:07 PM Dubai time (UTC+4). Read-only analysis of existing data plus a small, polite scan of public DealOasis deal pages. Script: [ranking_strategy_comparison.py](ranking_strategy_comparison.py) and [dealoasis_perfume_scan.py](dealoasis_perfume_scan.py).

## Conclusion

**The result reflects our source coverage, not the UAE market.** We collected perfume data from exactly one retailer's own listing (Centrepoint). Every other retailer reached us only through DealOasis. DealOasis has no beauty or fragrance category, and the window we used (its newest 330 deals) happened to contain only 6 perfume-like deals. A test on 297 older DealOasis deals found 18 more perfume-like deals from Faces, Carrefour, Reef Perfumes and Al Majed Oud, and **one of them (a Lancôme perfume at Faces) passes every existing quality gate**, so non-Centrepoint perfume deals exist and our collection window missed them. The market for perfume is clearly much larger than Centrepoint (see "Evidence about the market"). What the data does show is that Centrepoint genuinely had 8 verified perfume discounts today. Whether those are the *best* perfume deals in the UAE is **unknown**, because no other perfume retailer was collected and no independent price comparison exists.

## 1. Every perfume-like record in the 582-record universe (34 records)

| Retailer | Source | Pipeline result | Why | Records |
|---|---|---|---|---|
| Centrepoint | Centrepoint public listing | GOOD DEAL | qualified | 8 |
| Faces | DealOasis (Dec 8) | REVIEW | perfume size/concentration not stated - cannot compare or explain the offer | 2 |
| Centrepoint | Centrepoint public listing | REVIEW | price changed today (morning AED 332, now AED 400) | 1 |
| Carrefour | DealOasis (Dec 8) | REJECT | image URL broken or not an image; verification: no_machine_readable_price | 1 |
| Sharaf DG | DealOasis (Dec 10) | REJECT | deal score 44.7 below 50 - not attractive enough; retailer blocks automated checks; verification: not_requested_domain_blocked_today | 1 |
| Centrepoint | Centrepoint public listing | REJECT | not a deal (no reduced price shown) | 16 |
| Centrepoint | Centrepoint public listing | REJECT | not a deal (no reduced price shown); perfume size/concentration not stated - cannot compare or explain the offer | 3 |
| Reef Perfumes | DealOasis (Dec 10) | REVIEW | score 62.1 / confidence 86.5 below the GOOD DEAL thresholds | 2 |

Reading the table:
- Centrepoint has 28 perfume-like records (27 classified Perfume plus one body-mist item classified Other), all from its public listing. Of the 27 perfumes, 9 had a reduced price (33%); 8 qualified and 1 is REVIEW because its price rose during the day (AED 332 to AED 400). The other 18 perfumes (and the body mist) are full-price items and were rejected as "not a deal" (this is correct: they are not discounts).
- Outside Centrepoint there are only 6 perfume-like records, **none qualified**, for four different reasons: Sharaf DG blocks automated price checks (and the deal also scored 44.7); Carrefour's price is not machine-readable and its image link is broken; two Faces records (titled "Reef Perfumes Reef 41/42") score 71.1, which is 0.9 below the qualification threshold of 72, and the title has no size or concentration; two Reef Perfumes "bundle" records were labelled *Fashion* by the category rules, are verified at the retailer, but score only 62.1.
- So the qualification outcome is not a verdict on perfume at those retailers. It reflects how little we could collect and verify there.

## 2. How the Centrepoint perfumes were collected, and the sampling limit

- The Centrepoint listing used was exactly 3 public pages already permitted in the feasibility test: beauty and personal care pages 1 and 2 (84 items each) and men's shoes page 1. Centrepoint reports 6,543 items in beauty and personal care across 78 pages, so we looked at **168 of 6,543 (2.6%)**, in the site's default order, not a random sample.
- Those 168 beauty items contained 27 perfumes. The perfume share of Centrepoint's *whole* catalogue is unknown.
- At Centrepoint, perfume discounts are unusually large: median claimed discount of reduced perfumes is **57%** (9 items), against 31% for fashion, 30% for sportswear and 29% for beauty. These are the retailer's own "was" prices and cannot be confirmed as real market prices. That is a reason for caution, not a reason to discard the deals.

## 3. Does DealOasis list perfume deals from other retailers?

- **DealOasis has no beauty or perfume category.** Its sitemap lists category pages for electronics, supermarkets, food, fashion, sports and home only, and its retailer landing pages cover Amazon, Noon, Namshi, Carrefour, Sharaf DG, Centrepoint, Brands For Less, Jashanmal, Farfetch, Adidas, Nike, Sun & Sand, ACE and similar. No perfume or beauty specialist has a landing page.
- In the 330 DealOasis deals already analysed, perfume-like deals were: Faces 2, Reef Perfumes 2 (bundles that the category rules labelled Fashion), Carrefour 1, Sharaf DG 1. None was from Centrepoint (DealOasis's 15 Centrepoint deals today are watches, bags, sunglasses and similar; 0 perfume).
- **New scan today:** I read 297 further DealOasis deal pages (sitemap positions 331 to 630, newest first after the 330 already used; robots.txt allows /deal/; one request every 5 seconds, no retries, no blocks, no raw HTML kept). Retailers seen: Sun & Sand Sports 33, Lulu 33, Sharaf DG 32, Jashanmal 31, Levelshoes 27, Amazon 18, Carrefour 18, Centrepoint 16, Noon 13, Brands For Less 13, Danubehome 11, Almajedoud 9, Ounass 9, Azadea 8, Puma 7, Farfetch 5, Mumzworld 4, Faces 4, Reef Perfumes 2,  1, Virgin Megastore 1, Nike 1, ACE 1. Categories: Fashion 135, Electronics 41, Home & Garden 40, General 39, Supermarkets 36, Food 4, Sports 1, Entertainment 1. Perfume-like deals found: **18** (Reef Perfumes: Eid Al Etihad Bundle; Faces: Reef Perfumes Arab Obiah; Faces: Reef Perfumes Reef 27; Faces: Reef Perfumes Reef 33; Almajedoud: Al Majed Oud Reed Diffuser Ruby from Pre; Almajedoud: Al Majed Oud A fragrant gift; Almajedoud: Al Majed Premium Oud Oil 3ml; Almajedoud: Al Majed Oud The Private from Legacy Col; Almajedoud: Al Majed Oud Classic Gift Set (Noir 150m; Almajedoud: Al Majed Oud Nagland From Legacy Collect; Almajedoud: Al Majed Oud Oil - 6 ml; Almajedoud: Small black leather gift box (Al Majed m; Almajedoud: Al Majed Oud Sahara Rose From Legacy Col; Carrefour: Montblanc Explorer Eau de Parfum - 100ml; Carrefour: Rasasi Hawas Ice Edp 100ml for Men; Carrefour: Gucci Flora Gorgeous Gardenia Eau De Par; Reef Perfumes: Royal Night Perfume; Faces: Lancôme Trésor Midnight Rose Eau de Parf). Beauty or personal-care deals found by keyword: **6**.
- Total DealOasis pages checked for perfume: 627. Perfume-like deals among them: 24 (3.8%).
- Conclusion: **DealOasis does list perfume deals from other retailers** (Faces, Carrefour, Reef Perfumes, Al Majed Oud, Sharaf DG), including major brands (Lancôme, Gucci, Montblanc). They are rare (about 3.8% of pages checked, keyword match, including some non-perfume items such as diffusers and gift boxes) and mostly sit in the older part of its feed (posted Dec 3 to 6), outside the newest 330 deals we had used. Section 4 tests whether they would have qualified.

## 4. Counterfactual: would the other-retailer perfume deals have qualified?

I tested the perfume-like deals from the 297 extra DealOasis pages with the **same pipeline and the same FINAL configuration**, in an isolated copy of the deal-optimization folder (the originals were not touched; copy steps in [counterfactual/](counterfactual/)). Steps: re-read the 18 DealOasis pages, check each price on the retailer's own product page (one GET each, 5 s apart; Carrefour returned no machine-readable price), check images, then score. **Reproducibility check: the 582 existing records scored identically in the copy (0 changes in Deal Score, confidence or classification).**

| Product | Retailer | Posted | AED now / was (claimed off) | Deal Score | Confidence | Result | Why / flag |
|---|---|---|---|---|---|---|---|
| Lancôme Trésor Midnight Rose Eau de Parfum | Faces | 3 December | 227.5 / 455 (50.0%) | 77.5 | 83.5 | GOOD DEAL | perfume size/concentration not stated - cannot compare or explain the offer |
| Reef Perfumes Reef 27 | Faces | 6 December | 199.5 / 399 (50.0%) | 71.1 | 83.5 | REVIEW | perfume size/concentration not stated - cannot compare or explain the offer |
| Reef Perfumes Reef 33 | Faces | 6 December | 199.5 / 399 (50.0%) | 71.1 | 83.5 | REVIEW | perfume size/concentration not stated - cannot compare or explain the offer |
| Gucci Flora Gorgeous Gardenia Eau De Parfu | Carrefour | 6 December | 363.62 / 727.24 (50.0%) | 70.5 | 34.0 | REJECT | image URL broken or not an image |
| Montblanc Explorer Eau de Parfum - 100ml | Carrefour | 6 December | 189 / 408 (53.7%) | 69.8 | 34.0 | REJECT | image URL broken or not an image |
| Al Majed Oud Sahara Rose From Legacy Colle | Almajedoud | 6 December | 349 / 698 (50.0%) | 67.0 | 70.0 | REVIEW | brand unknown |
| Al Majed Oud Nagland From Legacy Collectio | Almajedoud | 6 December | 317 / 634 (50.0%) | 66.8 | 70.0 | REVIEW | brand unknown |
| Eid Al Etihad Bundle | Reef Perfumes | 6 December | 325 / 1448 (77.6%) | 66.7 | 84.5 | REVIEW | claimed discount 77.6% above 75% - treat as unreliable |
| Al Majed Oud The Private from Legacy Colle | Almajedoud | 6 December | 288 / 576 (50.0%) | 66.7 | 67.8 | REVIEW | brand unknown |
| Al Majed Oud Classic Gift Set (Noir 150ml  | Almajedoud | 6 December | 298 / 596 (50.0%) | 66.7 | 70.0 | REVIEW | brand unknown |
| Al Majed Oud Reed Diffuser Ruby from Prest | Almajedoud | 6 December | 249 / 498 (50.0%) | 66.5 | 70.0 | REVIEW | brand unknown |
| Reef Perfumes Arab Obiah | Faces | 6 December | 49.5 / 99 (50.0%) | 66.0 | 83.5 | REVIEW | perfume size/concentration not stated - cannot compare or explain the offer |
| Royal Night Perfume | Reef Perfumes | 5 December | 124 / 399 (68.9%) | 65.3 | 48.5 | REJECT | price rose at retailer (AED 124.95 vs listed 124) - deal expired or inconsistent |
| Al Majed Oud A fragrant gift | Almajedoud | 6 December | 265 / 530 (50.0%) | 64.2 | 69.0 | REVIEW | brand unknown; perfume size/concentration not stated - cannot compare or explain the offer |
| Rasasi Hawas Ice Edp 100ml for Men | Carrefour | 6 December | 95 / 199 (52.3%) | 62.4 | 34.0 | REJECT | image URL broken or not an image |
| Al Majed Oud Oil - 6 ml | Almajedoud | 6 December | 345 / 690 (50.0%) | 55.3 | 67.0 | REJECT | category not relevant (Other (grocery / consumables)) |
| Small black leather gift box (Al Majed med | Almajedoud | 6 December | 349 / 698 (50.0%) | 55.3 | 67.0 | REJECT | category not relevant (Other (grocery / consumables)) |
| Al Majed Premium Oud Oil 3ml | Almajedoud | 6 December | 288 / 576 (50.0%) | 55.0 | 67.0 | REJECT | category not relevant (Other (grocery / consumables)) |

Result: **1 GOOD DEAL, 10 REVIEW, 7 REJECT.**
- The one qualifier is Lancome Tresor Midnight Rose EDP at Faces (price re-verified at faces.ae at 6:03 PM, still AED 227.5). If it were added to the 32, its Deal Score 77.5 / confidence 83.5 would rank it **#4 under S1 and #2 under S2 and S3** (it would not change the three strategies' relative merits). Nothing was added: source data and the published shortlist are unchanged.
- Near misses: Faces Reef 27, Reef 33 and Arab Obiah (66 to 71.1) lack a stated size; Al Majed Oud items (about 64 to 67) have unknown brand and confidence of 68 to 70; the Reef Eid bundle's claimed 77.6% discount is flagged unreliable.
- Carrefour's Gucci Flora (70.5), Montblanc Explorer (69.8) and Rasasi Hawas Ice (62.4) were **rejected only because Carrefour's price cannot be read automatically and its image link is broken**, so their quality is unknown rather than poor.
- Caution: 14 of the 18 candidates show exactly 50% off (the "was" price is exactly double). That pattern suggests a store-wide mark rather than independent price history. These deals are 4 to 7 days old (posted Dec 3 to 6), but their prices still matched at the retailers today.
- Meaning: **the market has other retailers' perfume deals, and a wider DealOasis window would have surfaced at least one.** The all-Centrepoint result is a coverage and window effect.

## 5. Evidence about the market (saved evidence only; nothing collected from Greedy, Pricena, Sasta or Fynds)

- Greedy.ae states in its own /llms.txt that it lists **17,519 fragrances** and 14,136 makeup and 11,903 skincare products across 39 UAE retailers. Its deals page on Dec 10 showed price drops at Gold Apple, Armani Beauty, Samawa, Sharaf DG, Amazon and others, none of which we collect. (Source: aggregator-research/AGGREGATOR_RESEARCH.md, read once this morning. Greedy's terms forbid scraping, so none of its data is used.)
- Faces UAE (a large beauty and perfume retailer) answers plain requests with HTTP 200 and has product price data in page JSON-LD (tested in Phase 1), but it was **not part of today's collection**. Its terms have not been read yet. Sephora UAE returned HTTP 403 in Phase 1 and was not bypassed. Other perfume sellers (Paris Gallery, Gold Apple, Ounass, Namshi, Amazon, Noon) were not collected as retailers' own listings.
- Taken together: perfume and beauty clearly exist at many UAE retailers with deep catalogues; our pipeline saw one.

## 6. What remains uncertain

- Whether Centrepoint's 8 perfumes are good against the wider market. No comparable price at any other retailer was found for any of them, and the "was" prices are retailer claims with unusually high discounts.
- Whether the 50% "was" prices on 14 of the 18 other-retailer candidates are real. Exactly half price on that many items looks like a store-wide mark rather than independent history, so the one qualifying Lancôme deal is also unproven against the market.
- How many more perfume deals sit in the 486 DealOasis deals we have not read (older than Dec 2) or at retailers we do not collect.
- How representative the first 2 Centrepoint beauty pages are of its full perfume range.
- Everything here is one day of data.

## 7. What would resolve it (suggestions only; nothing was started)

0. Widen the DealOasis window (the pipeline used the newest 330 of 1,113 deals) so perfume deals posted a few days earlier are not missed; the check in section 4 shows this alone recovers one qualifying deal.
1. Read Faces UAE's terms and robots.txt; if permitted, collect its perfume listing pages the same way as Centrepoint.
2. Confirm whether more Centrepoint listing pages (beyond the 3 already used) may be collected, to measure the whole perfume range rather than 2.6% of the beauty category.
3. Ask Greedy for written permission to use its price history (free to ask); this is the only identified source of independent perfume price comparisons.
4. A separate category-page discovery test was run today in parallel by another task (README, commit cacdedc). Its summary reports 16 perfume GOOD deals from retailer category pages, with Centrepoint supplying 62% of that test's deals. That is consistent with section 2: reading a retailer's own listing yields many Centrepoint perfumes, and it does not by itself widen the retailer mix. I did not review its data.
5. Re-run the same funnel after each addition and compare the retailer mix. Do not judge perfume coverage again from a single retailer.
