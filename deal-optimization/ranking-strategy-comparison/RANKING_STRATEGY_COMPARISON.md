# Ranking strategy comparison: original vs category-priority vs accessories-as-medium

Thursday, Dec 10, 2026, 6:07 PM Dubai time (UTC+4). Same 32 qualified deals, same Deal Scores, same Data Confidence, same thresholds, same source data. **No ranking, score or threshold was changed**; the published category-priority files are untouched. Script: [ranking_strategy_comparison.py](ranking_strategy_comparison.py). Per-product CSV: [RANKING_STRATEGY_COMPARISON.csv](RANKING_STRATEGY_COMPARISON.csv). Perfume findings: [PERFUME_SOURCE_INVESTIGATION.md](PERFUME_SOURCE_INVESTIGATION.md).

## 1. Verdict

**Recommended strategy: S3 (+2 / +1, with ordinary watches, bags and sunglasses treated as medium priority).** It is supported by the data, but the margin is small, and the bigger problem is not the ranking rule but how little we collect (section 8).

Evidence, all computed from the 32 deals:
1. **S3 keeps every strong deal on the daily top-20 list.** Its top 20 contains exactly the same 20 products as the original (S1), only reordered (20 of 20 shared). S2 replaces one of them (Ray-Ban Jack, Deal Score 74.2, confidence 88.5) with Guess 1981 Los Angeles EDT (72.3).
2. **S3 does not promote a marginal deal into the top 20.** Guess 1981 Los Angeles EDT has Deal Score 72.3, and the pipeline itself flags its claimed 78.1% discount as unreliable. S2 puts it in the top 20 (27th to 20th); S3 leaves it at 21st.
3. **S3 costs less quality than S2.** Top-10 average Deal Score: S1 76.68, S2 76.32, S3 76.49. Lower-scored items placed above higher-scored ones by 1.0 point or more: S2 27 pairs, S3 13 pairs; the largest such gap is 2.0 points in S2 and 1.6 in S3.
4. **S3 still gives priority categories visibility.** Priority-tier items in the top 10: S1 4, S2 7, S3 6 of 10. Footwear in the top 10: S1 2, S2 0, S3 0.
5. **Data Confidence does not suffer.** Top-10 average confidence: S1 87.6, S2 88.6, S3 88.3.

Where S3 is weaker: Lacoste 2011218 watch (identity only "probable", confidence 82.5, the lowest in the list) stays near the top (S3 rank 2, S2 rank 5), and the choice to treat watches, bags and sunglasses as "lifestyle" rather than "fashion" is a judgement about Ahmad's priorities. Nothing in this data shows that these accessories sell better or worse than perfume or electronics (demand, popularity and profit are not in the data and were not invented). If Ahmad wants all fashion accessories low, S2 is an acceptable alternative: the measured cost is small (see section 5).

What none of the three strategies fixes: **Centrepoint holds 60% / 70% / 70% of the top 10** in S1 / S2 / S3, and all 8 perfumes come from it. Section 7 and the perfume file explain why this is a coverage effect.

## 2. How the test was run and validated

- Sort key for every strategy: Deal Score + bonus, ties broken by Data Confidence and then the original rank. The bonus is used only for sorting; it never appears in a score. S1 bonus 0; S2 tier A +2, B +1, C 0; S3 same as S2 except watches, bags and sunglasses move from C to B (7 deals: Lacoste watch, 3 Guess watches, Guess LUA bag, Under Armour duffel, Ray-Ban Jack sunglasses).
- Tier rules are the same as the published category-priority work (re-implemented in this script, because running the original script would overwrite its files).
  - PASS: same 32 deals in all three strategies
  - PASS: Deal Score and Data Confidence are read once from FINAL_DEAL_SHORTLIST.csv and are identical in every strategy (the bonus is only in the sort key)
  - PASS: S1 order equals the published original rank 1..32
  - PASS: S2 order equals the published REVISED_DAILY_SHORTLIST.csv order
  - PASS: S2 tiers equal the published priority_tier column
  - PASS: S2 Deal Score and confidence equal the published revised file
  - PASS: pairwise recomputation of every rank (different algorithm from sorting) is identical for all 3 strategies
  - PASS: every strategy gives 32 distinct ranks
  - PASS: S3 differs from S2 only for watches, bags and sunglasses
- Independent recomputation: each rank was recomputed by counting how many deals beat it (a different algorithm from sorting) and matched in all three strategies.
- Strong deal (evidence): in the original top 20 (these stayed in the list under all 15 scoring variations tested earlier), price re-verified at the retailer, confidence of at least 83 (the Lacoste watch, at 82.5, therefore does not count as strong), and analyst label G. The analyst label is a **same-day judgement by the pipeline's analyst, not measured data**. 19 of 32 deals meet it.
- Weaker or marginal deal (evidence): analyst label M or W (judgement), or Deal Score below 73, or the pipeline flag "claimed discount above 75%, treat as unreliable", or identity only "probable". Four deals carry label M: Michael Kors jacket (24th), Nike football (28th), Levi's 555 (29th), Michael Kors trench coat (32nd).

## 3. Side-by-side summary

| Measure | S1 Original | S2 Current +2/+1 | S3 Accessories medium |
|---|---|---|---|
| Top 10: average Deal Score | 76.68 | 76.32 | 76.49 |
| Top 10: average Data Confidence | 87.6 | 88.6 | 88.3 |
| Top 10: lowest Deal Score / lowest confidence | 75.8 / 82.5 | 74.8 / 82.5 | 74.9 / 82.5 |
| Top 20: average Deal Score | 75.71 | 75.61 | 75.71 |
| Top 20: average Data Confidence | 87.95 | 88.1 | 87.95 |
| Top 20: lowest Deal Score / lowest confidence | 74.2 / 82.5 | 72.3 / 82.5 | 74.2 / 82.5 |
| All 32: average Deal Score / confidence | 74.55 / 88.0 | 74.55 / 88.0 | 74.55 / 88.0 |
| Top 10: perfume / electronics+phone accessories | 3 / 1 | 5 / 2 | 4 / 2 |
| Top 10: fashion+sportswear (source categories) | 6 | 3 | 4 |
| Top 10: footwear | 2 | 0 | 0 |
| Top 20: fashion+sportswear / footwear | 11 / 6 | 10 / 6 | 11 / 6 |
| Top 10: largest retailer (share) | Centrepoint 60% | Centrepoint 70% | Centrepoint 70% |
| Top 20: largest retailer (share) | Centrepoint 55% | Centrepoint 55% | Centrepoint 55% |
| All 32: largest retailer (share) | Centrepoint 43.8% | Centrepoint 43.8% | Centrepoint 43.8% |
| HHI top 10 / top 20 / all 32 (1.0 = one retailer) | 0.42 / 0.38 / 0.291 | 0.54 / 0.38 / 0.291 | 0.54 / 0.38 / 0.291 |
| Distinct retailers top 10 / top 20 / all 32 | 4 / 5 / 5 | 3 / 5 / 5 | 3 / 5 / 5 |
| Same retailer holds a majority (more than 50 %) | top 10: YES, top 20: YES, top 32: no | top 10: YES, top 20: YES, top 32: no | top 10: YES, top 20: YES, top 32: no |
| Top 10 members shared with S1 / top 20 shared with S1 | 10 / 20 | 7 / 19 | 8 / 20 |
| Strong deals pushed down (any place) | 0 | 8 | 9 |
| Strong deals pushed out of top 10 / out of top 20 | - | 3 / 1 | 2 / 0 |
| Total places lost by strong deals (sum of rank drops) | - | 37 | 29 |
| Weaker / marginal deals promoted (any place) / into top 20 | - | 1 / 1 | 3 / 0 |
| Lower-Deal-Score items placed above higher ones: pairs / pairs with gap >= 1.0 / largest gap | 0 / 0 / 0 | 45 / 27 / 2.0 | 42 / 13 / 1.6 |

## 4. Each strategy in detail

### S1 Original (no bonus)

**Top 10**

| Rank | Product | Category / tier | Retailer | AED | Deal Score | Confidence | Old rank |
|---|---|---|---|---|---|---|---|
| 1 | Lacoste Mens 2011218 Multi Dial Watch 44 mm… | Fashion accessory: watch (non-smart) / - | Brands For Less | 545 | 77.8 | 82.5 | 1 |
| 2 | Guess Women's 40 MM Gold Chronograph Stainl… | Fashion accessory: watch (non-smart) / - | Centrepoint | 520 | 77.5 | 88.5 | 2 |
| 3 | Marshall Major V Wireless Headphone, Black | Earbuds / headphones / - | Lulu | 379 | 77.5 | 84.5 | 3 |
| 4 | Guess LUA SMALL Studded Hobo Shoulder Bag | Fashion accessory: bag / - | Centrepoint | 339 | 77.3 | 88.5 | 4 |
| 5 | Guess Men's 42MM Black Chronograph Silicone… | Fashion accessory: watch (non-smart) / - | Centrepoint | 637 | 76.5 | 88.5 | 5 |
| 6 | Paco Rabanne 1 Million Eau De Toilette - 20… | Perfume / - | Centrepoint | 329 | 76.3 | 91.5 | 6 |
| 7 | Nike Shox TL Women's Shoes | Footwear / - | Nike | 449 | 76.2 | 85.5 | 7 |
| 8 | Nike Zoom Vomero 5 Men's Shoes | Footwear / - | Nike | 399 | 76.0 | 83.5 | 8 |
| 9 | Elie Saab Le Parfum EDP Vaporisateur for Wo… | Perfume / - | Centrepoint | 239 | 75.9 | 91.5 | 9 |
| 10 | Versace Eros Pour Femme EDP Natural Spray f… | Perfume / - | Centrepoint | 259 | 75.8 | 91.5 | 10 |

**Top 20** (ranks 11-20 continue the table)

| Rank | Product | Category / tier | Retailer | AED | Deal Score | Confidence | Old rank |
|---|---|---|---|---|---|---|---|
| 11 | Anker MagGo Power Bank, 10000mAh, Black, A1… | Power bank / - | Lulu | 189 | 75.4 | 84.5 | 11 |
| 12 | ASICS Men's VERSABLAST 4 Running Shoes Black | Footwear / - | Sun & Sand Sports | 179 | 75.1 | 91.5 | 12 |
| 13 | Hugo Boss No.1 Eau de Toilette for Men - 10… | Perfume / - | Centrepoint | 129 | 74.9 | 91.5 | 13 |
| 14 | Calvin Klein Sheer Beauty Eau De Toilette f… | Perfume / - | Centrepoint | 99 | 74.8 | 91.5 | 14 |
| 15 | Nike Shox Ride 2 Men's Shoes | Footwear / - | Nike | 499 | 74.7 | 85.5 | 15 |
| 16 | Guess Seductive EDT Spray - 75 ml | Perfume / - | Centrepoint | 69 | 74.6 | 91.5 | 16 |
| 17 | Burberry Women's Brit EDP Spray - 100 ml | Perfume / - | Centrepoint | 189 | 74.6 | 91.5 | 17 |
| 18 | Nike Pegasus 42 Men's Road Running Shoes | Footwear / - | Nike | 399 | 74.6 | 83.5 | 18 |
| 19 | Nike Pegasus Premium Women's Road Running S… | Footwear / - | Nike | 599 | 74.5 | 83.5 | 19 |
| 20 | Ray-Ban Jack Geometric Sunglasses - 0RB3565 | Fashion accessory: sunglasses / - | Centrepoint | 464 | 74.2 | 88.5 | 20 |

|  | Top 10 | Top 20 | All 32 |
|---|---|---|---|
| Average Deal Score | 76.68 | 75.71 | 74.55 |
| Average Data Confidence | 87.6 | 87.95 | 88.0 |
| Source category | Fashion 6; Perfume & fragrances 3; Electronics 1 | Fashion 8; Perfume & fragrances 7; Sportswear & lifestyle 3; Electronics 1; Smartphones & accessories 1 | Fashion 17; Perfume & fragrances 8; Sportswear & lifestyle 5; Electronics 1; Smartphones & accessories 1 |
| Sub-category | Fashion accessory: watch (non-smart) 3; Perfume 3; Footwear 2; Earbuds / headphones 1; Fashion accessory: bag 1 | Perfume 7; Footwear 6; Fashion accessory: watch (non-smart) 3; Earbuds / headphones 1; Fashion accessory: bag 1; Power bank 1; Fashion accessory: sunglasses 1 | Footwear 11; Perfume 8; Fashion accessory: watch (non-smart) 4; Clothing 3; Fashion accessory: bag 2; Earbuds / headphones 1; Power bank 1; Fashion accessory: sunglasses 1; Sports equipment 1 |
| Retailers (count, share) | Centrepoint 6 (60.0%); Nike 2 (20.0%); Brands For Less 1 (10.0%); Lulu 1 (10.0%) | Centrepoint 11 (55.0%); Nike 5 (25.0%); Lulu 2 (10.0%); Brands For Less 1 (5.0%); Sun & Sand Sports 1 (5.0%) | Centrepoint 14 (43.8%); Nike 8 (25.0%); Sun & Sand Sports 5 (15.6%); Brands For Less 3 (9.4%); Lulu 2 (6.2%) |
| Largest retailer share / HHI | 60% / 0.42 | 55% / 0.38 | 43.8% / 0.291 |
| Identity exact / analyst label G (judgement) | 7 / 10 of 10 | 13 / 20 of 20 | 17 / 28 of 32 |

### S2 Current (+2 / +1)

**Top 10**

| Rank | Product | Category / tier | Retailer | AED | Deal Score | Confidence | Old rank |
|---|---|---|---|---|---|---|---|
| 1 | Marshall Major V Wireless Headphone, Black | Earbuds / headphones / A | Lulu | 379 | 77.5 | 84.5 | 3 |
| 2 | Paco Rabanne 1 Million Eau De Toilette - 20… | Perfume / A | Centrepoint | 329 | 76.3 | 91.5 | 6 |
| 3 | Elie Saab Le Parfum EDP Vaporisateur for Wo… | Perfume / A | Centrepoint | 239 | 75.9 | 91.5 | 9 |
| 4 | Versace Eros Pour Femme EDP Natural Spray f… | Perfume / A | Centrepoint | 259 | 75.8 | 91.5 | 10 |
| 5 | Lacoste Mens 2011218 Multi Dial Watch 44 mm… | Fashion accessory: watch (non-smart) / C | Brands For Less | 545 | 77.8 | 82.5 | 1 |
| 6 | Guess Women's 40 MM Gold Chronograph Stainl… | Fashion accessory: watch (non-smart) / C | Centrepoint | 520 | 77.5 | 88.5 | 2 |
| 7 | Anker MagGo Power Bank, 10000mAh, Black, A1… | Power bank / A | Lulu | 189 | 75.4 | 84.5 | 11 |
| 8 | Guess LUA SMALL Studded Hobo Shoulder Bag | Fashion accessory: bag / C | Centrepoint | 339 | 77.3 | 88.5 | 4 |
| 9 | Hugo Boss No.1 Eau de Toilette for Men - 10… | Perfume / A | Centrepoint | 129 | 74.9 | 91.5 | 13 |
| 10 | Calvin Klein Sheer Beauty Eau De Toilette f… | Perfume / A | Centrepoint | 99 | 74.8 | 91.5 | 14 |

**Top 20** (ranks 11-20 continue the table)

| Rank | Product | Category / tier | Retailer | AED | Deal Score | Confidence | Old rank |
|---|---|---|---|---|---|---|---|
| 11 | Guess Seductive EDT Spray - 75 ml | Perfume / A | Centrepoint | 69 | 74.6 | 91.5 | 16 |
| 12 | Burberry Women's Brit EDP Spray - 100 ml | Perfume / A | Centrepoint | 189 | 74.6 | 91.5 | 17 |
| 13 | Guess Men's 42MM Black Chronograph Silicone… | Fashion accessory: watch (non-smart) / C | Centrepoint | 637 | 76.5 | 88.5 | 5 |
| 14 | Nike Shox TL Women's Shoes | Footwear / C | Nike | 449 | 76.2 | 85.5 | 7 |
| 15 | Nike Zoom Vomero 5 Men's Shoes | Footwear / C | Nike | 399 | 76.0 | 83.5 | 8 |
| 16 | ASICS Men's VERSABLAST 4 Running Shoes Black | Footwear / C | Sun & Sand Sports | 179 | 75.1 | 91.5 | 12 |
| 17 | Nike Shox Ride 2 Men's Shoes | Footwear / C | Nike | 499 | 74.7 | 85.5 | 15 |
| 18 | Nike Pegasus 42 Men's Road Running Shoes | Footwear / C | Nike | 399 | 74.6 | 83.5 | 18 |
| 19 | Nike Pegasus Premium Women's Road Running S… | Footwear / C | Nike | 599 | 74.5 | 83.5 | 19 |
| 20 | Guess Men's 1981 Los Angeles EDT Spray - 10… | Perfume / A | Centrepoint | 75 | 72.3 | 91.5 | 27 |

|  | Top 10 | Top 20 | All 32 |
|---|---|---|---|
| Average Deal Score | 76.32 | 75.61 | 74.55 |
| Average Data Confidence | 88.6 | 88.1 | 88.0 |
| Source category | Perfume & fragrances 5; Fashion 3; Electronics 1; Smartphones & accessories 1 | Perfume & fragrances 8; Fashion 7; Sportswear & lifestyle 3; Electronics 1; Smartphones & accessories 1 | Fashion 17; Perfume & fragrances 8; Sportswear & lifestyle 5; Electronics 1; Smartphones & accessories 1 |
| Sub-category | Perfume 5; Fashion accessory: watch (non-smart) 2; Earbuds / headphones 1; Power bank 1; Fashion accessory: bag 1 | Perfume 8; Footwear 6; Fashion accessory: watch (non-smart) 3; Earbuds / headphones 1; Power bank 1; Fashion accessory: bag 1 | Footwear 11; Perfume 8; Fashion accessory: watch (non-smart) 4; Clothing 3; Fashion accessory: bag 2; Earbuds / headphones 1; Power bank 1; Fashion accessory: sunglasses 1; Sports equipment 1 |
| Retailers (count, share) | Centrepoint 7 (70.0%); Lulu 2 (20.0%); Brands For Less 1 (10.0%) | Centrepoint 11 (55.0%); Nike 5 (25.0%); Lulu 2 (10.0%); Brands For Less 1 (5.0%); Sun & Sand Sports 1 (5.0%) | Centrepoint 14 (43.8%); Nike 8 (25.0%); Sun & Sand Sports 5 (15.6%); Brands For Less 3 (9.4%); Lulu 2 (6.2%) |
| Largest retailer share / HHI | 70% / 0.54 | 55% / 0.38 | 43.8% / 0.291 |
| Identity exact / analyst label G (judgement) | 9 / 10 of 10 | 13 / 20 of 20 | 17 / 28 of 32 |

### S3 Accessories as medium (+2 / +1; watches, bags, sunglasses +1)

**Top 10**

| Rank | Product | Category / tier | Retailer | AED | Deal Score | Confidence | Old rank |
|---|---|---|---|---|---|---|---|
| 1 | Marshall Major V Wireless Headphone, Black | Earbuds / headphones / A | Lulu | 379 | 77.5 | 84.5 | 3 |
| 2 | Lacoste Mens 2011218 Multi Dial Watch 44 mm… | Fashion accessory: watch (non-smart) / B | Brands For Less | 545 | 77.8 | 82.5 | 1 |
| 3 | Guess Women's 40 MM Gold Chronograph Stainl… | Fashion accessory: watch (non-smart) / B | Centrepoint | 520 | 77.5 | 88.5 | 2 |
| 4 | Paco Rabanne 1 Million Eau De Toilette - 20… | Perfume / A | Centrepoint | 329 | 76.3 | 91.5 | 6 |
| 5 | Guess LUA SMALL Studded Hobo Shoulder Bag | Fashion accessory: bag / B | Centrepoint | 339 | 77.3 | 88.5 | 4 |
| 6 | Elie Saab Le Parfum EDP Vaporisateur for Wo… | Perfume / A | Centrepoint | 239 | 75.9 | 91.5 | 9 |
| 7 | Versace Eros Pour Femme EDP Natural Spray f… | Perfume / A | Centrepoint | 259 | 75.8 | 91.5 | 10 |
| 8 | Guess Men's 42MM Black Chronograph Silicone… | Fashion accessory: watch (non-smart) / B | Centrepoint | 637 | 76.5 | 88.5 | 5 |
| 9 | Anker MagGo Power Bank, 10000mAh, Black, A1… | Power bank / A | Lulu | 189 | 75.4 | 84.5 | 11 |
| 10 | Hugo Boss No.1 Eau de Toilette for Men - 10… | Perfume / A | Centrepoint | 129 | 74.9 | 91.5 | 13 |

**Top 20** (ranks 11-20 continue the table)

| Rank | Product | Category / tier | Retailer | AED | Deal Score | Confidence | Old rank |
|---|---|---|---|---|---|---|---|
| 11 | Calvin Klein Sheer Beauty Eau De Toilette f… | Perfume / A | Centrepoint | 99 | 74.8 | 91.5 | 14 |
| 12 | Guess Seductive EDT Spray - 75 ml | Perfume / A | Centrepoint | 69 | 74.6 | 91.5 | 16 |
| 13 | Burberry Women's Brit EDP Spray - 100 ml | Perfume / A | Centrepoint | 189 | 74.6 | 91.5 | 17 |
| 14 | Nike Shox TL Women's Shoes | Footwear / C | Nike | 449 | 76.2 | 85.5 | 7 |
| 15 | Nike Zoom Vomero 5 Men's Shoes | Footwear / C | Nike | 399 | 76.0 | 83.5 | 8 |
| 16 | Ray-Ban Jack Geometric Sunglasses - 0RB3565 | Fashion accessory: sunglasses / B | Centrepoint | 464 | 74.2 | 88.5 | 20 |
| 17 | ASICS Men's VERSABLAST 4 Running Shoes Black | Footwear / C | Sun & Sand Sports | 179 | 75.1 | 91.5 | 12 |
| 18 | Nike Shox Ride 2 Men's Shoes | Footwear / C | Nike | 499 | 74.7 | 85.5 | 15 |
| 19 | Nike Pegasus 42 Men's Road Running Shoes | Footwear / C | Nike | 399 | 74.6 | 83.5 | 18 |
| 20 | Nike Pegasus Premium Women's Road Running S… | Footwear / C | Nike | 599 | 74.5 | 83.5 | 19 |

|  | Top 10 | Top 20 | All 32 |
|---|---|---|---|
| Average Deal Score | 76.49 | 75.71 | 74.55 |
| Average Data Confidence | 88.3 | 87.95 | 88.0 |
| Source category | Fashion 4; Perfume & fragrances 4; Electronics 1; Smartphones & accessories 1 | Fashion 8; Perfume & fragrances 7; Sportswear & lifestyle 3; Electronics 1; Smartphones & accessories 1 | Fashion 17; Perfume & fragrances 8; Sportswear & lifestyle 5; Electronics 1; Smartphones & accessories 1 |
| Sub-category | Perfume 4; Fashion accessory: watch (non-smart) 3; Earbuds / headphones 1; Fashion accessory: bag 1; Power bank 1 | Perfume 7; Footwear 6; Fashion accessory: watch (non-smart) 3; Earbuds / headphones 1; Fashion accessory: bag 1; Power bank 1; Fashion accessory: sunglasses 1 | Footwear 11; Perfume 8; Fashion accessory: watch (non-smart) 4; Clothing 3; Fashion accessory: bag 2; Earbuds / headphones 1; Power bank 1; Fashion accessory: sunglasses 1; Sports equipment 1 |
| Retailers (count, share) | Centrepoint 7 (70.0%); Lulu 2 (20.0%); Brands For Less 1 (10.0%) | Centrepoint 11 (55.0%); Nike 5 (25.0%); Lulu 2 (10.0%); Brands For Less 1 (5.0%); Sun & Sand Sports 1 (5.0%) | Centrepoint 14 (43.8%); Nike 8 (25.0%); Sun & Sand Sports 5 (15.6%); Brands For Less 3 (9.4%); Lulu 2 (6.2%) |
| Largest retailer share / HHI | 70% / 0.54 | 55% / 0.38 | 43.8% / 0.291 |
| Identity exact / analyst label G (judgement) | 9 / 10 of 10 | 13 / 20 of 20 | 17 / 28 of 32 |


## 5. Which strong deals are pushed down, and which weaker deals are promoted

**S2 (current)**: 8 strong deals pushed down.

| Strong deal | Old rank | New rank | Left top 10 | Left top 20 | Lower-scored items placed above it | Largest Deal Score gap passed (pts) |
|---|---|---|---|---|---|---|
| Guess Women's 40 MM Gold Chronograph Stainl… | 2 | 6 |  |  | 3 | 1.7 |
| Guess LUA SMALL Studded Hobo Shoulder Bag | 4 | 8 |  |  | 4 | 1.9 |
| Guess Men's 42MM Black Chronograph Silicone… | 5 | 13 | yes |  | 8 | 1.9 |
| Nike Shox TL Women's Shoes | 7 | 14 | yes |  | 7 | 1.6 |
| Nike Zoom Vomero 5 Men's Shoes | 8 | 15 | yes |  | 7 | 1.4 |
| ASICS Men's VERSABLAST 4 Running Shoes Black | 12 | 16 |  |  | 4 | 0.5 |
| Nike Shox Ride 2 Men's Shoes | 15 | 17 |  |  | 2 | 0.1 |
| Ray-Ban Jack Geometric Sunglasses - 0RB3565 | 20 | 21 |  | yes | 1 | 1.9 |

Weaker or marginal deals promoted by S2:

| Promoted deal | Old rank | New rank | Entered top 10 | Entered top 20 | Why it counts as weaker or marginal (evidence) |
|---|---|---|---|---|---|
| Guess Men's 1981 Los Angeles EDT Spray - 10… | 27 | 20 |  | yes | Deal Score 72.3 < 73; pipeline flag: claimed discount 78.1% above 75% - treat as unreliable |

**S3**: 9 strong deals pushed down.

| Strong deal | Old rank | New rank | Left top 10 | Left top 20 | Lower-scored items placed above it | Largest Deal Score gap passed (pts) |
|---|---|---|---|---|---|---|
| Guess Women's 40 MM Gold Chronograph Stainl… | 2 | 3 |  |  | 0 | 0.0 |
| Guess LUA SMALL Studded Hobo Shoulder Bag | 4 | 5 |  |  | 1 | 1.0 |
| Guess Men's 42MM Black Chronograph Silicone… | 5 | 8 |  |  | 3 | 0.7 |
| Nike Shox TL Women's Shoes | 7 | 14 | yes |  | 7 | 1.6 |
| Nike Zoom Vomero 5 Men's Shoes | 8 | 15 | yes |  | 7 | 1.4 |
| ASICS Men's VERSABLAST 4 Running Shoes Black | 12 | 17 |  |  | 5 | 0.9 |
| Nike Shox Ride 2 Men's Shoes | 15 | 18 |  |  | 3 | 0.5 |
| Nike Pegasus 42 Men's Road Running Shoes | 18 | 19 |  |  | 1 | 0.4 |
| Nike Pegasus Premium Women's Road Running S… | 19 | 20 |  |  | 1 | 0.3 |

Weaker or marginal deals promoted by S3:

| Promoted deal | Old rank | New rank | Entered top 10 | Entered top 20 | Why it counts as weaker or marginal (evidence) |
|---|---|---|---|---|---|
| Guess Women's Gold Analog Leather Strap Wat… | 25 | 22 |  |  | Deal Score 72.6 < 73 |
| Guess Men's 1981 Los Angeles EDT Spray - 10… | 27 | 21 |  |  | Deal Score 72.3 < 73; pipeline flag: claimed discount 78.1% above 75% - treat as unreliable |
| Under Armour UA Undeniable 5.0 Duffel Bag (… | 30 | 26 |  |  | Deal Score 72.1 < 73 |

Reading this:
- In **both** S2 and S3 the footwear deals ranked 7th to 12th are pushed down: Nike Shox TL (7th to 14th), Nike Zoom Vomero 5 (8th to 15th) and ASICS Versablast 4 (12th to 16th in S2, 17th in S3). They fall because of the bonus given to priority items, and they stay inside the top 20. This is the category preference working as intended, at a cost of at most 1.6 Deal Score points per pass.
- S3 pushes down one more strong deal than S2 (9 against 8), but each by much less: the strong deals lose 29 places in total in S3 against 37 in S2, and only 2 of them leave the top 10 against 3.
- S2 additionally pushes three accessories down (Guess GW0422G2 watch from 5th to 13th, out of the top 10; Guess GW0558L2 and the Guess LUA bag by 4 places) and pushes the Ray-Ban out of the top 20. S3 limits accessory moves to 1 to 3 places.
- No deal with analyst label M is promoted in either strategy. The only promoted deals that could be called marginal are three with Deal Score 72.1 to 72.6 (Guess 1981 EDT in S2 and S3; the Guess gold leather watch and the Under Armour duffel in S3 only), and only S2 lifts one of them into the top 20.

## 6. Sensitivity to the bonus size (supplementary test, nothing adopted)

| Variant (tier A / tier B bonus) | Top-10 avg Deal Score | Tier-A items in top 10 | Footwear/clothing/sports items in top 10 | Centrepoint share of top 10 (%) | Largest Deal Score gap overtaken (pts) | Items in top 20 that were not in S1's top 20 | Strong deals pushed out of top 20 |
|---|---|---|---|---|---|---|---|
| S1 +0/+0 | 76.68 | 4 | 2 | 60 | 0 | 0 | 0 |
| +1 / +0.5 | 76.62 | 5 | 1 | 60 | 1.0 | 0 | 0 |
| S2 +2 / +1 | 76.32 | 7 | 0 | 70 | 2.0 | 1 | 1 |
| S3 +2 / +1, accessories B | 76.49 | 6 | 0 | 70 | 1.6 | 0 | 0 |
| +3 / +1.5 | 75.76 | 9 | 0 | 70 | 3.0 | 1 | 1 |
| +3 / +1.5, accessories B | 76.49 | 6 | 0 | 70 | 2.8 | 1 | 1 |
| +4 / +2 | 75.76 | 9 | 0 | 70 | 3.9 | 1 | 1 |

Larger bonuses do not help: +3 / +1.5 or +4 / +2 cost about 0.9 points of top-10 average Deal Score against S1 (0.6 against S2) and add only 2 more tier-A items, while letting items overtake others that score up to 3.9 points higher. A bonus of +1 / +0.5 changes one top-10 slot and never changes the top-20 membership. The +2 / +1 size sits at the point where the top 10 changes meaningfully while the largest overtake stays at 2.0 points or less.

## 7. Store concentration and data-quality tests

- **Does the same retailer dominate?** Yes, in the top 10 of all three strategies: Centrepoint holds 6 of 10 in S1 and 7 of 10 in S2 and S3. In the top 20 it holds 11 of 20 (55%) in all three strategies. Across all 32 it holds 14 (43.8%) in all three. The next largest retailer is Nike (8 of 32), then Sun & Sand Sports (5). The ordering rule changes only the top-10 share, from 60% to 70%; it does not change the top-20 or all-32 mix.
- **Why Centrepoint dominates is mostly how we collected.** Centrepoint is 267 of the 582 collected records (45.9%), because we ingested its public listing (252 rows). It produced 14 of the 32 qualified deals (43.8%), a qualification rate of 5.2% per record against 6.0% for all other retailers combined. In other words Centrepoint is **not** unusually good per record; it is over-represented because it is the only retailer whose own listing we read.
- **Live re-check today.** I re-read all 32 retailer product pages between 17:24 and 17:27 Dubai time (about 3.5 hours after the 1:55 PM check; one GET per page, 5 s apart, none blocked). **32 of 32 still match the shortlist price exactly** (32 identical to the AED), and availability reads "InStock x32". Data: [data/live_recheck_2026-12-10.csv](data/live_recheck_2026-12-10.csv).
- **Claimed discounts are the retailers' own "was" prices.** None of the 32 has an independent comparable price, so "price advantage versus market" remains unknown for every strategy. At Centrepoint the median claimed discount of reduced perfumes is 57%, about twice that of other categories there (fashion 31%, beauty 29%). Treat the perfume discounts as unproven bargains until compared elsewhere.
- **Identity.** Exact identity in the top 10: S1 7, S2 9, S3 9 of 10. The only top-10 deal in S3 with identity "probable" is the Lacoste watch.
- **Duplicates.** 33 records are classified GOOD DEAL in scored.csv; the shortlist has 32. Not on the shortlist: Marshall Major V Wireless Headphone, Brown (Lulu, 77.5). (a colour variant of a product already on the list; the pipeline keeps one variant per product).

## 8. Perfume investigation in short

All 8 qualified perfumes come from Centrepoint because Centrepoint is the only retailer whose perfume listing we collect (168 of its 6,543 beauty items, 2.6%). Other retailers reach us only through DealOasis, which has no beauty or perfume category; the newest 330 DealOasis deals we used held only 6 perfume-like deals. I then read 297 older DealOasis deals: they hold 18 more perfume-like deals (Faces, Carrefour, Reef Perfumes, Al Majed Oud, including Lancome, Gucci and Montblanc). Scored with the unchanged pipeline in an isolated copy (existing 582 records re-scored identically), **1 qualifies** (Lancome Tresor Midnight Rose at Faces, 77.5 / 83.5, price still matching today), and the three Carrefour perfumes could not be verified because Carrefour's price is not machine-readable. Greedy's own saved catalogue lists 17,519 fragrances across 39 stores. **The all-Centrepoint result reflects our source coverage and DealOasis window, not the market.** Whether Centrepoint's discounts, or the Faces deal (exactly 50% off, like 13 other candidates), are the best available is unknown. Full evidence: [PERFUME_SOURCE_INVESTIGATION.md](PERFUME_SOURCE_INVESTIGATION.md).

## 9. Recommendation

1. **Adopt S3 as the ranking rule** if Ahmad agrees that ordinary watches, bags and sunglasses count as lifestyle (medium) products. It is the only strategy of the three that (a) keeps the whole top-20 set of strong deals, (b) lifts priority products into the top 10, and (c) does not promote a deal flagged as unreliable. This is a recommendation only; no change has been made.
2. **Keep S2 if Ahmad prefers a strict reading of "fashion is lower priority".** The cost is a 0.17-point lower top-10 average Deal Score than S3 and one more marginal deal in the top 20.
3. **Do not use S1 if the aim is Dubai Online's priorities**, but note that it gives the highest top-10 Deal Score (76.68), and the difference to S3 is only 0.19 points.
4. **Do not raise the bonus.** Larger bonuses lose quality for no measured gain.
5. **The most valuable next step is wider perfume and beauty collection, not another ranking tweak** (see the perfume file). With one retailer supplying all perfumes, any perfume priority mostly measures Centrepoint. The cheapest first step is to widen the DealOasis window beyond the newest 330 deals: that alone surfaced a qualifying Faces perfume in this test.

## 10. Limitations

- One day of data (Dec 10, 2026). Rank differences between strategies are small (the largest overtake is 2.0 Deal Score points) and could flip with different data.
- The 32 deals are all that qualified; beauty, skincare, smartwatch and home-appliance deals are absent, so those priority categories could not be tested.
- Analyst labels (G / M) are judgements made earlier the same day, not measured outcomes. They were used only to describe deals, never to rank them.
- No demand, popularity, sales or profit data exists; none was inferred.
- Claimed "was" prices and discounts are retailer claims. No independent price history or comparable price exists for any of the 32.
- Tiers come from keyword rules on titles and the pipeline's categories. DealOasis labels some perfume-brand products "Fashion"; two Reef Perfumes bundles were affected (they are not on the shortlist).
- The extra DealOasis scan covered 297 further pages out of 783 not yet used, so the perfume-share estimate is a sample. The counterfactual scoring of its 18 perfume-like deals ran in an isolated copy and is **not part of the 32 deals or of any published file**; it reuses the pipeline unchanged, so its scores are comparable, but the deals are 4 to 7 days old.
- The live re-check proves the prices still match today; it does not prove they are the best prices in the UAE.

## 11. Files

- [RANKING_STRATEGY_COMPARISON.csv](RANKING_STRATEGY_COMPARISON.csv): one row per product with the rank in each strategy, tiers, top-10 / top-20 flags, strong and weak markers.
- [PERFUME_SOURCE_INVESTIGATION.md](PERFUME_SOURCE_INVESTIGATION.md)
- [ranking_strategy_comparison.py](ranking_strategy_comparison.py) and [dealoasis_perfume_scan.py](dealoasis_perfume_scan.py)
- [counterfactual/](counterfactual/): scoring of 18 other-retailer perfume deals in an isolated copy (README, candidate URLs, scored CSV, access log).
- [data/](data/): extra DealOasis scan (extracted fields only), its access log and robots.txt copy, live re-check CSV and access log.
