# Category-priority test (Dubai Online)

Run: Thursday, Dec 10, 2026, 05:18 PM Dubai time (UTC+4). Script: [category_priority.py](category_priority.py). Data: the existing real dataset from the deal-optimization run. No new collection, no changes to scoring.

## 1. Result in one paragraph

The revised ranking keeps the **same 32 qualified deals** (eligibility, Deal Score and Data Confidence are untouched) and only changes their **order**. A bounded priority bonus (**+2.0 points for priority tier A, +1.0 for tier B, 0 for tier C**) is added to the Deal Score **only to sort**; the bonus is never shown as a score. In the top 10, priority-tier-A products (perfume, headphones, power banks) go from **4 to 7** and fashion/footwear/sportswear from **6 to 3**. The cost is small: the top-10 average Deal Score drops from 76.68 to 76.32, and the lowest Deal Score in the top 20 drops from 74.2 to 72.3. Confidence is unaffected (lowest in the top 20: 82.5 both ways). **A deal that is more than 2.0 Deal Score points better is never ranked below a lower-priority one.** The list is only modestly better for Dubai Online, because only 10 of the 32 qualified deals are in a high-priority category and **there are no beauty, skincare, smartwatch or home-appliance deals among them**. Ranking cannot create supply that the quality filter did not pass.

## 2. What was NOT changed

- Deal Score, Data Confidence, thresholds (GOOD = Deal Score at least 72 and Confidence at least 75; TOP = at least 80/80 plus a comparable price), verification, de-duplication, collection and sources are unchanged. The same 32 deals are eligible. Nothing entered the shortlist because of its category and nothing was removed because of its category.
- No existing report or dataset was modified or deleted. Only README.md and STATUS_FOR_REVIEW.md got new links.
- No demand, popularity, sales volume or profit figure is used. The analyst labels (G/M) are shown for information only and are not used in ranking.

## 3. Category tiers (from the brief)

| Tier | Meaning | What maps to it in the data |
|---|---|---|
| **A** (highest) | Beauty, skincare, personal care, haircare/beauty tools, perfumes, popular consumer electronics, smartphones and accessories, earbuds, headphones, smartwatches, power banks | pipeline categories Beauty & skincare, Perfume & fragrances, Electronics, Smartphones & accessories, Laptops; plus any title matching a smartwatch keyword |
| **B** (secondary) | Home appliances, kitchen, useful home gadgets, lifestyle | Home appliances, Home & living, Other useful consumer products |
| **C** (lower) | General clothing, shoes and sneakers, generic fashion, sportswear | Fashion, Sportswear & lifestyle |

Decisions on ambiguous cases:
- **Smartwatches count as electronics (tier A)**, because the brief lists them among highest-priority products. They are detected only by title keywords (smart watch, Apple Watch, Galaxy Watch, Fitbit, Garmin, Amazfit and similar). **0 of the 582 scored records match today, and none is in the shortlist**, so this rule has no effect on today's result.
- **Conventional watches (Lacoste and Guess analog or chronograph), bags and sunglasses stay in tier C.** DealOasis and the pipeline file them under Fashion, and the brief names "generic fashion products" as lower priority. As a sensitivity check I also tried tier B for them: the top 10 would hold 4 watch/bag items (against 3 in the chosen ranking) and 0 footwear items, with 6 tier-A items. The shift toward priority categories would be weaker but still present. Tier C is the literal reading of the brief. This is the one judgement call Ahmad may want to override, and it is a one-line change.
- The subcategories shown (footwear, watch, bag, sunglasses, clothing, sports equipment, power bank, earbuds/headphones) come from title keywords on items the pipeline already categorised. Nothing finer is invented, and the source category is always preserved in the outputs.
- Known data weakness: Reef Perfumes "Glow Bundle" and "Rosa Bundle" are filed under Fashion by the source. They are not in the shortlist, so there is no effect today, and the source category was not corrected.

## 4. Why this ranking rule (six rules tested on the same 32 deals)

| Variant | Tier A in top 10 | Tier C in top 10 | Top-10 mean Deal Score | Top-20 min Deal Score | Worst quality inversion (pts) | Pairs out of Deal Score order |
|---|---|---|---|---|---|---|
| V0 current (Deal Score order) | 4 | 6 | 76.68 | 74.2 | 0.0 | 0 |
| V1 tie-break only (tier, then score) | 4 | 6 | 76.68 | 74.2 | 0.7 | 14 |
| V2 bonus A+1 / B+0.5 | 5 | 5 | 76.62 | 74.2 | 1.0 | 19 |
| V3 bonus A+2 / B+1 (CHOSEN) | 7 | 3 | 76.32 | 72.3 | 2.0 | 45 |
| V4 bonus A+4 / B+2 | 9 | 1 | 75.76 | 72.3 | 3.9 | 65 |
| V5 strict tier first | 10 | 0 | 75.21 | 72.3 | 5.5 | 69 |

"Worst quality inversion" is the largest Deal Score gap by which a lower-scored deal was placed above a higher-scored one. For V3 it is at most 2.0 points by construction (bonus A = 2.0, C = 0) and it measured 2.0.

- **V1 (tie-break only)** barely changes anything: the top-10 set is identical to the current one, and the tier-A count in the top 10 stays at 4. Deal Scores sit in a narrow band (72.1 to 77.8), so exact ties are rare.
- **V2 (+1/+0.5)** adds only 1 tier-A item to the top 10. Too little.
- **V3 (+2/+1, chosen)** is the largest bonus that cannot lift any deal above one that is more than 2.0 points better. The earlier sensitivity test showed that moving weights by 5 points reshuffles borderline ranks, and the whole qualified band is only 5.7 points wide, so 2.0 points is inside the scoring's own noise. It lifts 3 tier-A items into the top 10.
- **V4 (+4/+2)** and **V5 (strict tier first)** let a tier-A deal beat a clearly better one by up to 3.9 and 5.5 points. V5 would put the 72.3 Guess perfume above the 77.8 Lacoste watch. That is category priority overriding deal quality, which the brief forbids. Rejected.

Checks of "quality always wins" under V3:
- The Marshall Major V headphones (Deal Score 77.5, tier A) are rank 1. The weakest tier-A item, Guess 1981 Los Angeles EDT (72.3), ranks 20, **below** the Anker power bank (75.4) and every other tier-A deal.
- No tier-A deal is ranked above a tier-C deal that scores more than 2.0 higher. The boundary case is Versace Eros (75.8 + 2.0 = 77.8), which ties the Lacoste watch (77.8). The tie is broken by Data Confidence (91.5 against 82.5).

## 5. The revised ranking (all 32)

Deal Score and Data Confidence are the original, unchanged values.

| Rev. rank | Old rank | Move | Product | Category (source) | Subcategory | Tier | Retailer | AED | Deal Score | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | ▲2 | Marshall Major V Wireless Headphone, Black | Electronics | Earbuds / headphones | A | Lulu | 379 | 77.5 | 84.5 |
| 2 | 6 | ▲4 | Paco Rabanne 1 Million Eau De Toilette - 200 … | Perfume & fragrances | Perfume | A | Centrepoint | 329 | 76.3 | 91.5 |
| 3 | 9 | ▲6 | Elie Saab Le Parfum EDP Vaporisateur for Wome… | Perfume & fragrances | Perfume | A | Centrepoint | 239 | 75.9 | 91.5 |
| 4 | 10 | ▲6 | Versace Eros Pour Femme EDP Natural Spray for… | Perfume & fragrances | Perfume | A | Centrepoint | 259 | 75.8 | 91.5 |
| 5 | 1 | ▼4 | Lacoste Mens 2011218 Multi Dial Watch 44 mm, … | Fashion | Fashion accessory: watch (non-smart) | C | Brands For Less | 545 | 77.8 | 82.5 |
| 6 | 2 | ▼4 | Guess Women's 40 MM Gold Chronograph Stainles… | Fashion | Fashion accessory: watch (non-smart) | C | Centrepoint | 520 | 77.5 | 88.5 |
| 7 | 11 | ▲4 | Anker MagGo Power Bank, 10000mAh, Black, A165… | Smartphones & accessories | Power bank | A | Lulu | 189 | 75.4 | 84.5 |
| 8 | 4 | ▼4 | Guess LUA SMALL Studded Hobo Shoulder Bag | Fashion | Fashion accessory: bag | C | Centrepoint | 339 | 77.3 | 88.5 |
| 9 | 13 | ▲4 | Hugo Boss No.1 Eau de Toilette for Men - 100 … | Perfume & fragrances | Perfume | A | Centrepoint | 129 | 74.9 | 91.5 |
| 10 | 14 | ▲4 | Calvin Klein Sheer Beauty Eau De Toilette for… | Perfume & fragrances | Perfume | A | Centrepoint | 99 | 74.8 | 91.5 |
| 11 | 16 | ▲5 | Guess Seductive EDT Spray - 75 ml | Perfume & fragrances | Perfume | A | Centrepoint | 69 | 74.6 | 91.5 |
| 12 | 17 | ▲5 | Burberry Women's Brit EDP Spray - 100 ml | Perfume & fragrances | Perfume | A | Centrepoint | 189 | 74.6 | 91.5 |
| 13 | 5 | ▼8 | Guess Men's 42MM Black Chronograph Silicone W… | Fashion | Fashion accessory: watch (non-smart) | C | Centrepoint | 637 | 76.5 | 88.5 |
| 14 | 7 | ▼7 | Nike Shox TL Women's Shoes | Fashion | Footwear | C | Nike | 449 | 76.2 | 85.5 |
| 15 | 8 | ▼7 | Nike Zoom Vomero 5 Men's Shoes | Fashion | Footwear | C | Nike | 399 | 76.0 | 83.5 |
| 16 | 12 | ▼4 | ASICS Men's VERSABLAST 4 Running Shoes Black | Sportswear & lifestyle | Footwear | C | Sun & Sand Sports | 179 | 75.1 | 91.5 |
| 17 | 15 | ▼2 | Nike Shox Ride 2 Men's Shoes | Fashion | Footwear | C | Nike | 499 | 74.7 | 85.5 |
| 18 | 18 | = | Nike Pegasus 42 Men's Road Running Shoes | Sportswear & lifestyle | Footwear | C | Nike | 399 | 74.6 | 83.5 |
| 19 | 19 | = | Nike Pegasus Premium Women's Road Running Sho… | Sportswear & lifestyle | Footwear | C | Nike | 599 | 74.5 | 83.5 |
| 20 | 27 | ▲7 | Guess Men's 1981 Los Angeles EDT Spray - 100 … | Perfume & fragrances | Perfume | A | Centrepoint | 75 | 72.3 | 91.5 |
| 21 | 20 | ▼1 | Ray-Ban Jack Geometric Sunglasses - 0RB3565 | Fashion | Fashion accessory: sunglasses | C | Centrepoint | 464 | 74.2 | 88.5 |
| 22 | 21 | ▼1 | Air Jordan 5 Retro "White Metallic" Men's Sho… | Fashion | Footwear | C | Nike | 599 | 73.4 | 89.5 |
| 23 | 22 | ▼1 | Air Jordan 4 Retro 'Pearl Pink and Iced Carmi… | Fashion | Footwear | C | Nike | 599 | 73.4 | 89.5 |
| 24 | 23 | ▼1 | Nike Alphafly 3 Men's Road Racing Shoes | Fashion | Footwear | C | Nike | 899 | 73.4 | 83.5 |
| 25 | 24 | ▼1 | Michael Kors Men Brand Logo Hooded Jacket, Ol… | Fashion | Clothing | C | Brands For Less | 249 | 73.1 | 83.5 |
| 26 | 25 | ▼1 | Guess Women's Gold Analog Leather Strap Watch… | Fashion | Fashion accessory: watch (non-smart) | C | Centrepoint | 344 | 72.6 | 90.5 |
| 27 | 26 | ▼1 | Timberland Women's Classic Boat Mules Beige | Fashion | Footwear | C | Sun & Sand Sports | 269 | 72.3 | 91.5 |
| 28 | 28 | = | Nike Kylian Mbapp Academy Football White | Sportswear & lifestyle | Sports equipment | C | Sun & Sand Sports | 89 | 72.3 | 90.5 |
| 29 | 29 | = | Levi's 555 Relaxed Straight Fit Blue 5-Pocket… | Fashion | Clothing | C | Centrepoint | 214 | 72.3 | 83.5 |
| 30 | 30 | = | Under Armour UA Undeniable 5.0 Duffel Bag (Sm… | Sportswear & lifestyle | Fashion accessory: bag | C | Sun & Sand Sports | 99 | 72.1 | 90.5 |
| 31 | 31 | = | New Balance Women's 327 Shoes White | Fashion | Footwear | C | Sun & Sand Sports | 305 | 72.1 | 89.5 |
| 32 | 32 | = | Michael Kors Women Plain Trench Coat, Brown | Fashion | Clothing | C | Brands For Less | 299 | 72.1 | 83.5 |

## 6. What moved

**Moved up (10):**

| Product | Tier | Old → new | Deal Score |
|---|---|---|---|
| Guess Men's 1981 Los Angeles EDT Spray - 100 … | A | 27 → 20 (▲7) | 72.3 |
| Elie Saab Le Parfum EDP Vaporisateur for Wome… | A | 9 → 3 (▲6) | 75.9 |
| Versace Eros Pour Femme EDP Natural Spray for… | A | 10 → 4 (▲6) | 75.8 |
| Guess Seductive EDT Spray - 75 ml | A | 16 → 11 (▲5) | 74.6 |
| Burberry Women's Brit EDP Spray - 100 ml | A | 17 → 12 (▲5) | 74.6 |
| Paco Rabanne 1 Million Eau De Toilette - 200 … | A | 6 → 2 (▲4) | 76.3 |
| Anker MagGo Power Bank, 10000mAh, Black, A165… | A | 11 → 7 (▲4) | 75.4 |
| Hugo Boss No.1 Eau de Toilette for Men - 100 … | A | 13 → 9 (▲4) | 74.9 |
| Calvin Klein Sheer Beauty Eau De Toilette for… | A | 14 → 10 (▲4) | 74.8 |
| Marshall Major V Wireless Headphone, Black | A | 3 → 1 (▲2) | 77.5 |

**Moved down (15):**

| Product | Tier | Old → new | Deal Score |
|---|---|---|---|
| Guess Men's 42MM Black Chronograph Silicone W… | C | 5 → 13 (▼8) | 76.5 |
| Nike Shox TL Women's Shoes | C | 7 → 14 (▼7) | 76.2 |
| Nike Zoom Vomero 5 Men's Shoes | C | 8 → 15 (▼7) | 76.0 |
| Lacoste Mens 2011218 Multi Dial Watch 44 mm, … | C | 1 → 5 (▼4) | 77.8 |
| Guess Women's 40 MM Gold Chronograph Stainles… | C | 2 → 6 (▼4) | 77.5 |
| Guess LUA SMALL Studded Hobo Shoulder Bag | C | 4 → 8 (▼4) | 77.3 |
| ASICS Men's VERSABLAST 4 Running Shoes Black | C | 12 → 16 (▼4) | 75.1 |
| Nike Shox Ride 2 Men's Shoes | C | 15 → 17 (▼2) | 74.7 |
| Ray-Ban Jack Geometric Sunglasses - 0RB3565 | C | 20 → 21 (▼1) | 74.2 |
| Air Jordan 5 Retro "White Metallic" Men's Sho… | C | 21 → 22 (▼1) | 73.4 |
| Air Jordan 4 Retro 'Pearl Pink and Iced Carmi… | C | 22 → 23 (▼1) | 73.4 |
| Nike Alphafly 3 Men's Road Racing Shoes | C | 23 → 24 (▼1) | 73.4 |
| Michael Kors Men Brand Logo Hooded Jacket, Ol… | C | 24 → 25 (▼1) | 73.1 |
| Guess Women's Gold Analog Leather Strap Watch… | C | 25 → 26 (▼1) | 72.6 |
| Timberland Women's Classic Boat Mules Beige | C | 26 → 27 (▼1) | 72.3 |

**Unchanged:** 7 items. Every item that moved up is tier A and every item that moved down is tier C. The largest drop is 8 places. All of them keep their Deal Score and stay in the 32-deal list.

## 7. Who enters and leaves

The eligible set is unchanged, so **at the full 32-item level nobody enters or leaves**. What matters in practice is the part Ahmad reads first: the top 10 and the top 20.

**Top 10, entered:**
- Anker MagGo Power Bank, 10000mAh, Black, A1654H11 (Lulu, tier A, Deal Score 75.4, confidence 84.5; old rank 11, revised rank 7)
- Hugo Boss No.1 Eau de Toilette for Men - 100 ml (Centrepoint, tier A, Deal Score 74.9, confidence 91.5; old rank 13, revised rank 9)
- Calvin Klein Sheer Beauty Eau De Toilette for Women - 100 ml (Centrepoint, tier A, Deal Score 74.8, confidence 91.5; old rank 14, revised rank 10)

**Top 10, left:**
- Guess Men's 42MM Black Chronograph Silicone Watch | GW0422G2 (Centrepoint, tier C, Deal Score 76.5, confidence 88.5; old rank 5, revised rank 13)
- Nike Shox TL Women's Shoes (Nike, tier C, Deal Score 76.2, confidence 85.5; old rank 7, revised rank 14)
- Nike Zoom Vomero 5 Men's Shoes (Nike, tier C, Deal Score 76.0, confidence 83.5; old rank 8, revised rank 15)

**Top 20, entered:**
- Guess Men's 1981 Los Angeles EDT Spray - 100 ml (Centrepoint, tier A, Deal Score 72.3, confidence 91.5; old rank 27, revised rank 20)

**Top 20, left:**
- Ray-Ban Jack Geometric Sunglasses - 0RB3565 (Centrepoint, tier C, Deal Score 74.2, confidence 88.5; old rank 20, revised rank 21)

Caution on the top-20 change: the one item that enters, Guess 1981 Los Angeles EDT (old rank 27), is outside the stable core found in the earlier sensitivity test (old ranks 1 to 20 appeared in all 15 variants; ranks 21 to 32 in only 8 to 13 of 15). The item that leaves, Ray-Ban Jack sunglasses (74.2), was in the stable core. 19 of the 20 revised top-20 items are from the old stable core. This is the main cost of the bonus. It is small, but it is real.

## 8. Category distribution before and after

### Top 10
| Priority tier | Current | Revised |
|---|---|---|
| A | 4 | 7 |
| B | 0 | 0 |
| C | 6 | 3 |

| Source category | Current | Revised |
|---|---|---|
| Electronics | 1 | 1 |
| Fashion | 6 | 3 |
| Perfume & fragrances | 3 | 5 |
| Smartphones & accessories | 0 | 1 |

| Subcategory (title-keyword based) | Current | Revised |
|---|---|---|
| Earbuds / headphones | 1 | 1 |
| Fashion accessory: bag | 1 | 1 |
| Fashion accessory: watch (non-smart) | 3 | 2 |
| Footwear | 2 | 0 |
| Perfume | 3 | 5 |
| Power bank | 0 | 1 |

### Top 20
| Priority tier | Current | Revised |
|---|---|---|
| A | 9 | 10 |
| B | 0 | 0 |
| C | 11 | 10 |

| Source category | Current | Revised |
|---|---|---|
| Electronics | 1 | 1 |
| Fashion | 8 | 7 |
| Perfume & fragrances | 7 | 8 |
| Smartphones & accessories | 1 | 1 |
| Sportswear & lifestyle | 3 | 3 |

| Subcategory (title-keyword based) | Current | Revised |
|---|---|---|
| Earbuds / headphones | 1 | 1 |
| Fashion accessory: bag | 1 | 1 |
| Fashion accessory: sunglasses | 1 | 0 |
| Fashion accessory: watch (non-smart) | 3 | 3 |
| Footwear | 6 | 6 |
| Perfume | 7 | 8 |
| Power bank | 1 | 1 |

### All 32
| Priority tier | Current | Revised |
|---|---|---|
| A | 10 | 10 |
| B | 0 | 0 |
| C | 22 | 22 |

| Source category | Current | Revised |
|---|---|---|
| Electronics | 1 | 1 |
| Fashion | 17 | 17 |
| Perfume & fragrances | 8 | 8 |
| Smartphones & accessories | 1 | 1 |
| Sportswear & lifestyle | 5 | 5 |

| Subcategory (title-keyword based) | Current | Revised |
|---|---|---|
| Clothing | 3 | 3 |
| Earbuds / headphones | 1 | 1 |
| Fashion accessory: bag | 2 | 2 |
| Fashion accessory: sunglasses | 1 | 1 |
| Fashion accessory: watch (non-smart) | 4 | 4 |
| Footwear | 11 | 11 |
| Perfume | 8 | 8 |
| Power bank | 1 | 1 |
| Sports equipment | 1 | 1 |

The full list does not change composition (22 tier C, 10 tier A, 0 tier B), because eligibility is unchanged. Tier B (home appliances, kitchen, home gadgets, lifestyle) has **no** qualified deals today.

## 9. Beauty, skincare and electronics: what the data holds

- **Beauty and skincare: 0 qualified deals.** The revised list is not padded with beauty. The best tier-A and B candidates that are not qualified, because their Deal Score is below 72, are shown below (all had their price matched at the retailer):

| Product | Retailer | AED | Tier | Deal Score | Confidence | Retailer price check |
|---|---|---|---|---|---|---|
| Reef Perfumes Reef 41 | Faces | 199.5 | A | 71.1 | 85.5 | price_match |
| Reef Perfumes Reef 42 | Faces | 199.5 | A | 71.1 | 85.5 | price_match |
| Burberry My Burberry Black Eau de Parfum for Women … | Centrepoint | 400 | A | 68.5 | 91.5 | price_match |
| Deborah Extraordinary 5-in-1 Mascara | Centrepoint | 30 | A | 63.1 | 90.5 | price_match |
| Trands Magnetic Wireless Power Bank, 10000mAh, PB15… | Lulu | 89 | A | 62.4 | 84.5 | price_match |
| Mustela Gentle Cleansing Gel 500ml - Pack Of 2 | Mumzworld | 98 | A | 62.0 | 88.5 | price_match |
| Alonzo Fabric Sofabed - Light Grey | Danubehome | 425 | B | 61.9 | 78.5 | price_match |
| Lyon Glass Top Coffee Table, Cream | Homes R Us | 1299 | B | 61.0 | 79.5 | price_match |

  They are in [CATEGORY_PRIORITY_COMPARISON.csv](CATEGORY_PRIORITY_COMPARISON.csv) as near_miss_not_included. Relaxing the threshold for priority categories would be a decision about quality, and this test does not support doing it silently.
- **Electronics:** only 2 qualified deals (Marshall Major V headphones, Anker MagGo power bank). Another 11 tier-A or B items with a Deal Score of 60 or more (best: 68.9) sit in review because their retailers (Amazon, Noon, Sharaf DG, Virgin) block automated price checks, so their price is unverified and their confidence is only 35.0 to 49.0. They cannot qualify until a legitimate way to verify their prices exists, and they are listed in the comparison CSV as blocked_not_verifiable. Their Deal Scores are also below 72 today, so a verified price alone would not be enough to qualify them. This is the biggest reason there is little electronics, and it is a data-access limit rather than a ranking issue.
- **Perfume:** 8 qualified deals, **all from Centrepoint**, so perfume strength depends on one retailer's pricing.

## 10. Is the revised shortlist better for Dubai Online?

| Measure | Current | Revised |
|---|---|---|
| Tier-A products in top 10 | 4 | 7 |
| Tier-C (fashion, footwear, sportswear) in top 10 | 6 | 3 |
| Footwear in top 10 | 2 | 0 |
| Tier-A products in top 20 | 9 | 10 (all 10 tier-A deals) |
| Top-10 mean Deal Score | 76.68 | 76.32 |
| Top-20 lowest Deal Score | 74.2 | 72.3 |
| Top-20 lowest Data Confidence | 82.5 | 82.5 |
| Analyst-judged weak items (M) in top 20 | 0 | 0 |
| Price verified at retailer | 32 of 32 | 32 of 32 |

**Verdict: modestly better, with a small and bounded cost.**

For: (1) the top 10 now leads with a headphone, perfumes and a power bank instead of three watches and two sneakers; (2) all 10 tier-A deals are inside the top 20; (3) no quality gate was touched, all 32 prices remain verified, and no deal was lifted above one that is more than 2.0 points better.

Against or limits: (1) the top-10 average Deal Score fell by 0.36; (2) Guess 1981 Los Angeles (72.3, borderline) now sits in the top 20 ahead of the Ray-Ban sunglasses (74.2); (3) the change cannot add beauty, smartwatches or appliances because none qualified.

"Better opportunities" here means better aligned with the stated priorities at nearly the same measured quality. It does not mean higher profit: costs, demand and resale prices are unknown and none of that was used.

## 11. Limitations

- One day of data (one DealOasis snapshot, older DealOasis deals and Centrepoint listings). The effect on another day's mix could be larger or smaller.
- The bonus size was chosen from six rules tested on these same 32 deals, so the choice is tuned on this data. The 2.0-point bound is a structural guarantee and does not depend on today's data.
- Subcategories come from title keywords. A mislabelled title would be mis-tiered (the Reef Perfumes bundles filed under Fashion are an example in the data, not in the shortlist).
- Tier is a business preference from Ahmad, not a measured profit signal.
- "Was" prices are retailer-claimed, no shortlisted deal has a comparable price at another retailer, and there are still 0 TOP deals. These existing limits are unchanged.
- The analyst label column is a judgement, not measured data, and is not used in ranking.

## 12. Files

- [REVISED_DAILY_SHORTLIST.csv](REVISED_DAILY_SHORTLIST.csv): the 32 deals in revised order with old rank, tier, subcategory, unchanged scores, URLs and risks.
- [CATEGORY_PRIORITY_COMPARISON.csv](CATEGORY_PRIORITY_COMPARISON.csv): every item with old and new rank, movement, top-10 and top-20 enter/leave status, plus near-miss and blocked review items that are not included.
- [category_priority.py](category_priority.py): the post-processing script (read-only on existing files). Re-run with python3 category_priority.py.
- [results.json](results.json): machine-readable test numbers.
