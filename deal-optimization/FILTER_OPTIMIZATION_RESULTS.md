# Filter optimization results

All configurations ran against the same 582 real records (416 deal records) collected on December 10, 2026. Full tables are in OPTIMIZATION_TEST_LOG.md. Raw outputs are in `results/`.

**How precision was measured.** Precision and false-positive rates use **analyst labels, which are judgements, not measured data**. All 416 deal records were labelled G (genuinely good), M (misleading or weak) or I (insufficient evidence) in `data/analyst_labels.csv` *before* the configurations were compared: G 86, M 319, I 11.

Because the labels were set by one analyst, and the configs were tuned against the same day's data, the precision figures below are probably optimistic for future days.

## Summary

| Round | Best config | Shortlist | Price verified | Precision (judgement) | False positives (judgement) |
|---|---|---|---|---|---|
| 1. Baseline (existing `daily_workflow` logic), morning 130 | baseline | 10 | 10/10 | 40% | 60% |
| 1. Baseline, full 416 | baseline | 10 | 5/10 | 30% | 70% |
| 2. Filters (W0 scoring) | balanced | 48 | 48/48 | 70.8% | 25.0% |
| 3. Weights | W0 (initial) | 48 | 48/48 | 70.8% | 25.0% |
| 5. Error fixes, iteration 2 | R5b-A (W0 + rules) | 44 | 44/44 | 77.3% | 18.2% |
| 6. Thresholds (**FINAL**) | W0 + rules, GOOD 72/75 | **32** | **32/32, re-checked again at 13:55–13:58** | **87.5%** | **12.5%** |

## Round 1: baseline

The existing workflow took the top 15 by claimed discount, then shortlisted 10.

On the full set it was led by claims of 70–83% off: Namshi dresses, a Noon mouse, and an adidas swimsuit at AED 33. Only 3 of its 10 picks were judged genuinely good. Half of its candidates could not be verified, because they were on domains that block checks or their prices had changed.

## Round 2: filter strictness

| Filter | Rule differences | Passed Stage A | G kept by Stage A | Shortlist precision |
|---|---|---|---|---|
| strict | min 30% / AED 50, rejects blocked domains and any flag | 198 | 67.4% | 71.7% |
| balanced | min 20% / AED 25, rejects broken images, blocked domains go to REVIEW | 359 | 98.8% | 70.8% |
| permissive | min 10%, no image rule | 405 | 100% | 70.8% |

Strict filtering did **not** improve precision. It only threw away a third of the good deals, including genuine electronics deals on blocked domains, which belong in REVIEW, not REJECT. **Balanced was chosen.** The quality work belongs in scoring, not in hard filters.

## Round 3: weights

Moving weight towards discounts, commerce or desirability made results worse every time:
- W1 (claimed-discount cap 60): 53% precision
- W2 (commercial): 48%
- W3 (discount-led): 36%
- W4 (desirability): 58%
- W5 (votes ignored): 53%

W1 and W3 let items reach TOP DEAL on retailer claims alone. **W0, the initial weights, was best (70.8%).**

## Round 4: verification

- 407 retailer checks: 289 matched the price, 12 had changed (11 now cheaper, 1 dearer), 1 out of stock, 15 had no machine-readable price (Carrefour), and 90 could not be checked (88 on blocked domains were not requested, 1 got a 403, 1 got no response).
- Final re-check of the shortlist: 32/32 matched.
- See VERIFICATION_RESULTS.csv.

## Round 5: error analysis and fixes

The remaining false positives were:
- sized clothing (Michael Kors, DKNY, Levi's, Tommy jackets and tees, hoodies)
- kids items
- a football
- Reef perfumes with no size
- niche luxury over AED 1,000 (Balenciaga, Self-Portrait)

A bug was also found: `sized_item` was computed after the commercial component.

Fixes:
- the R5 rules
- the bug fix
- sized-apparel resale fit set to 30

Effect: false positives dropped from 25.0% to 18.2%, and precision rose from 70.8% to 77.3%.

The false negatives were moderate 25–35% sneaker discounts and blocked-domain electronics (GoPro, Bose, Anker, Philips IPL). They correctly land in REVIEW: 56 G-labelled records are in REVIEW, 19 of them on blocked domains.

## Round 6: thresholds and sensitivity

| GOOD threshold (W0 + rules) | Shortlist | Precision |
|---|---|---|
| 70/70 | 44 | 77.3% |
| **72/75** | **32** | **87.5%** |
| 75/75 | 12 | 100% |

72/75 was chosen. 12 items with 14% recall is too thin for a daily list.

Sensitivity test: each weight moved ±5 points, and the GOOD threshold moved ±2, giving 15 variants.
- Shortlist size ranged from 20 to 42.
- Jaccard overlap with the chosen shortlist ranged from 0.62 to 0.91.
- **Ranks 1–20 appeared in all 15 variants.** This is the stable core, and every one of them is labelled G.
- Ranks 21–32 appeared in 8–13 of 15. These are borderline, and all 4 M items are in this group.

## TOP DEAL threshold

TOP needs a deal score of 80 or more, confidence of 80 or more, **and a real comparable price**. No record qualified, because there is no comparable price data.

Without that last rule, W1 and W3 produced 26 or more "TOP" deals based only on retailer "was" prices. 80/80 can't be validated until comparable prices exist, so it was kept as an untested ceiling.
