# Scoring model (final)

Every record gets two independent scores from 0 to 100. Missing information never adds points. A high Deal Score cannot make up for low confidence, because both thresholds must be met.

## Deal Score: weights (initial weights kept, see why below)

| Component | Weight | Points |
|---|---|---|
| Price advantage vs comparable retailers | 30 | With a comparable: 50 + 2.5 × % cheaper than the best other price (×0.7 if the match is only probable). Without one: retailer-claimed discount, capped at 40 points (50% claimed = 40). |
| Discount quality + AED saving | 20 | Half from the claimed % (10%→0, 50–70%→100, falling 4 points per percentage point above 70), half from log10 of the AED saving (AED 10→33, 100→67, 1,000→100). |
| Product and brand desirability | 15 | Brand tier (1→100, 2→60, 3→20, unknown→0) × 0.7, plus DealOasis community votes (log scale to 400) × 0.3. No votes = 0. |
| Commercial / resale potential | 15 | 0.4 × price band + 0.4 × category resale fit + 0.2 × brand tier. Price band: AED 50–1,500 = 100, 1,500–3,000 = 60, 30–50 = 50, above 3,000 = 25; −15 for sized fashion or sportswear. Category resale fit (a judgement): perfume 100, electronics 95, laptops 90, beauty 85, phones 85, appliances 75, sportswear 70, fashion 60, home 40. Round-5 rules adjust these: shoes, bags and watches 75; sized apparel 30; balls 25; kids items −30 on the band; niche designer items over AED 1,000 have the band capped at 20; perfume with no ml −40. |
| Relevance / promotion fit | 10 | 0.7 × priority-category weight + 0.3 × image loads (100) or not (0). |
| Availability / practicality | 10 | Price matched at the retailer and in stock: 100. Matched, no stock field: 80. Centrepoint listing says in stock: 70. Retailer blocks checks: 15. Otherwise: 30. |

## Data Confidence: weights (initial weights kept)

| Component | Weight | Points |
|---|---|---|
| Current price verified at the retailer | 25 | Re-check match: 100. Retailer price read today but lower than the source: 90. Morning match only: 85. Centrepoint listing price, product page not opened: 60. Otherwise: 0. |
| Exact product and variant identified | 20 | Brand 40 + code/SKU 30 + defining variant attribute 30 (15 if none is needed). −10 for sized items. +10 if the retailer page brand matches. |
| URL and identity consistency | 15 | Valid URL 40 + domain matches the retailer 30 + retailer page title overlaps the record (≥0.6: 30, ≥0.4: 15). |
| Image consistency | 10 | Image URL loads 50 + same image or product ID on the retailer page 50 (Centrepoint listing: 25). |
| Availability evidence | 10 | Retailer page: 100. Centrepoint listing flag: 70. Aggregator claim only: 20. DealOasis always says InStock. |
| Source freshness | 10 | Checked within 8 h: 100, within 24 h: 70, else 40. −20 if posted Dec 8–9, −40 if older. |
| Price comparison quality | 10 | Exact comparable: 100. Probable: 50. Retailer-claimed "was" only: 15. Nothing: 0. |

If the retailer page title looks like a different product, confidence is capped at 50.

## Thresholds

- TOP: 80/80 and a real comparable price
- GOOD: 72/75
- REVIEW: deal score ≥ 50

## Why these settings

These are measured results, all in FILTER_OPTIMIZATION_RESULTS.md and OPTIMIZATION_TEST_LOG.md:
- Every alternative weighting (W1 to W5) that gives retailer-claimed discounts more room raised the false-positive rate. It went from 25% to 44–61%, and some items reached TOP DEAL on retailer claims alone. So the initial 30% price-advantage weight with a 40-point cap on claimed discounts stays. That is why TOP requires a real comparable price.
- The Round-5 rules cut false positives in the GOOD set from 12 to 8 at the 70/70 thresholds.
- Raising GOOD to 72/75 cut them to 4 of 33, while keeping a shortlist of 32.
- 75/75 gave 100% precision, but only 12 items and 14% recall, which is too narrow for a daily Instagram list.

## Brand tiers are a judgement

The brand-tier list in `scripts/identity.py` is an analyst judgement of brand recognition in the UAE. It is not measured popularity. Change it in one place if Dubai Online disagrees.
