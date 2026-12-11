**Newer result, Dec 11, 2026:** the day-2 extraction feasibility rerun is in [PUBLIC_REPORT_2026-12-11_day2_extraction.md](PUBLIC_REPORT_2026-12-11_day2_extraction.md). This Dec 10 report does not include it.

# Public report: all results and outputs, Dec 10, 2026

Written Dec 10, 2026, about 6:30 PM Dubai time (UTC+4), so Ahmad's other agents can read everything that was reported in chat. It holds the chat results from this afternoon and evening in full, the result tables, and an index of every file in this public repository.

The detailed deliverables were already in this repository before this report was added. What was missing was a saved copy of the results sent in chat after 2:10 PM: the category-priority re-ranking, the category and sale page discovery test, and the three-strategy ranking comparison with the perfume investigation. Those are copied below.

No scores, thresholds, ranking or source data were changed to make this report. Nothing in the current 32-deal shortlist changed.

## Where things stand

- **Current shortlist:** 32 good deals, 0 top deals. All 32 prices were re-checked on the retailers' pages between 5:24 and 5:28 PM and still match. See [the deal optimization chat report](CHAT_REPORT_2026-12-10_deal-optimization.md) and [FINAL_DEAL_SHORTLIST.csv](../deal-optimization/FINAL_DEAL_SHORTLIST.csv).
- **Current ranking:** the category-priority order (+2 highest priority, +1 secondary, 0 fashion and sportswear), used for sorting only. Ahmad asked that no further ranking changes be made yet.
- **None of the qualified deals has a comparable price from another retailer**, so every discount is measured against the retailer's own claimed "was" price.
- **Waiting on Ahmad:** whether to adopt strategy 3 (ordinary watches, bags and sunglasses as medium priority), whether ordinary watches, bags and sunglasses should be medium priority, and whether to fix the false "top deal" promotions by counting only exact product matches.
- **Day-2 extraction rerun:** done on Dec 11, 11:30–11:38 AM Dubai time. Centrepoint PASS, Noon FAIL, Virgin FAIL, same as day 1. The chat result is in [PUBLIC_REPORT_2026-12-11_day2_extraction.md](PUBLIC_REPORT_2026-12-11_day2_extraction.md).
- **Not in this public repository:** the saved raw HTML pages from the retailers and DealOasis. They stay in the private repository because they contain client-side keys embedded by the retailer sites. All extracted data, CSVs, reports, scripts and logs are here.

## Contents

1. Category-priority re-ranking (about 5:20 PM)
2. Category and sale page discovery test (about 6:05 PM)
3. Three-strategy ranking comparison and perfume source investigation (about 6:10 PM)
4. Index of every file in this repository

---

## 1. Category-priority re-ranking (about 5:20 PM Dubai time)

The category-priority re-ranking is done and in the public repo. The revised top 10 now leads with headphones, perfumes and a power bank instead of three watches and two sneakers. It's modestly better aligned with the priorities, at a small cost in average deal score. The same 32 deals are on the list, and every Deal Score and Data Confidence value is unchanged. Only the order changed.

The rule adds a small bonus to the Deal Score for sorting only: +2 for the highest-priority categories (perfume, beauty, electronics, phone accessories), +1 for home and lifestyle, and 0 for fashion and sportswear. The bonus never appears as a score. A deal whose Deal Score is more than 2 points higher can never drop below a lower-priority one. Larger bonuses were rejected because they let weaker priority-category deals jump ahead of clearly better ones.

**Revised top 12** (new rank, product, old rank, Deal Score / confidence):
1. Marshall Major V headphones, from Lulu, AED 379, was 3rd (77.5 / 84.5)
2. Paco Rabanne 1 Million EDT 200 ml, from Centrepoint, AED 329, was 6th (76.3 / 91.5)
3. Elie Saab Le Parfum EDP 90 ml, from Centrepoint, AED 239, was 9th (75.9 / 91.5)
4. Versace Eros Pour Femme EDP 100 ml, from Centrepoint, AED 259, was 10th (75.8 / 91.5)
5. Lacoste 2011218 watch, from Brands For Less, AED 545, was 1st (77.8 / 82.5)
6. Guess GW0558L2 watch, from Centrepoint, AED 520, was 2nd (77.5 / 88.5)
7. Anker MagGo power bank, from Lulu, AED 189, was 11th (75.4 / 84.5)
8. Guess LUA hobo bag, from Centrepoint, AED 339, was 4th (77.3 / 88.5)
9. Hugo Boss No.1 EDT, from Centrepoint, AED 129, was 13th (74.9 / 91.5)
10. Calvin Klein Sheer Beauty EDT, from Centrepoint, AED 99, was 14th (74.8 / 91.5)
11. Guess Seductive EDT, from Centrepoint, AED 69, was 16th (74.6 / 91.5)
12. Burberry Brit EDP, from Centrepoint, AED 189, was 17th (74.6 / 91.5)

**What moved:**
- 10 products moved up, all perfume, headphones or the power bank. The biggest jump was Guess 1981 Los Angeles EDT, from 27th to 20th.
- 15 products moved down, all fashion or sportswear. The Guess GW0422G2 watch fell furthest, from 5th to 13th.
- Nobody entered or left the full list of 32, because the qualification rules didn't change.
- In the top 10, the Anker power bank, Hugo Boss and Calvin Klein came in. The Guess GW0422G2 watch, Nike Shox TL and Nike Zoom Vomero 5 dropped out.
- In the top 20, Guess 1981 Los Angeles came in and the Ray-Ban Jack sunglasses dropped out.

**Category mix:**
- Top 10: priority categories went from 4 to 7, and fashion and sportswear from 6 to 3. Footwear went from 2 to 0.
- Top 20: priority categories went from 9 to 10.

**The cost:** the average Deal Score in the top 10 fell from 76.68 to 76.32. The Guess 1981 perfume that entered the top 20 scores 72.3, below the Ray-Ban it replaced at 74.2. Confidence didn't drop.

There are still no beauty, skincare, smartwatch or home-appliance deals, because none passed the quality bar today. No weaker products were added just to fill those categories. All 8 perfumes are from Centrepoint, and this is one day of data.

One judgment call: ordinary watches, bags and sunglasses were kept in the lower-priority fashion group, because DealOasis files them under fashion. Moving them to the middle group is a one-line change if Ahmad would rather they sit there.

Files: [Category priority test](../deal-optimization/category-priority/CATEGORY_PRIORITY_TEST.md), [comparison CSV](../deal-optimization/category-priority/CATEGORY_PRIORITY_COMPARISON.csv), [revised shortlist CSV](../deal-optimization/category-priority/REVISED_DAILY_SHORTLIST.csv). Public commit `6b18099`.

### Revised category-priority shortlist (all 32)

| New rank | Old rank | Product | Category | Tier | Retailer | Price AED | Deal Score | Confidence | Recheck |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | Marshall Major V Wireless Headphone, Black | Electronics | A | Lulu | 379 | 77.5 | 84.5 | price_match |
| 2 | 6 | Paco Rabanne 1 Million Eau De Toilette - 200 ml | Perfume & fragrances | A | Centrepoint | 329 | 76.3 | 91.5 | price_match |
| 3 | 9 | Elie Saab Le Parfum EDP Vaporisateur for Women - 90 ml | Perfume & fragrances | A | Centrepoint | 239 | 75.9 | 91.5 | price_match |
| 4 | 10 | Versace Eros Pour Femme EDP Natural Spray for Women - 100 ml | Perfume & fragrances | A | Centrepoint | 259 | 75.8 | 91.5 | price_match |
| 5 | 1 | Lacoste Mens 2011218 Multi Dial Watch 44 mm, Green | Fashion | C | Brands For Less | 545 | 77.8 | 82.5 | price_match |
| 6 | 2 | Guess Women's 40 MM Gold Chronograph Stainless Steel Watch / GW0558L2 | Fashion | C | Centrepoint | 520 | 77.5 | 88.5 | price_match |
| 7 | 11 | Anker MagGo Power Bank, 10000mAh, Black, A1654H11 | Smartphones & accessories | A | Lulu | 189 | 75.4 | 84.5 | price_match |
| 8 | 4 | Guess LUA SMALL Studded Hobo Shoulder Bag | Fashion | C | Centrepoint | 339 | 77.3 | 88.5 | price_match |
| 9 | 13 | Hugo Boss No.1 Eau de Toilette for Men - 100 ml | Perfume & fragrances | A | Centrepoint | 129 | 74.9 | 91.5 | price_match |
| 10 | 14 | Calvin Klein Sheer Beauty Eau De Toilette for Women - 100 ml | Perfume & fragrances | A | Centrepoint | 99 | 74.8 | 91.5 | price_match |
| 11 | 16 | Guess Seductive EDT Spray - 75 ml | Perfume & fragrances | A | Centrepoint | 69 | 74.6 | 91.5 | price_match |
| 12 | 17 | Burberry Women's Brit EDP Spray - 100 ml | Perfume & fragrances | A | Centrepoint | 189 | 74.6 | 91.5 | price_match |
| 13 | 5 | Guess Men's 42MM Black Chronograph Silicone Watch / GW0422G2 | Fashion | C | Centrepoint | 637 | 76.5 | 88.5 | price_match |
| 14 | 7 | Nike Shox TL Women's Shoes | Fashion | C | Nike | 449 | 76.2 | 85.5 | price_match |
| 15 | 8 | Nike Zoom Vomero 5 Men's Shoes | Fashion | C | Nike | 399 | 76.0 | 83.5 | price_match |
| 16 | 12 | ASICS Men's VERSABLAST 4 Running Shoes Black | Sportswear & lifestyle | C | Sun & Sand Sports | 179 | 75.1 | 91.5 | price_match |
| 17 | 15 | Nike Shox Ride 2 Men's Shoes | Fashion | C | Nike | 499 | 74.7 | 85.5 | price_match |
| 18 | 18 | Nike Pegasus 42 Men's Road Running Shoes | Sportswear & lifestyle | C | Nike | 399 | 74.6 | 83.5 | price_match |
| 19 | 19 | Nike Pegasus Premium Women's Road Running Shoes | Sportswear & lifestyle | C | Nike | 599 | 74.5 | 83.5 | price_match |
| 20 | 27 | Guess Men's 1981 Los Angeles EDT Spray - 100 ml | Perfume & fragrances | A | Centrepoint | 75 | 72.3 | 91.5 | price_match |
| 21 | 20 | Ray-Ban Jack Geometric Sunglasses - 0RB3565 | Fashion | C | Centrepoint | 464 | 74.2 | 88.5 | price_match |
| 22 | 21 | Air Jordan 5 Retro "White Metallic" Men's Shoes | Fashion | C | Nike | 599 | 73.4 | 89.5 | price_match |
| 23 | 22 | Air Jordan 4 Retro 'Pearl Pink and Iced Carmine' Women's Shoe | Fashion | C | Nike | 599 | 73.4 | 89.5 | price_match |
| 24 | 23 | Nike Alphafly 3 Men's Road Racing Shoes | Fashion | C | Nike | 899 | 73.4 | 83.5 | price_match |
| 25 | 24 | Michael Kors Men Brand Logo Hooded Jacket, Olive | Fashion | C | Brands For Less | 249 | 73.1 | 83.5 | price_match |
| 26 | 25 | Guess Women's Gold Analog Leather Strap Watch / GW0608L2 | Fashion | C | Centrepoint | 344 | 72.6 | 90.5 | price_match |
| 27 | 26 | Timberland Women's Classic Boat Mules Beige | Fashion | C | Sun & Sand Sports | 269 | 72.3 | 91.5 | price_match |
| 28 | 28 | Nike Kylian Mbapp Academy Football White | Sportswear & lifestyle | C | Sun & Sand Sports | 89 | 72.3 | 90.5 | price_match |
| 29 | 29 | Levi's 555 Relaxed Straight Fit Blue 5-Pockets Men's Jeans Inseam 32 | Fashion | C | Centrepoint | 214 | 72.3 | 83.5 | price_match |
| 30 | 30 | Under Armour UA Undeniable 5.0 Duffel Bag (Small) Black | Sportswear & lifestyle | C | Sun & Sand Sports | 99 | 72.1 | 90.5 | price_match |
| 31 | 31 | New Balance Women's 327 Shoes White | Fashion | C | Sun & Sand Sports | 305 | 72.1 | 89.5 | price_match |
| 32 | 32 | Michael Kors Women Plain Trench Coat, Brown | Fashion | C | Brands For Less | 299 | 72.1 | 83.5 | price_match |


---

## 2. Category and sale page discovery test (about 6:05 PM Dubai time)

The category and sale page test is done. Retailer category pages help as an extra discovery source, but they can't replace the current method. With 16 page requests they found 23 new good deals, and every one of those prices matched on the retailer's product page. But they reached only 5 retailers instead of 24 and found no electronics or phone products at all. 5 of the new deals were reopened by hand, and all 5 prices matched. The current 32-deal shortlist and its ranking weren't changed.

**Which retailers organize products this way:**
- **Centrepoint** has category pages for fragrance, makeup, skin, hair and watches, with "was" prices. Its discount filter is disallowed by robots.txt.
- **Faces** has a beauty sale page and a perfume category, but only page 1 can be reached. Its terms ban commercial use without written permission.
- **ACE** has offers pages for small appliances and clearance, but its product cards carry no category. Its terms restrict commercial reuse.
- **Danube Home** has a working sale page and kitchen-appliances category, but its clearance and deals pages are disallowed by robots.txt.
- **Sun & Sand Sports** has a shoe sale page.
- **Lulu** loads its products from an address that robots.txt disallows, so nothing was collected.
- **Amazon, Noon, Sharaf DG, Virgin, Ounass, Namshi and Farfetch** were blocked earlier today and weren't retried. Every electronics and phone retailer is in this group.
- Brands For Less and Homes R Us weren't tested, to keep the test small.

**Retailer source audit:**

| Retailer | Sale/offers section | Access result | Products extracted | Usable |
|---|---|---|---|---|
| Centrepoint | no usable one (the discount filter URL pattern /*&discount= is disallowed by robots.txt) | 200 x6 | 504 | YES |
| Faces | yes (/en/beauty-sale) | 200 x3 | 144 (88 unique) | PARTLY |
| ACE | yes (/en/category/offers: small appliances; clearance; deals under AED X) | 200 x2 | 38 (37 unique) | PARTLY |
| Danube Home | yes (/ae/en/c/sale) - but /c/clearance-sale/ and /danube-deals/ are disallowed by robots.txt | 200 x2 | 96 | PARTLY |
| Sun & Sand Sports | yes (/sale/shoes /sale/clothing ...) | 200 | 24 | PARTLY |
| Lulu | yes (/en-ae/deals/) | 200 x2 (no product data) | 0 | NO (plain HTTP) |
| Brands For Less | not found in server HTML | 200 | 0 | NOT TESTED |
| Homes R Us | yes (home-friday-sale; big-deal) | 200 | 0 | NOT TESTED |
| Amazon, Noon, Sharaf DG, Virgin Megastore, Ounass, Namshi, Farfetch | yes (deals pages exist) | blocked or no response earlier today (403 / timeout) - not retried | 0 | NO |
| Carrefour | yes | earlier today: price not machine-readable | 0 | NO |

**Measured comparison:**

| Method | Page requests | Products read | Deals | Highest-priority share % | Retailers | Top retailer share % | Median claimed discount % | Good deals | Good in highest priority |
|---|---|---|---|---|---|---|---|---|---|
| A. current: DealOasis deal pages + 3 Centrepoint listing pages | 333 | 582 | 416 | 21.6 | 24 | 24.3 | 37.1 | 32 | 10 |
| B. retailer category / sale pages (this test) | 16 | 739 | 435 | 47.8 | 5 | 61.6 | 32.7 | 23 | 16 |
| B1. sale pages only | 7 | 149 | 127 | 17.3 | 4 | 37.8 | 30.4 | 1 | 1 |
| B2. category pages only | 9 | 590 | 308 | 60.4 | 2 | 87.0 | 34.2 | 22 | 15 |
| B3. B minus products already in A | 16 | 638 | 394 | 48.5 | 5 | 64.0 | 32.6 | 23 | 16 |

**The five questions, current method first:**
1. **Coverage:** the new pages found 435 deals from 16 requests, against 416 deals from 333. Perfume went from 13 to 136, beauty from 36 to 72 and appliances from 13 to 59. Electronics went from 24 to 0, and phones and accessories from 15 to 0.
2. **Relevance:** the share of deals in the highest-priority categories rose from 21.6% to 47.8%. Plain category pages reached 60.4%, while sale pages alone were only 17.3%.
3. **Retailer diversity:** worse. There were 5 retailers instead of 24, and Centrepoint supplied 61.6% of the deals, against 24.3% before.
4. **Discount opportunities:** 23 new good deals, 16 of them perfumes. By comparison, 10 of the current 32 are in priority categories. Category pages produced 22 of the 23, and sale pages produced only 1 from 127 deals. Beauty, skincare, haircare and appliance pages gave no good deals. Most beauty savings are under AED 25, and the appliance brands scored low.
5. **Categorization:** cleaner. In a sample of 60, the retailer's own category was right 54 times and too vague 6 times, and never wrong. The keyword method got 50 of 60 right. Using the retailer's category first and keywords as a fallback got 58.

**The 23 new good deals** are 15 Centrepoint perfumes, 1 Faces perfume and 7 Centrepoint watches, all with prices verified between 5:52 and 5:56 PM Dubai time. The best is Dolce & Gabbana Q EDP 100 ml at AED 317, was 755 (Deal Score 76.3, confidence 91.5). Others include Armani Code EDT 125 ml at AED 369 and YSL Kouros EDT 100 ml at AED 330. Five of the watches are near-identical Adidas models, so they add little. None of the 23 has a price from another retailer to compare against, the same weakness as the current list. Faces listings show the "from" price of the smallest size, and all 4 sampled Faces perfumes failed the price check.

**The 23 new good deals from the category pages:**

| Rank in combined list | Product | Retailer | Category | Price AED | Was AED (claimed) | Discount % | Deal Score | Confidence | Verification |
|---|---|---|---|---|---|---|---|---|---|
| 9 | Dolce & Gabbana Q Eau de Parfum for Women - 100 ml | Centrepoint | Perfume & fragrances | 317 | 755 | 58.0 | 76.3 | 91.5 | price_match |
| 11 | Giorgio Armani Code Eau De Toilette for Men - 125 ml | Centrepoint | Perfume & fragrances | 369 | 743 | 50.3 | 76.1 | 91.5 | price_match |
| 12 | Yves Saint Laurent Kouros Eau de Toilette for Men - 100 ml | Centrepoint | Perfume & fragrances | 330 | 690 | 52.2 | 76.0 | 91.5 | price_match |
| 16 | Elie Saab Girl Of Now Shine Eau De Parfum for Women - 90 ml | Centrepoint | Perfume & fragrances | 291 | 589 | 50.6 | 75.7 | 91.5 | price_match |
| 18 | Burberry Weekend Eau de Parfum Spray for Women - 100 ml | Centrepoint | Perfume & fragrances | 139 | 340 | 59.1 | 75.2 | 91.5 | price_match |
| 20 | Burberry Touch Eau de Toilette for Men - 100 ml | Centrepoint | Perfume & fragrances | 175.47 | 370 | 52.6 | 75.1 | 91.5 | price_match |
| 22 | Montblanc Individual Eau De Toilette - 75 ml | Centrepoint | Perfume & fragrances | 139.62 | 304 | 54.1 | 74.9 | 91.5 | price_match |
| 24 | Calvin Klein Euphoria EDT Spray for Men - 100 ml | Centrepoint | Perfume & fragrances | 109 | 264 | 58.7 | 74.8 | 91.5 | price_match |
| 25 | Guess Pink Eau De Parfum Spray - 75 ml | Centrepoint | Perfume & fragrances | 82 | 224 | 63.4 | 74.7 | 91.5 | price_match |
| 30 | Lancome La Vie Est BelleEau de Parfum for Women - 100 ml | Centrepoint | Perfume & fragrances | 500 | 930 | 46.2 | 74.4 | 91.5 | price_match |
| 32 | Lacoste Booster Eau de Toilette for Men - 125 ml | Centrepoint | Perfume & fragrances | 200 | 380 | 47.4 | 73.7 | 91.5 | price_match |
| 37 | Lancôme Trésor Midnight Rose Eau de Parfum | Faces | Perfume & fragrances | 227.5 | 455 | 50.0 | 73.0 | 87.5 | price_match |
| 38 | Bvlgari Man Wood Neroli Eau de Parfum for Men - 100 ml | Centrepoint | Perfume & fragrances | 292.45 | 531 | 44.9 | 72.9 | 91.5 | price_match |
| 39 | Burberry Mr. Burberry Edt 100 Ml for Men | Centrepoint | Perfume & fragrances | 245 | 485 | 49.5 | 72.8 | 87.5 | price_match |
| 40 | Clinique Happy Eau de Toilette for Men - 100 ml | Centrepoint | Perfume & fragrances | 122.64 | 589 | 79.2 | 72.7 | 91.5 | price_match |
| 42 | Burberry Weekend Eau de Toilette for Men - 100 ml | Centrepoint | Perfume & fragrances | 169.81 | 312 | 45.6 | 72.5 | 91.5 | price_match |
| 43 | Adidas 39MM Black Analog Silicone Watch / AOFH24502 | Centrepoint | Fashion | 302 | 690 | 56.2 | 72.5 | 90.5 | price_match |
| 44 | Adidas 39MM White Analog Silicone Watch / AOFH24003 | Centrepoint | Fashion | 302 | 690 | 56.2 | 72.5 | 90.5 | price_match |
| 45 | Adidas 39MM Black Analog Silicone Watch / AOFH24002 | Centrepoint | Fashion | 282 | 645 | 56.3 | 72.4 | 90.5 | price_match |
| 46 | Adidas 39MM Blue Analog Silicone Watch / AOFH25009 | Centrepoint | Fashion | 282 | 645 | 56.3 | 72.4 | 90.5 | price_match |
| 47 | Guess Men's 42 MM Silver Analog Stainless Steel Watch / GW0662G1 | Centrepoint | Fashion | 368 | 735 | 49.9 | 72.4 | 90.5 | price_match |
| 52 | Adidas 32MM Black Analog Silicone Watch / AOST24082 | Centrepoint | Fashion | 245 | 560 | 56.2 | 72.2 | 90.5 | price_match |
| 53 | Adidas 37MM Green Analog Silicone Watch / AOSY24031 | Centrepoint | Fashion | 245 | 560 | 56.2 | 72.2 | 90.5 | price_match |

The test also turned up a scoring problem. When the new Sun & Sand Sports prices were added, two current Nike deals were promoted to "top deal": Pegasus 42 men's and Pegasus 42 SE women's. Both promotions are false, because the "comparable" products are different versions: the EasyOn, women's and plain models. This only happened in the test's combined file. The current shortlist still shows 32 good deals and no top deals. No scoring was changed. The smallest fix would be to count only exact product matches toward a top deal, and that change won't be made unless Ahmad wants it.

The recommendation is to use both methods together. Add Centrepoint's fragrance pages 1–2 and its watches page, since those 3 requests gave 22 verified good deals. Keep DealOasis for retailer variety and for electronics. Use the retailer's category first, with keywords as a fallback, and always check prices on the product page.

The limits are that each page was read once on one day, mostly page 1 only. Electronics couldn't be tested because those retailers block access. Four retailers' terms restrict commercial use without written permission, which also applies to the price checks the current method already runs.

Files: [discovery test report](../category-page-discovery-test/CATEGORY_PAGE_DISCOVERY_TEST.md), [source audit](../category-page-discovery-test/CATEGORY_SOURCE_AUDIT.csv), [measured comparison](../category-page-discovery-test/DISCOVERY_COMPARISON.csv), [all 747 products read](../category-page-discovery-test/CATEGORY_PAGE_PRODUCTS.csv), [23 new good deals](../category-page-discovery-test/CATEGORY_PAGE_GOOD_DEALS.csv), [verification of new deals](../category-page-discovery-test/VERIFICATION_NEW.csv), [combined shortlist](../category-page-discovery-test/COMBINED_SHORTLIST.csv), [categorization sample](../category-page-discovery-test/CATEGORIZATION_SAMPLE.csv). Public commit `cacdedc`.

---

## 3. Three-strategy ranking comparison and perfume source investigation (about 6:10 PM Dubai time)

The three-strategy comparison is done, and the evidence slightly favours strategy 3, where ordinary watches, bags and sunglasses count as medium priority. The margin over the current ranking is small, though. All three rankings were recomputed by hand. They use the same 32 deals with identical scores, and strategies 1 and 2 match the published orders exactly. The current ranking hasn't been changed.

**Top 10 by strategy:**
- **1, original:** Lacoste watch, Guess GW0558L2 watch, Marshall Major V, Guess LUA bag, Guess GW0422G2 watch, Paco Rabanne 1 Million, Nike Shox TL, Nike Zoom Vomero 5, Elie Saab, Versace Eros.
- **2, current +2/+1:** Marshall Major V, Paco Rabanne 1 Million, Elie Saab, Versace Eros, Lacoste watch, Guess GW0558L2 watch, Anker MagGo power bank, Guess LUA bag, Hugo Boss No.1, Calvin Klein Sheer Beauty.
- **3, accessories medium:** Marshall Major V, Lacoste watch, Guess GW0558L2 watch, Paco Rabanne 1 Million, Guess LUA bag, Elie Saab, Versace Eros, Guess GW0422G2 watch, Anker MagGo power bank, Hugo Boss No.1.

**Ranks 11–20:**
- **1, original:** Anker, ASICS Versablast 4, Hugo Boss, Calvin Klein, Nike Shox Ride 2, Guess Seductive, Burberry Brit, Nike Pegasus 42, Nike Pegasus Premium, Ray-Ban Jack.
- **2, current:** Guess Seductive, Burberry Brit, Guess GW0422G2 watch, Nike Shox TL, Nike Zoom Vomero 5, ASICS, Nike Shox Ride 2, Nike Pegasus 42, Nike Pegasus Premium, Guess 1981 Los Angeles.
- **3, accessories medium:** Calvin Klein, Guess Seductive, Burberry Brit, Nike Shox TL, Nike Zoom Vomero 5, Ray-Ban Jack, ASICS, Nike Shox Ride 2, Nike Pegasus 42, Nike Pegasus Premium.

**Averages and mix:**

| | Original | Current | Accessories medium |
|---|---|---|---|
| Top 10 average Deal Score / confidence | 76.68 / 87.6 | 76.32 / 88.6 | 76.49 / 88.3 |
| Top 20 average Deal Score / confidence | 75.71 / 87.95 | 75.61 / 88.1 | 75.71 / 87.95 |
| Top 10 mix | 3 perfume, 1 electronics, 6 fashion | 5 perfume, 2 electronics or accessories, 3 fashion | 4 perfume, 2 electronics or accessories, 4 fashion |
| Top 10 from Centrepoint | 6 (60%) | 7 (70%) | 7 (70%) |
| Top 20 from Centrepoint | 11 (55%) | 11 (55%) | 11 (55%) |

Centrepoint holds a majority of the top 10 and top 20 under all three strategies. The ranking rule only changes its top-10 share. It makes up 45.9% of all collected records because its whole listing was read, and its deals qualify at about the same rate as other retailers' (5.2% against 6.0%). So it's over-represented in what is collected, not unusually good.

**Strong deals pushed down:** the current ranking pushes down 8 strong deals, and 3 of them leave the top 10. Strategy 3 pushes down 9, but by fewer places overall, and none leave the top 20. Its top 20 is exactly the same 20 deals as the original. "Strong" here means an original top-20 deal with a re-verified price, confidence of at least 83 and a "good" analyst label, which is a judgment.

**Weak deals promoted:** neither strategy promotes a deal the analyst judged weak. The current ranking does bring one borderline deal into the top 20: Guess 1981 Los Angeles EDT, with a Deal Score of 72.3 and a claimed 78% discount that the pipeline flags as unreliable. Strategy 3 leaves it at 21st. The current ranking also places a lower-scored deal above a higher-scored one 27 times, against 13 times for strategy 3.

**Data quality:** all 32 retailer pages were re-read between 5:24 and 5:28 PM Dubai time, and all 32 prices still match and are in stock. None has a comparable price from another retailer, so every discount is the retailer's own claim. Centrepoint's reduced perfumes claim a median 57% off, against about 30% for its fashion and beauty, so treat the perfume discounts as unproven.

**Why all 8 perfume deals come from Centrepoint:** because of source coverage, not because the market only has Centrepoint perfumes.
- Only 168 of Centrepoint's 6,543 beauty items were read, about 2.6%.
- DealOasis has no beauty or perfume category. Its newest 330 deals had only 6 perfume-like deals, and none qualified.
- A scan of 297 older DealOasis deals found 18 more perfume-like deals, from Faces, Carrefour, Reef Perfumes and Al Majed Oud, including Lancôme, Gucci and Montblanc. They're 4–7 days old, so they were outside the window used.
- Scored with the unchanged pipeline, those 18 gave 1 good deal, 10 for review and 7 rejected. The good one is Lancôme Trésor Midnight Rose at Faces, AED 227.5, which still matched at 6:03 PM. It wasn't added to the shortlist.
- Three Carrefour perfumes were rejected only because Carrefour's price can't be read automatically.
- The category-page test backs this up: Centrepoint's fragrance pages alone gave 15 new good perfumes.

What's still unknown is whether Centrepoint's or Faces' perfume prices are the best available, and what's in the 486 older DealOasis deals not yet read.

The recommendation is strategy 3, if ordinary watches, bags and sunglasses are seen as medium-priority lifestyle products. It keeps the original top 20 intact, raises priority items in the top 10 from 4 to 6, and causes fewer and smaller jumps over better-scored deals than the current ranking. The current ranking is a reasonable choice if all fashion should be kept strictly low. The bigger gain, though, is in coverage rather than the ranking rule. The cheapest next step is to read older DealOasis deals and add Centrepoint's fragrance pages. The ranking was not changed and neither step was started.

### Three-strategy ranking comparison (all 32)

| Product | Category | Retailer | Deal Score | Confidence | S1 original | S2 current | S3 accessories medium | Recheck |
|---|---|---|---|---|---|---|---|---|
| Lacoste Mens 2011218 Multi Dial Watch 44 mm, Green | Fashion | Brands For Less | 77.8 | 82.5 | 1 | 5 | 2 | price_match |
| Guess Women's 40 MM Gold Chronograph Stainless Steel Watch / GW0558L2 | Fashion | Centrepoint | 77.5 | 88.5 | 2 | 6 | 3 | price_match |
| Marshall Major V Wireless Headphone, Black | Electronics | Lulu | 77.5 | 84.5 | 3 | 1 | 1 | price_match |
| Guess LUA SMALL Studded Hobo Shoulder Bag | Fashion | Centrepoint | 77.3 | 88.5 | 4 | 8 | 5 | price_match |
| Guess Men's 42MM Black Chronograph Silicone Watch / GW0422G2 | Fashion | Centrepoint | 76.5 | 88.5 | 5 | 13 | 8 | price_match |
| Paco Rabanne 1 Million Eau De Toilette - 200 ml | Perfume & fragrances | Centrepoint | 76.3 | 91.5 | 6 | 2 | 4 | price_match |
| Nike Shox TL Women's Shoes | Fashion | Nike | 76.2 | 85.5 | 7 | 14 | 14 | price_match |
| Nike Zoom Vomero 5 Men's Shoes | Fashion | Nike | 76.0 | 83.5 | 8 | 15 | 15 | price_match |
| Elie Saab Le Parfum EDP Vaporisateur for Women - 90 ml | Perfume & fragrances | Centrepoint | 75.9 | 91.5 | 9 | 3 | 6 | price_match |
| Versace Eros Pour Femme EDP Natural Spray for Women - 100 ml | Perfume & fragrances | Centrepoint | 75.8 | 91.5 | 10 | 4 | 7 | price_match |
| Anker MagGo Power Bank, 10000mAh, Black, A1654H11 | Smartphones & accessories | Lulu | 75.4 | 84.5 | 11 | 7 | 9 | price_match |
| ASICS Men's VERSABLAST 4 Running Shoes Black | Sportswear & lifestyle | Sun & Sand Sports | 75.1 | 91.5 | 12 | 16 | 17 | price_match |
| Hugo Boss No.1 Eau de Toilette for Men - 100 ml | Perfume & fragrances | Centrepoint | 74.9 | 91.5 | 13 | 9 | 10 | price_match |
| Calvin Klein Sheer Beauty Eau De Toilette for Women - 100 ml | Perfume & fragrances | Centrepoint | 74.8 | 91.5 | 14 | 10 | 11 | price_match |
| Nike Shox Ride 2 Men's Shoes | Fashion | Nike | 74.7 | 85.5 | 15 | 17 | 18 | price_match |
| Guess Seductive EDT Spray - 75 ml | Perfume & fragrances | Centrepoint | 74.6 | 91.5 | 16 | 11 | 12 | price_match |
| Burberry Women's Brit EDP Spray - 100 ml | Perfume & fragrances | Centrepoint | 74.6 | 91.5 | 17 | 12 | 13 | price_match |
| Nike Pegasus 42 Men's Road Running Shoes | Sportswear & lifestyle | Nike | 74.6 | 83.5 | 18 | 18 | 19 | price_match |
| Nike Pegasus Premium Women's Road Running Shoes | Sportswear & lifestyle | Nike | 74.5 | 83.5 | 19 | 19 | 20 | price_match |
| Ray-Ban Jack Geometric Sunglasses - 0RB3565 | Fashion | Centrepoint | 74.2 | 88.5 | 20 | 21 | 16 | price_match |
| Air Jordan 5 Retro "White Metallic" Men's Shoes | Fashion | Nike | 73.4 | 89.5 | 21 | 22 | 23 | price_match |
| Air Jordan 4 Retro 'Pearl Pink and Iced Carmine' Women's Shoe | Fashion | Nike | 73.4 | 89.5 | 22 | 23 | 24 | price_match |
| Nike Alphafly 3 Men's Road Racing Shoes | Fashion | Nike | 73.4 | 83.5 | 23 | 24 | 25 | price_match |
| Michael Kors Men Brand Logo Hooded Jacket, Olive | Fashion | Brands For Less | 73.1 | 83.5 | 24 | 25 | 27 | price_match |
| Guess Women's Gold Analog Leather Strap Watch / GW0608L2 | Fashion | Centrepoint | 72.6 | 90.5 | 25 | 26 | 22 | price_match |
| Timberland Women's Classic Boat Mules Beige | Fashion | Sun & Sand Sports | 72.3 | 91.5 | 26 | 27 | 28 | price_match |
| Guess Men's 1981 Los Angeles EDT Spray - 100 ml | Perfume & fragrances | Centrepoint | 72.3 | 91.5 | 27 | 20 | 21 | price_match |
| Nike Kylian Mbapp Academy Football White | Sportswear & lifestyle | Sun & Sand Sports | 72.3 | 90.5 | 28 | 28 | 29 | price_match |
| Levi's 555 Relaxed Straight Fit Blue 5-Pockets Men's Jeans Inseam 32 | Fashion | Centrepoint | 72.3 | 83.5 | 29 | 29 | 30 | price_match |
| Under Armour UA Undeniable 5.0 Duffel Bag (Small) Black | Sportswear & lifestyle | Sun & Sand Sports | 72.1 | 90.5 | 30 | 30 | 26 | price_match |
| New Balance Women's 327 Shoes White | Fashion | Sun & Sand Sports | 72.1 | 89.5 | 31 | 31 | 31 | price_match |
| Michael Kors Women Plain Trench Coat, Brown | Fashion | Brands For Less | 72.1 | 83.5 | 32 | 32 | 32 | price_match |

Files: [comparison report](../deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.md), [per-product comparison](../deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.csv), [perfume investigation](../deal-optimization/ranking-strategy-comparison/PERFUME_SOURCE_INVESTIGATION.md), [older perfume scoring](../deal-optimization/ranking-strategy-comparison/counterfactual/perfume_counterfactual_scored.csv), [live recheck](../deal-optimization/ranking-strategy-comparison/data/live_recheck_2026-12-10.csv). Public commit `b938ff0`.

---

## 4. Index of every file in this repository

### (repo root)

- [CHANGELOG.md](../CHANGELOG.md)
- [ENVIRONMENT.md](../ENVIRONMENT.md)
- [LIVE_DATA_CHECK.md](../LIVE_DATA_CHECK.md)
- [PHASE2_REVIEW.md](../PHASE2_REVIEW.md)
- [README.md](../README.md)
- [SOURCE_AUDIT.md](../SOURCE_AUDIT.md)
- [SOURCE_AUDIT_MATRIX.csv](../SOURCE_AUDIT_MATRIX.csv)
- [STATUS_FOR_REVIEW.md](../STATUS_FOR_REVIEW.md)

### reports

- [reports/CHAT_REPORT_2026-12-10_deal-optimization.md](../reports/CHAT_REPORT_2026-12-10_deal-optimization.md)
- [reports/PUBLIC_REPORT_2026-12-10_all_results.md](../reports/PUBLIC_REPORT_2026-12-10_all_results.md) (this report)
- [reports/PUBLIC_REPORT_2026-12-11_day2_extraction.md](../reports/PUBLIC_REPORT_2026-12-11_day2_extraction.md) (day-2 extraction rerun, Dec 11)

### deal-optimization

- [deal-optimization/.gitignore](../deal-optimization/.gitignore)
- [deal-optimization/DEAL_FILTERING_METHODOLOGY.md](../deal-optimization/DEAL_FILTERING_METHODOLOGY.md)
- [deal-optimization/FILTER_OPTIMIZATION_RESULTS.md](../deal-optimization/FILTER_OPTIMIZATION_RESULTS.md)
- [deal-optimization/FINAL_CATEGORY_SHORTLISTS.csv](../deal-optimization/FINAL_CATEGORY_SHORTLISTS.csv)
- [deal-optimization/FINAL_DEAL_SHORTLIST.csv](../deal-optimization/FINAL_DEAL_SHORTLIST.csv)
- [deal-optimization/FINAL_RECOMMENDATION.md](../deal-optimization/FINAL_RECOMMENDATION.md)
- [deal-optimization/OPTIMIZATION_TEST_LOG.md](../deal-optimization/OPTIMIZATION_TEST_LOG.md)
- [deal-optimization/README.md](../deal-optimization/README.md)
- [deal-optimization/REJECTED_DEALS_ANALYSIS.csv](../deal-optimization/REJECTED_DEALS_ANALYSIS.csv)
- [deal-optimization/SCORING_MODEL.md](../deal-optimization/SCORING_MODEL.md)
- [deal-optimization/SOURCE_QUALITY_REPORT.md](../deal-optimization/SOURCE_QUALITY_REPORT.md)
- [deal-optimization/VERIFICATION_RESULTS.csv](../deal-optimization/VERIFICATION_RESULTS.csv)
- [deal-optimization/category-priority/CATEGORY_PRIORITY_COMPARISON.csv](../deal-optimization/category-priority/CATEGORY_PRIORITY_COMPARISON.csv)
- [deal-optimization/category-priority/CATEGORY_PRIORITY_TEST.md](../deal-optimization/category-priority/CATEGORY_PRIORITY_TEST.md)
- [deal-optimization/category-priority/REVISED_DAILY_SHORTLIST.csv](../deal-optimization/category-priority/REVISED_DAILY_SHORTLIST.csv)
- [deal-optimization/category-priority/category_priority.py](../deal-optimization/category-priority/category_priority.py)
- [deal-optimization/category-priority/results.json](../deal-optimization/category-priority/results.json)
- [deal-optimization/configs/FINAL_CONFIG.json](../deal-optimization/configs/FINAL_CONFIG.json)
- [deal-optimization/configs/R2_balanced.json](../deal-optimization/configs/R2_balanced.json)
- [deal-optimization/configs/R2_permissive.json](../deal-optimization/configs/R2_permissive.json)
- [deal-optimization/configs/R2_strict.json](../deal-optimization/configs/R2_strict.json)
- [deal-optimization/configs/R3_W0_initial.json](../deal-optimization/configs/R3_W0_initial.json)
- [deal-optimization/configs/R3_W1_claimed_cap60.json](../deal-optimization/configs/R3_W1_claimed_cap60.json)
- [deal-optimization/configs/R3_W2_commercial.json](../deal-optimization/configs/R3_W2_commercial.json)
- [deal-optimization/configs/R3_W3_discount_led.json](../deal-optimization/configs/R3_W3_discount_led.json)
- [deal-optimization/configs/R3_W4_desirability.json](../deal-optimization/configs/R3_W4_desirability.json)
- [deal-optimization/configs/R3_W5_no_votes.json](../deal-optimization/configs/R3_W5_no_votes.json)
- [deal-optimization/configs/R5_A_W0_rules.json](../deal-optimization/configs/R5_A_W0_rules.json)
- [deal-optimization/configs/R5_B_cap50_rules.json](../deal-optimization/configs/R5_B_cap50_rules.json)
- [deal-optimization/configs/R5_C_W4_cap50_rules.json](../deal-optimization/configs/R5_C_W4_cap50_rules.json)
- [deal-optimization/configs/R5_D_W2_cap50_rules.json](../deal-optimization/configs/R5_D_W2_cap50_rules.json)
- [deal-optimization/configs/R5_E_cap60_rules.json](../deal-optimization/configs/R5_E_cap60_rules.json)
- [deal-optimization/configs/R5b_A_W0_rules.json](../deal-optimization/configs/R5b_A_W0_rules.json)
- [deal-optimization/configs/R5b_B_cap50_rules.json](../deal-optimization/configs/R5b_B_cap50_rules.json)
- [deal-optimization/configs/R5b_C_W4_cap50_rules.json](../deal-optimization/configs/R5b_C_W4_cap50_rules.json)
- [deal-optimization/configs/R5b_D_W2_cap50_rules.json](../deal-optimization/configs/R5b_D_W2_cap50_rules.json)
- [deal-optimization/configs/R5b_E_cap60_rules.json](../deal-optimization/configs/R5b_E_cap60_rules.json)
- [deal-optimization/configs/R6_W0_good70_70.json](../deal-optimization/configs/R6_W0_good70_70.json)
- [deal-optimization/configs/R6_W0_good72_75.json](../deal-optimization/configs/R6_W0_good72_75.json)
- [deal-optimization/configs/R6_W0_good75_75.json](../deal-optimization/configs/R6_W0_good75_75.json)
- [deal-optimization/configs/R6_W0_good75_80.json](../deal-optimization/configs/R6_W0_good75_80.json)
- [deal-optimization/configs/R6_W4_good70_70.json](../deal-optimization/configs/R6_W4_good70_70.json)
- [deal-optimization/configs/R6_W4_good72_75.json](../deal-optimization/configs/R6_W4_good72_75.json)
- [deal-optimization/configs/R6_W4_good75_75.json](../deal-optimization/configs/R6_W4_good75_75.json)
- [deal-optimization/configs/R6_W4_good75_80.json](../deal-optimization/configs/R6_W4_good75_80.json)
- [deal-optimization/configs/W0_initial_balanced.json](../deal-optimization/configs/W0_initial_balanced.json)
- [deal-optimization/data/analyst_labels.csv](../deal-optimization/data/analyst_labels.csv)
- [deal-optimization/data/centrepoint/runs/2026-12-10_pm/access_log.jsonl](../deal-optimization/data/centrepoint/runs/2026-12-10_pm/access_log.jsonl)
- [deal-optimization/data/centrepoint/runs/2026-12-10_pm/centrepoint_pages.json](../deal-optimization/data/centrepoint/runs/2026-12-10_pm/centrepoint_pages.json)
- [deal-optimization/data/centrepoint/runs/2026-12-10_pm/centrepoint_products.csv](../deal-optimization/data/centrepoint/runs/2026-12-10_pm/centrepoint_products.csv)
- [deal-optimization/data/dealoasis_older_deals_2026-12-10_pm.csv](../deal-optimization/data/dealoasis_older_deals_2026-12-10_pm.csv)
- [deal-optimization/data/dealoasis_snapshot_2026-12-10_pm.csv](../deal-optimization/data/dealoasis_snapshot_2026-12-10_pm.csv)
- [deal-optimization/data/final_recheck.csv](../deal-optimization/data/final_recheck.csv)
- [deal-optimization/data/final_shortlist_uids.txt](../deal-optimization/data/final_shortlist_uids.txt)
- [deal-optimization/data/image_checks.csv](../deal-optimization/data/image_checks.csv)
- [deal-optimization/data/retailer_checks.csv](../deal-optimization/data/retailer_checks.csv)
- [deal-optimization/data/round4_batch1_uids.txt](../deal-optimization/data/round4_batch1_uids.txt)
- [deal-optimization/data/round4_batch2_uids.txt](../deal-optimization/data/round4_batch2_uids.txt)
- [deal-optimization/data/universe.csv](../deal-optimization/data/universe.csv)
- [deal-optimization/evidence/RAW_FILES_PRIVATE.txt](../deal-optimization/evidence/RAW_FILES_PRIVATE.txt)
- [deal-optimization/evidence/access_log.jsonl](../deal-optimization/evidence/access_log.jsonl)
- [deal-optimization/evidence/check_images.log](../deal-optimization/evidence/check_images.log)
- [deal-optimization/evidence/check_images2.log](../deal-optimization/evidence/check_images2.log)
- [deal-optimization/evidence/final_recheck.log](../deal-optimization/evidence/final_recheck.log)
- [deal-optimization/evidence/snapshot_dealoasis.log](../deal-optimization/evidence/snapshot_dealoasis.log)
- [deal-optimization/evidence/snapshot_dealoasis_older.log](../deal-optimization/evidence/snapshot_dealoasis_older.log)
- [deal-optimization/evidence/verify_batch1.log](../deal-optimization/evidence/verify_batch1.log)
- [deal-optimization/evidence/verify_batch2.log](../deal-optimization/evidence/verify_batch2.log)
- [deal-optimization/ranking-strategy-comparison/PERFUME_SOURCE_INVESTIGATION.md](../deal-optimization/ranking-strategy-comparison/PERFUME_SOURCE_INVESTIGATION.md)
- [deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.csv](../deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.csv)
- [deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.md](../deal-optimization/ranking-strategy-comparison/RANKING_STRATEGY_COMPARISON.md)
- [deal-optimization/ranking-strategy-comparison/counterfactual/README.md](../deal-optimization/ranking-strategy-comparison/counterfactual/README.md)
- [deal-optimization/ranking-strategy-comparison/counterfactual/access_log.jsonl](../deal-optimization/ranking-strategy-comparison/counterfactual/access_log.jsonl)
- [deal-optimization/ranking-strategy-comparison/counterfactual/candidate_urls.txt](../deal-optimization/ranking-strategy-comparison/counterfactual/candidate_urls.txt)
- [deal-optimization/ranking-strategy-comparison/counterfactual/perfume_counterfactual_scored.csv](../deal-optimization/ranking-strategy-comparison/counterfactual/perfume_counterfactual_scored.csv)
- [deal-optimization/ranking-strategy-comparison/counterfactual/setup_isolated_copy.py](../deal-optimization/ranking-strategy-comparison/counterfactual/setup_isolated_copy.py)
- [deal-optimization/ranking-strategy-comparison/data/dealoasis_extra_scan.csv](../deal-optimization/ranking-strategy-comparison/data/dealoasis_extra_scan.csv)
- [deal-optimization/ranking-strategy-comparison/data/dealoasis_robots_2026-12-10.txt](../deal-optimization/ranking-strategy-comparison/data/dealoasis_robots_2026-12-10.txt)
- [deal-optimization/ranking-strategy-comparison/data/dealoasis_scan_access_log.jsonl](../deal-optimization/ranking-strategy-comparison/data/dealoasis_scan_access_log.jsonl)
- [deal-optimization/ranking-strategy-comparison/data/live_recheck_2026-12-10.csv](../deal-optimization/ranking-strategy-comparison/data/live_recheck_2026-12-10.csv)
- [deal-optimization/ranking-strategy-comparison/data/live_recheck_access_log.jsonl](../deal-optimization/ranking-strategy-comparison/data/live_recheck_access_log.jsonl)
- [deal-optimization/ranking-strategy-comparison/dealoasis_perfume_scan.py](../deal-optimization/ranking-strategy-comparison/dealoasis_perfume_scan.py)
- [deal-optimization/ranking-strategy-comparison/ranking_strategy_comparison.py](../deal-optimization/ranking-strategy-comparison/ranking_strategy_comparison.py)
- [deal-optimization/ranking-strategy-comparison/results.json](../deal-optimization/ranking-strategy-comparison/results.json)
- [deal-optimization/results/FINAL/metrics.json](../deal-optimization/results/FINAL/metrics.json)
- [deal-optimization/results/FINAL/scored.csv](../deal-optimization/results/FINAL/scored.csv)
- [deal-optimization/results/R1_baseline/baseline_shortlist_full_deal_set.csv](../deal-optimization/results/R1_baseline/baseline_shortlist_full_deal_set.csv)
- [deal-optimization/results/R1_baseline/baseline_shortlist_morning130.csv](../deal-optimization/results/R1_baseline/baseline_shortlist_morning130.csv)
- [deal-optimization/results/R1_baseline/metrics.json](../deal-optimization/results/R1_baseline/metrics.json)
- [deal-optimization/results/R2_filters/R2-balanced/metrics.json](../deal-optimization/results/R2_filters/R2-balanced/metrics.json)
- [deal-optimization/results/R2_filters/R2-balanced/pipeline_stdout.txt](../deal-optimization/results/R2_filters/R2-balanced/pipeline_stdout.txt)
- [deal-optimization/results/R2_filters/R2-permissive/metrics.json](../deal-optimization/results/R2_filters/R2-permissive/metrics.json)
- [deal-optimization/results/R2_filters/R2-permissive/pipeline_stdout.txt](../deal-optimization/results/R2_filters/R2-permissive/pipeline_stdout.txt)
- [deal-optimization/results/R2_filters/R2-strict/metrics.json](../deal-optimization/results/R2_filters/R2-strict/metrics.json)
- [deal-optimization/results/R2_filters/R2-strict/pipeline_stdout.txt](../deal-optimization/results/R2_filters/R2-strict/pipeline_stdout.txt)
- [deal-optimization/results/R2_filters/summary.json](../deal-optimization/results/R2_filters/summary.json)
- [deal-optimization/results/R3_weights/R3-W0-initial/metrics.json](../deal-optimization/results/R3_weights/R3-W0-initial/metrics.json)
- [deal-optimization/results/R3_weights/R3-W0-initial/pipeline_stdout.txt](../deal-optimization/results/R3_weights/R3-W0-initial/pipeline_stdout.txt)
- [deal-optimization/results/R3_weights/R3-W1-claimed-cap60/metrics.json](../deal-optimization/results/R3_weights/R3-W1-claimed-cap60/metrics.json)
- [deal-optimization/results/R3_weights/R3-W1-claimed-cap60/pipeline_stdout.txt](../deal-optimization/results/R3_weights/R3-W1-claimed-cap60/pipeline_stdout.txt)
- [deal-optimization/results/R3_weights/R3-W2-commercial/metrics.json](../deal-optimization/results/R3_weights/R3-W2-commercial/metrics.json)
- [deal-optimization/results/R3_weights/R3-W2-commercial/pipeline_stdout.txt](../deal-optimization/results/R3_weights/R3-W2-commercial/pipeline_stdout.txt)
- [deal-optimization/results/R3_weights/R3-W3-discount-led/metrics.json](../deal-optimization/results/R3_weights/R3-W3-discount-led/metrics.json)
- [deal-optimization/results/R3_weights/R3-W3-discount-led/pipeline_stdout.txt](../deal-optimization/results/R3_weights/R3-W3-discount-led/pipeline_stdout.txt)
- [deal-optimization/results/R3_weights/R3-W4-desirability/metrics.json](../deal-optimization/results/R3_weights/R3-W4-desirability/metrics.json)
- [deal-optimization/results/R3_weights/R3-W4-desirability/pipeline_stdout.txt](../deal-optimization/results/R3_weights/R3-W4-desirability/pipeline_stdout.txt)
- [deal-optimization/results/R3_weights/R3-W5-no-votes/metrics.json](../deal-optimization/results/R3_weights/R3-W5-no-votes/metrics.json)
- [deal-optimization/results/R3_weights/R3-W5-no-votes/pipeline_stdout.txt](../deal-optimization/results/R3_weights/R3-W5-no-votes/pipeline_stdout.txt)
- [deal-optimization/results/R3_weights/summary.json](../deal-optimization/results/R3_weights/summary.json)
- [deal-optimization/results/R5_error_fixes/R5-A-W0+rules/metrics.json](../deal-optimization/results/R5_error_fixes/R5-A-W0+rules/metrics.json)
- [deal-optimization/results/R5_error_fixes/R5-A-W0+rules/pipeline_stdout.txt](../deal-optimization/results/R5_error_fixes/R5-A-W0+rules/pipeline_stdout.txt)
- [deal-optimization/results/R5_error_fixes/R5-B-cap50+rules/metrics.json](../deal-optimization/results/R5_error_fixes/R5-B-cap50+rules/metrics.json)
- [deal-optimization/results/R5_error_fixes/R5-B-cap50+rules/pipeline_stdout.txt](../deal-optimization/results/R5_error_fixes/R5-B-cap50+rules/pipeline_stdout.txt)
- [deal-optimization/results/R5_error_fixes/R5-C-W4-desirability-cap50+rules/metrics.json](../deal-optimization/results/R5_error_fixes/R5-C-W4-desirability-cap50+rules/metrics.json)
- [deal-optimization/results/R5_error_fixes/R5-C-W4-desirability-cap50+rules/pipeline_stdout.txt](../deal-optimization/results/R5_error_fixes/R5-C-W4-desirability-cap50+rules/pipeline_stdout.txt)
- [deal-optimization/results/R5_error_fixes/R5-D-W2-commercial-cap50+rules/metrics.json](../deal-optimization/results/R5_error_fixes/R5-D-W2-commercial-cap50+rules/metrics.json)
- [deal-optimization/results/R5_error_fixes/R5-D-W2-commercial-cap50+rules/pipeline_stdout.txt](../deal-optimization/results/R5_error_fixes/R5-D-W2-commercial-cap50+rules/pipeline_stdout.txt)
- [deal-optimization/results/R5_error_fixes/R5-E-cap60+rules/metrics.json](../deal-optimization/results/R5_error_fixes/R5-E-cap60+rules/metrics.json)
- [deal-optimization/results/R5_error_fixes/R5-E-cap60+rules/pipeline_stdout.txt](../deal-optimization/results/R5_error_fixes/R5-E-cap60+rules/pipeline_stdout.txt)
- [deal-optimization/results/R5_error_fixes/summary.json](../deal-optimization/results/R5_error_fixes/summary.json)
- [deal-optimization/results/R5b_error_fixes_iter2/R5b-A-W0+rules/metrics.json](../deal-optimization/results/R5b_error_fixes_iter2/R5b-A-W0+rules/metrics.json)
- [deal-optimization/results/R5b_error_fixes_iter2/R5b-A-W0+rules/pipeline_stdout.txt](../deal-optimization/results/R5b_error_fixes_iter2/R5b-A-W0+rules/pipeline_stdout.txt)
- [deal-optimization/results/R5b_error_fixes_iter2/R5b-B-cap50+rules/metrics.json](../deal-optimization/results/R5b_error_fixes_iter2/R5b-B-cap50+rules/metrics.json)
- [deal-optimization/results/R5b_error_fixes_iter2/R5b-B-cap50+rules/pipeline_stdout.txt](../deal-optimization/results/R5b_error_fixes_iter2/R5b-B-cap50+rules/pipeline_stdout.txt)
- [deal-optimization/results/R5b_error_fixes_iter2/R5b-C-W4-desirability-cap50+rules/metrics.json](../deal-optimization/results/R5b_error_fixes_iter2/R5b-C-W4-desirability-cap50+rules/metrics.json)
- [deal-optimization/results/R5b_error_fixes_iter2/R5b-C-W4-desirability-cap50+rules/pipeline_stdout.txt](../deal-optimization/results/R5b_error_fixes_iter2/R5b-C-W4-desirability-cap50+rules/pipeline_stdout.txt)
- [deal-optimization/results/R5b_error_fixes_iter2/R5b-D-W2-commercial-cap50+rules/metrics.json](../deal-optimization/results/R5b_error_fixes_iter2/R5b-D-W2-commercial-cap50+rules/metrics.json)
- [deal-optimization/results/R5b_error_fixes_iter2/R5b-D-W2-commercial-cap50+rules/pipeline_stdout.txt](../deal-optimization/results/R5b_error_fixes_iter2/R5b-D-W2-commercial-cap50+rules/pipeline_stdout.txt)
- [deal-optimization/results/R5b_error_fixes_iter2/R5b-E-cap60+rules/metrics.json](../deal-optimization/results/R5b_error_fixes_iter2/R5b-E-cap60+rules/metrics.json)
- [deal-optimization/results/R5b_error_fixes_iter2/R5b-E-cap60+rules/pipeline_stdout.txt](../deal-optimization/results/R5b_error_fixes_iter2/R5b-E-cap60+rules/pipeline_stdout.txt)
- [deal-optimization/results/R5b_error_fixes_iter2/summary.json](../deal-optimization/results/R5b_error_fixes_iter2/summary.json)
- [deal-optimization/results/R6_sensitivity/availability+5.json](../deal-optimization/results/R6_sensitivity/availability+5.json)
- [deal-optimization/results/R6_sensitivity/availability+5/metrics.json](../deal-optimization/results/R6_sensitivity/availability+5/metrics.json)
- [deal-optimization/results/R6_sensitivity/availability-5.json](../deal-optimization/results/R6_sensitivity/availability-5.json)
- [deal-optimization/results/R6_sensitivity/availability-5/metrics.json](../deal-optimization/results/R6_sensitivity/availability-5/metrics.json)
- [deal-optimization/results/R6_sensitivity/base.json](../deal-optimization/results/R6_sensitivity/base.json)
- [deal-optimization/results/R6_sensitivity/base/metrics.json](../deal-optimization/results/R6_sensitivity/base/metrics.json)
- [deal-optimization/results/R6_sensitivity/commercial+5.json](../deal-optimization/results/R6_sensitivity/commercial+5.json)
- [deal-optimization/results/R6_sensitivity/commercial+5/metrics.json](../deal-optimization/results/R6_sensitivity/commercial+5/metrics.json)
- [deal-optimization/results/R6_sensitivity/commercial-5.json](../deal-optimization/results/R6_sensitivity/commercial-5.json)
- [deal-optimization/results/R6_sensitivity/commercial-5/metrics.json](../deal-optimization/results/R6_sensitivity/commercial-5/metrics.json)
- [deal-optimization/results/R6_sensitivity/desirability+5.json](../deal-optimization/results/R6_sensitivity/desirability+5.json)
- [deal-optimization/results/R6_sensitivity/desirability+5/metrics.json](../deal-optimization/results/R6_sensitivity/desirability+5/metrics.json)
- [deal-optimization/results/R6_sensitivity/desirability-5.json](../deal-optimization/results/R6_sensitivity/desirability-5.json)
- [deal-optimization/results/R6_sensitivity/desirability-5/metrics.json](../deal-optimization/results/R6_sensitivity/desirability-5/metrics.json)
- [deal-optimization/results/R6_sensitivity/discount_saving+5.json](../deal-optimization/results/R6_sensitivity/discount_saving+5.json)
- [deal-optimization/results/R6_sensitivity/discount_saving+5/metrics.json](../deal-optimization/results/R6_sensitivity/discount_saving+5/metrics.json)
- [deal-optimization/results/R6_sensitivity/discount_saving-5.json](../deal-optimization/results/R6_sensitivity/discount_saving-5.json)
- [deal-optimization/results/R6_sensitivity/discount_saving-5/metrics.json](../deal-optimization/results/R6_sensitivity/discount_saving-5/metrics.json)
- [deal-optimization/results/R6_sensitivity/good_deal_threshold+2.json](../deal-optimization/results/R6_sensitivity/good_deal_threshold+2.json)
- [deal-optimization/results/R6_sensitivity/good_deal_threshold+2/metrics.json](../deal-optimization/results/R6_sensitivity/good_deal_threshold+2/metrics.json)
- [deal-optimization/results/R6_sensitivity/good_deal_threshold-2.json](../deal-optimization/results/R6_sensitivity/good_deal_threshold-2.json)
- [deal-optimization/results/R6_sensitivity/good_deal_threshold-2/metrics.json](../deal-optimization/results/R6_sensitivity/good_deal_threshold-2/metrics.json)
- [deal-optimization/results/R6_sensitivity/price_adv+5.json](../deal-optimization/results/R6_sensitivity/price_adv+5.json)
- [deal-optimization/results/R6_sensitivity/price_adv+5/metrics.json](../deal-optimization/results/R6_sensitivity/price_adv+5/metrics.json)
- [deal-optimization/results/R6_sensitivity/price_adv-5.json](../deal-optimization/results/R6_sensitivity/price_adv-5.json)
- [deal-optimization/results/R6_sensitivity/price_adv-5/metrics.json](../deal-optimization/results/R6_sensitivity/price_adv-5/metrics.json)
- [deal-optimization/results/R6_sensitivity/relevance+5.json](../deal-optimization/results/R6_sensitivity/relevance+5.json)
- [deal-optimization/results/R6_sensitivity/relevance+5/metrics.json](../deal-optimization/results/R6_sensitivity/relevance+5/metrics.json)
- [deal-optimization/results/R6_sensitivity/relevance-5.json](../deal-optimization/results/R6_sensitivity/relevance-5.json)
- [deal-optimization/results/R6_sensitivity/relevance-5/metrics.json](../deal-optimization/results/R6_sensitivity/relevance-5/metrics.json)
- [deal-optimization/results/R6_sensitivity/stability.json](../deal-optimization/results/R6_sensitivity/stability.json)
- [deal-optimization/results/R6_sensitivity/summary.json](../deal-optimization/results/R6_sensitivity/summary.json)
- [deal-optimization/results/R6_thresholds/R6-W0-good70-70/metrics.json](../deal-optimization/results/R6_thresholds/R6-W0-good70-70/metrics.json)
- [deal-optimization/results/R6_thresholds/R6-W0-good70-70/pipeline_stdout.txt](../deal-optimization/results/R6_thresholds/R6-W0-good70-70/pipeline_stdout.txt)
- [deal-optimization/results/R6_thresholds/R6-W0-good72-75/metrics.json](../deal-optimization/results/R6_thresholds/R6-W0-good72-75/metrics.json)
- [deal-optimization/results/R6_thresholds/R6-W0-good72-75/pipeline_stdout.txt](../deal-optimization/results/R6_thresholds/R6-W0-good72-75/pipeline_stdout.txt)
- [deal-optimization/results/R6_thresholds/R6-W0-good75-75/metrics.json](../deal-optimization/results/R6_thresholds/R6-W0-good75-75/metrics.json)
- [deal-optimization/results/R6_thresholds/R6-W0-good75-75/pipeline_stdout.txt](../deal-optimization/results/R6_thresholds/R6-W0-good75-75/pipeline_stdout.txt)
- [deal-optimization/results/R6_thresholds/R6-W0-good75-80/metrics.json](../deal-optimization/results/R6_thresholds/R6-W0-good75-80/metrics.json)
- [deal-optimization/results/R6_thresholds/R6-W0-good75-80/pipeline_stdout.txt](../deal-optimization/results/R6_thresholds/R6-W0-good75-80/pipeline_stdout.txt)
- [deal-optimization/results/R6_thresholds/R6-W4-good70-70/metrics.json](../deal-optimization/results/R6_thresholds/R6-W4-good70-70/metrics.json)
- [deal-optimization/results/R6_thresholds/R6-W4-good70-70/pipeline_stdout.txt](../deal-optimization/results/R6_thresholds/R6-W4-good70-70/pipeline_stdout.txt)
- [deal-optimization/results/R6_thresholds/R6-W4-good72-75/metrics.json](../deal-optimization/results/R6_thresholds/R6-W4-good72-75/metrics.json)
- [deal-optimization/results/R6_thresholds/R6-W4-good72-75/pipeline_stdout.txt](../deal-optimization/results/R6_thresholds/R6-W4-good72-75/pipeline_stdout.txt)
- [deal-optimization/results/R6_thresholds/R6-W4-good75-75/metrics.json](../deal-optimization/results/R6_thresholds/R6-W4-good75-75/metrics.json)
- [deal-optimization/results/R6_thresholds/R6-W4-good75-75/pipeline_stdout.txt](../deal-optimization/results/R6_thresholds/R6-W4-good75-75/pipeline_stdout.txt)
- [deal-optimization/results/R6_thresholds/R6-W4-good75-80/metrics.json](../deal-optimization/results/R6_thresholds/R6-W4-good75-80/metrics.json)
- [deal-optimization/results/R6_thresholds/R6-W4-good75-80/pipeline_stdout.txt](../deal-optimization/results/R6_thresholds/R6-W4-good75-80/pipeline_stdout.txt)
- [deal-optimization/results/R6_thresholds/summary.json](../deal-optimization/results/R6_thresholds/summary.json)
- [deal-optimization/results/final_shortlist_table.md](../deal-optimization/results/final_shortlist_table.md)
- [deal-optimization/results/round_tables.md](../deal-optimization/results/round_tables.md)
- [deal-optimization/scripts/baseline.py](../deal-optimization/scripts/baseline.py)
- [deal-optimization/scripts/build_universe.py](../deal-optimization/scripts/build_universe.py)
- [deal-optimization/scripts/centrepoint/collect_centrepoint.py](../deal-optimization/scripts/centrepoint/collect_centrepoint.py)
- [deal-optimization/scripts/centrepoint/common.py](../deal-optimization/scripts/centrepoint/common.py)
- [deal-optimization/scripts/centrepoint/verify_centrepoint.py](../deal-optimization/scripts/centrepoint/verify_centrepoint.py)
- [deal-optimization/scripts/check_images.py](../deal-optimization/scripts/check_images.py)
- [deal-optimization/scripts/common_do.py](../deal-optimization/scripts/common_do.py)
- [deal-optimization/scripts/evaluate.py](../deal-optimization/scripts/evaluate.py)
- [deal-optimization/scripts/identity.py](../deal-optimization/scripts/identity.py)
- [deal-optimization/scripts/labels_older.py](../deal-optimization/scripts/labels_older.py)
- [deal-optimization/scripts/make_deliverables.py](../deal-optimization/scripts/make_deliverables.py)
- [deal-optimization/scripts/make_labels.py](../deal-optimization/scripts/make_labels.py)
- [deal-optimization/scripts/pipeline.py](../deal-optimization/scripts/pipeline.py)
- [deal-optimization/scripts/run_rounds.py](../deal-optimization/scripts/run_rounds.py)
- [deal-optimization/scripts/sensitivity.py](../deal-optimization/scripts/sensitivity.py)
- [deal-optimization/scripts/snapshot_dealoasis.py](../deal-optimization/scripts/snapshot_dealoasis.py)
- [deal-optimization/scripts/verify_retailers.py](../deal-optimization/scripts/verify_retailers.py)

### category-page-discovery-test

- [category-page-discovery-test/CATEGORIZATION_SAMPLE.csv](../category-page-discovery-test/CATEGORIZATION_SAMPLE.csv)
- [category-page-discovery-test/CATEGORY_PAGE_DISCOVERY_TEST.md](../category-page-discovery-test/CATEGORY_PAGE_DISCOVERY_TEST.md)
- [category-page-discovery-test/CATEGORY_PAGE_GOOD_DEALS.csv](../category-page-discovery-test/CATEGORY_PAGE_GOOD_DEALS.csv)
- [category-page-discovery-test/CATEGORY_PAGE_PRODUCTS.csv](../category-page-discovery-test/CATEGORY_PAGE_PRODUCTS.csv)
- [category-page-discovery-test/CATEGORY_SOURCE_AUDIT.csv](../category-page-discovery-test/CATEGORY_SOURCE_AUDIT.csv)
- [category-page-discovery-test/COMBINED_SHORTLIST.csv](../category-page-discovery-test/COMBINED_SHORTLIST.csv)
- [category-page-discovery-test/DISCOVERY_COMPARISON.csv](../category-page-discovery-test/DISCOVERY_COMPARISON.csv)
- [category-page-discovery-test/README.md](../category-page-discovery-test/README.md)
- [category-page-discovery-test/VERIFICATION_NEW.csv](../category-page-discovery-test/VERIFICATION_NEW.csv)
- [category-page-discovery-test/data/cat_sample_current_uids.txt](../category-page-discovery-test/data/cat_sample_current_uids.txt)
- [category-page-discovery-test/data/cat_sample_new_uids.txt](../category-page-discovery-test/data/cat_sample_new_uids.txt)
- [category-page-discovery-test/data/category_page_products.csv](../category-page-discovery-test/data/category_page_products.csv)
- [category-page-discovery-test/data/image_checks.csv](../category-page-discovery-test/data/image_checks.csv)
- [category-page-discovery-test/data/new_image_checks.csv](../category-page-discovery-test/data/new_image_checks.csv)
- [category-page-discovery-test/data/new_records.csv](../category-page-discovery-test/data/new_records.csv)
- [category-page-discovery-test/data/new_retailer_checks.csv](../category-page-discovery-test/data/new_retailer_checks.csv)
- [category-page-discovery-test/data/page_stats.json](../category-page-discovery-test/data/page_stats.json)
- [category-page-discovery-test/data/retailer_checks.csv](../category-page-discovery-test/data/retailer_checks.csv)
- [category-page-discovery-test/data/universe.csv](../category-page-discovery-test/data/universe.csv)
- [category-page-discovery-test/data/verify_candidates.txt](../category-page-discovery-test/data/verify_candidates.txt)
- [category-page-discovery-test/data/verify_targets.json](../category-page-discovery-test/data/verify_targets.json)
- [category-page-discovery-test/data/verify_targets.txt](../category-page-discovery-test/data/verify_targets.txt)
- [category-page-discovery-test/evidence/access_log.jsonl](../category-page-discovery-test/evidence/access_log.jsonl)
- [category-page-discovery-test/evidence/audit_probe.json](../category-page-discovery-test/evidence/audit_probe.json)
- [category-page-discovery-test/evidence/audit_probe.log](../category-page-discovery-test/evidence/audit_probe.log)
- [category-page-discovery-test/evidence/collect_category_pages.log](../category-page-discovery-test/evidence/collect_category_pages.log)
- [category-page-discovery-test/evidence/terms_scan.json](../category-page-discovery-test/evidence/terms_scan.json)
- [category-page-discovery-test/evidence/terms_scan.log](../category-page-discovery-test/evidence/terms_scan.log)
- [category-page-discovery-test/evidence/verify_new.log](../category-page-discovery-test/evidence/verify_new.log)
- [category-page-discovery-test/prescreen/data/image_checks.csv](../category-page-discovery-test/prescreen/data/image_checks.csv)
- [category-page-discovery-test/prescreen/data/retailer_checks.csv](../category-page-discovery-test/prescreen/data/retailer_checks.csv)
- [category-page-discovery-test/prescreen/data/universe.csv](../category-page-discovery-test/prescreen/data/universe.csv)
- [category-page-discovery-test/prescreen/out/metrics.json](../category-page-discovery-test/prescreen/out/metrics.json)
- [category-page-discovery-test/prescreen/out/scored.csv](../category-page-discovery-test/prescreen/out/scored.csv)
- [category-page-discovery-test/prescreen/scripts/identity.py](../category-page-discovery-test/prescreen/scripts/identity.py)
- [category-page-discovery-test/prescreen/scripts/pipeline.py](../category-page-discovery-test/prescreen/scripts/pipeline.py)
- [category-page-discovery-test/results/_variant_keyword_category/data/image_checks.csv](../category-page-discovery-test/results/_variant_keyword_category/data/image_checks.csv)
- [category-page-discovery-test/results/_variant_keyword_category/data/retailer_checks.csv](../category-page-discovery-test/results/_variant_keyword_category/data/retailer_checks.csv)
- [category-page-discovery-test/results/_variant_keyword_category/data/universe.csv](../category-page-discovery-test/results/_variant_keyword_category/data/universe.csv)
- [category-page-discovery-test/results/_variant_keyword_category/scripts/identity.py](../category-page-discovery-test/results/_variant_keyword_category/scripts/identity.py)
- [category-page-discovery-test/results/_variant_keyword_category/scripts/pipeline.py](../category-page-discovery-test/results/_variant_keyword_category/scripts/pipeline.py)
- [category-page-discovery-test/results/combined_keyword_category/metrics.json](../category-page-discovery-test/results/combined_keyword_category/metrics.json)
- [category-page-discovery-test/results/combined_keyword_category/scored.csv](../category-page-discovery-test/results/combined_keyword_category/scored.csv)
- [category-page-discovery-test/results/combined_retailer_category/metrics.json](../category-page-discovery-test/results/combined_retailer_category/metrics.json)
- [category-page-discovery-test/results/combined_retailer_category/scored.csv](../category-page-discovery-test/results/combined_retailer_category/scored.csv)
- [category-page-discovery-test/results/compare.log](../category-page-discovery-test/results/compare.log)
- [category-page-discovery-test/results/metrics.json](../category-page-discovery-test/results/metrics.json)
- [category-page-discovery-test/scripts/audit_probe.py](../category-page-discovery-test/scripts/audit_probe.py)
- [category-page-discovery-test/scripts/build_cpd_universe.py](../category-page-discovery-test/scripts/build_cpd_universe.py)
- [category-page-discovery-test/scripts/categorization_check.py](../category-page-discovery-test/scripts/categorization_check.py)
- [category-page-discovery-test/scripts/centrepoint/common.py](../category-page-discovery-test/scripts/centrepoint/common.py)
- [category-page-discovery-test/scripts/centrepoint/verify_centrepoint.py](../category-page-discovery-test/scripts/centrepoint/verify_centrepoint.py)
- [category-page-discovery-test/scripts/check_images.py](../category-page-discovery-test/scripts/check_images.py)
- [category-page-discovery-test/scripts/collect_category_pages.py](../category-page-discovery-test/scripts/collect_category_pages.py)
- [category-page-discovery-test/scripts/common_cpd.py](../category-page-discovery-test/scripts/common_cpd.py)
- [category-page-discovery-test/scripts/common_do.py](../category-page-discovery-test/scripts/common_do.py)
- [category-page-discovery-test/scripts/compare.py](../category-page-discovery-test/scripts/compare.py)
- [category-page-discovery-test/scripts/identity.py](../category-page-discovery-test/scripts/identity.py)
- [category-page-discovery-test/scripts/pipeline.py](../category-page-discovery-test/scripts/pipeline.py)
- [category-page-discovery-test/scripts/prescreen.py](../category-page-discovery-test/scripts/prescreen.py)
- [category-page-discovery-test/scripts/run_final.py](../category-page-discovery-test/scripts/run_final.py)
- [category-page-discovery-test/scripts/terms_scan.py](../category-page-discovery-test/scripts/terms_scan.py)
- [category-page-discovery-test/scripts/verify_new.py](../category-page-discovery-test/scripts/verify_new.py)
- [category-page-discovery-test/scripts/verify_retailers.py](../category-page-discovery-test/scripts/verify_retailers.py)

### aggregator-research

- [aggregator-research/AGGREGATOR_COMPARISON.csv](../aggregator-research/AGGREGATOR_COMPARISON.csv)
- [aggregator-research/AGGREGATOR_RESEARCH.md](../aggregator-research/AGGREGATOR_RESEARCH.md)
- [aggregator-research/DAILY_WORKFLOW_TEST.md](../aggregator-research/DAILY_WORKFLOW_TEST.md)
- [aggregator-research/DATA_VERIFICATION_REPORT.md](../aggregator-research/DATA_VERIFICATION_REPORT.md)
- [aggregator-research/README.md](../aggregator-research/README.md)
- [aggregator-research/REAL_AGGREGATOR_DATA/daily_candidates_recheck_2026-12-10.csv](../aggregator-research/REAL_AGGREGATOR_DATA/daily_candidates_recheck_2026-12-10.csv)
- [aggregator-research/REAL_AGGREGATOR_DATA/daily_shortlist_2026-12-10.csv](../aggregator-research/REAL_AGGREGATOR_DATA/daily_shortlist_2026-12-10.csv)
- [aggregator-research/REAL_AGGREGATOR_DATA/dealoasis_deals_2026-12-10.csv](../aggregator-research/REAL_AGGREGATOR_DATA/dealoasis_deals_2026-12-10.csv)
- [aggregator-research/REAL_AGGREGATOR_DATA/dealoasis_deals_2026-12-10_enriched.csv](../aggregator-research/REAL_AGGREGATOR_DATA/dealoasis_deals_2026-12-10_enriched.csv)
- [aggregator-research/REAL_AGGREGATOR_DATA/dealoasis_verification_sample_2026-12-10.csv](../aggregator-research/REAL_AGGREGATOR_DATA/dealoasis_verification_sample_2026-12-10.csv)
- [aggregator-research/RECOMMENDED_DATA_STRATEGY.md](../aggregator-research/RECOMMENDED_DATA_STRATEGY.md)
- [aggregator-research/evidence/RAW_FILES_PRIVATE.txt](../aggregator-research/evidence/RAW_FILES_PRIVATE.txt)
- [aggregator-research/evidence/access_log.jsonl](../aggregator-research/evidence/access_log.jsonl)
- [aggregator-research/evidence/analysis.json](../aggregator-research/evidence/analysis.json)
- [aggregator-research/evidence/collect_dealoasis.log](../aggregator-research/evidence/collect_dealoasis.log)
- [aggregator-research/evidence/daily_candidates_recheck_2026-12-10_run1.csv](../aggregator-research/evidence/daily_candidates_recheck_2026-12-10_run1.csv)
- [aggregator-research/evidence/daily_workflow_log_2026-12-10.json](../aggregator-research/evidence/daily_workflow_log_2026-12-10.json)
- [aggregator-research/evidence/daily_workflow_log_2026-12-10_run1.json](../aggregator-research/evidence/daily_workflow_log_2026-12-10_run1.json)
- [aggregator-research/evidence/screenshots/dealoasis_deal_page.png](../aggregator-research/evidence/screenshots/dealoasis_deal_page.png)
- [aggregator-research/evidence/screenshots/fynds_home_normal_browser.png](../aggregator-research/evidence/screenshots/fynds_home_normal_browser.png)
- [aggregator-research/evidence/screenshots/greedy_deals_cloudflare_check_headless.png](../aggregator-research/evidence/screenshots/greedy_deals_cloudflare_check_headless.png)
- [aggregator-research/evidence/screenshots/retailer_puma_backpack_verified.png](../aggregator-research/evidence/screenshots/retailer_puma_backpack_verified.png)
- [aggregator-research/evidence/verify_dealoasis.log](../aggregator-research/evidence/verify_dealoasis.log)
- [aggregator-research/scripts/analyze.py](../aggregator-research/scripts/analyze.py)
- [aggregator-research/scripts/collect_dealoasis.py](../aggregator-research/scripts/collect_dealoasis.py)
- [aggregator-research/scripts/common.py](../aggregator-research/scripts/common.py)
- [aggregator-research/scripts/daily_workflow.py](../aggregator-research/scripts/daily_workflow.py)
- [aggregator-research/scripts/fynds_terms_browser.py](../aggregator-research/scripts/fynds_terms_browser.py)
- [aggregator-research/scripts/probe_platforms.py](../aggregator-research/scripts/probe_platforms.py)
- [aggregator-research/scripts/probe_round2.py](../aggregator-research/scripts/probe_round2.py)
- [aggregator-research/scripts/probe_terms.py](../aggregator-research/scripts/probe_terms.py)
- [aggregator-research/scripts/screenshot_retailer.py](../aggregator-research/scripts/screenshot_retailer.py)
- [aggregator-research/scripts/screenshots.py](../aggregator-research/scripts/screenshots.py)
- [aggregator-research/scripts/verify_against_retailers.py](../aggregator-research/scripts/verify_against_retailers.py)

### feasibility

- [feasibility/extraction-test/README.md](../feasibility/extraction-test/README.md)
- [feasibility/extraction-test/REPORT_FIELD_ACCURACY.md](../feasibility/extraction-test/REPORT_FIELD_ACCURACY.md)
- [feasibility/extraction-test/REPORT_SOURCE_RELIABILITY.md](../feasibility/extraction-test/REPORT_SOURCE_RELIABILITY.md)
- [feasibility/extraction-test/runs/2026-12-10/RAW_FILES_PRIVATE.txt](../feasibility/extraction-test/runs/2026-12-10/RAW_FILES_PRIVATE.txt)
- [feasibility/extraction-test/runs/2026-12-10/access_log.jsonl](../feasibility/extraction-test/runs/2026-12-10/access_log.jsonl)
- [feasibility/extraction-test/runs/2026-12-10/access_summary.csv](../feasibility/extraction-test/runs/2026-12-10/access_summary.csv)
- [feasibility/extraction-test/runs/2026-12-10/centrepoint_pages.json](../feasibility/extraction-test/runs/2026-12-10/centrepoint_pages.json)
- [feasibility/extraction-test/runs/2026-12-10/centrepoint_pagination_terms.json](../feasibility/extraction-test/runs/2026-12-10/centrepoint_pagination_terms.json)
- [feasibility/extraction-test/runs/2026-12-10/centrepoint_products.csv](../feasibility/extraction-test/runs/2026-12-10/centrepoint_products.csv)
- [feasibility/extraction-test/runs/2026-12-10/centrepoint_verification.json](../feasibility/extraction-test/runs/2026-12-10/centrepoint_verification.json)
- [feasibility/extraction-test/runs/2026-12-10/noon_products.csv](../feasibility/extraction-test/runs/2026-12-10/noon_products.csv)
- [feasibility/extraction-test/runs/2026-12-10/screenshots/blocked_centrepoint_playwright_cloudflare_1130.png](../feasibility/extraction-test/runs/2026-12-10/screenshots/blocked_centrepoint_playwright_cloudflare_1130.png)
- [feasibility/extraction-test/runs/2026-12-10/screenshots/blocked_virgin_playwright_403_1130.png](../feasibility/extraction-test/runs/2026-12-10/screenshots/blocked_virgin_playwright_403_1130.png)
- [feasibility/extraction-test/runs/2026-12-10/screenshots/pdp_12298986Black.png](../feasibility/extraction-test/runs/2026-12-10/screenshots/pdp_12298986Black.png)
- [feasibility/extraction-test/runs/2026-12-10/screenshots/pdp_168462657.png](../feasibility/extraction-test/runs/2026-12-10/screenshots/pdp_168462657.png)
- [feasibility/extraction-test/runs/2026-12-10/virgin_products.csv](../feasibility/extraction-test/runs/2026-12-10/virgin_products.csv)
- [feasibility/extraction-test/scripts/access_check_blocked.py](../feasibility/extraction-test/scripts/access_check_blocked.py)
- [feasibility/extraction-test/scripts/access_summary.py](../feasibility/extraction-test/scripts/access_summary.py)
- [feasibility/extraction-test/scripts/centrepoint_pagination_terms.py](../feasibility/extraction-test/scripts/centrepoint_pagination_terms.py)
- [feasibility/extraction-test/scripts/collect_centrepoint.py](../feasibility/extraction-test/scripts/collect_centrepoint.py)
- [feasibility/extraction-test/scripts/common.py](../feasibility/extraction-test/scripts/common.py)
- [feasibility/extraction-test/scripts/compare_days.py](../feasibility/extraction-test/scripts/compare_days.py)
- [feasibility/extraction-test/scripts/probe_access.py](../feasibility/extraction-test/scripts/probe_access.py)
- [feasibility/extraction-test/scripts/pw_probe.py](../feasibility/extraction-test/scripts/pw_probe.py)
- [feasibility/extraction-test/scripts/render_evidence.py](../feasibility/extraction-test/scripts/render_evidence.py)
- [feasibility/extraction-test/scripts/run_day.sh](../feasibility/extraction-test/scripts/run_day.sh)
- [feasibility/extraction-test/scripts/verify_centrepoint.py](../feasibility/extraction-test/scripts/verify_centrepoint.py)

### tools

- [tools/probe.py](../tools/probe.py)
- [tools/targets_batch1.json](../tools/targets_batch1.json)
- [tools/targets_batch2.json](../tools/targets_batch2.json)

### docs

- [docs/PHASE2_INSTRUCTIONS.md](../docs/PHASE2_INSTRUCTIONS.md)
- [docs/PROJECT_MASTER_INSTRUCTIONS.txt](../docs/PROJECT_MASTER_INSTRUCTIONS.txt)
- [docs/REPOSITORIES.md](../docs/REPOSITORIES.md)

### evidence

- [evidence/adidas_uae_home.headers.txt](../evidence/adidas_uae_home.headers.txt)
- [evidence/adidas_uae_home.snippet.txt](../evidence/adidas_uae_home.snippet.txt)
- [evidence/adidas_uae_robots.headers.txt](../evidence/adidas_uae_robots.headers.txt)
- [evidence/adidas_uae_robots.snippet.txt](../evidence/adidas_uae_robots.snippet.txt)
- [evidence/amazon_pdp.hdr](../evidence/amazon_pdp.hdr)
- [evidence/amazon_uae_deals.headers.txt](../evidence/amazon_uae_deals.headers.txt)
- [evidence/amazon_uae_deals.snippet.txt](../evidence/amazon_uae_deals.snippet.txt)
- [evidence/amazon_uae_robots.headers.txt](../evidence/amazon_uae_robots.headers.txt)
- [evidence/amazon_uae_robots.snippet.txt](../evidence/amazon_uae_robots.snippet.txt)
- [evidence/amazon_uae_search.headers.txt](../evidence/amazon_uae_search.headers.txt)
- [evidence/amazon_uae_search.snippet.txt](../evidence/amazon_uae_search.snippet.txt)
- [evidence/bfl_plp.hdr](../evidence/bfl_plp.hdr)
- [evidence/boots_uae_home.headers.txt](../evidence/boots_uae_home.headers.txt)
- [evidence/boots_uae_home.snippet.txt](../evidence/boots_uae_home.snippet.txt)
- [evidence/boots_uae_robots.headers.txt](../evidence/boots_uae_robots.headers.txt)
- [evidence/boots_uae_robots.snippet.txt](../evidence/boots_uae_robots.snippet.txt)
- [evidence/brands_for_less_home.headers.txt](../evidence/brands_for_less_home.headers.txt)
- [evidence/brands_for_less_home.snippet.txt](../evidence/brands_for_less_home.snippet.txt)
- [evidence/brands_for_less_robots.headers.txt](../evidence/brands_for_less_robots.headers.txt)
- [evidence/brands_for_less_robots.snippet.txt](../evidence/brands_for_less_robots.snippet.txt)
- [evidence/carrefour_uae_home.headers.txt](../evidence/carrefour_uae_home.headers.txt)
- [evidence/carrefour_uae_home.snippet.txt](../evidence/carrefour_uae_home.snippet.txt)
- [evidence/carrefour_uae_robots.headers.txt](../evidence/carrefour_uae_robots.headers.txt)
- [evidence/carrefour_uae_robots.snippet.txt](../evidence/carrefour_uae_robots.snippet.txt)
- [evidence/carrefour_uae_search.headers.txt](../evidence/carrefour_uae_search.headers.txt)
- [evidence/carrefour_uae_search.snippet.txt](../evidence/carrefour_uae_search.snippet.txt)
- [evidence/centrepoint_home.headers.txt](../evidence/centrepoint_home.headers.txt)
- [evidence/centrepoint_home.snippet.txt](../evidence/centrepoint_home.snippet.txt)
- [evidence/centrepoint_plp.hdr](../evidence/centrepoint_plp.hdr)
- [evidence/centrepoint_robots.headers.txt](../evidence/centrepoint_robots.headers.txt)
- [evidence/centrepoint_robots.snippet.txt](../evidence/centrepoint_robots.snippet.txt)
- [evidence/clicflyer_home.headers.txt](../evidence/clicflyer_home.headers.txt)
- [evidence/clicflyer_home.snippet.txt](../evidence/clicflyer_home.snippet.txt)
- [evidence/clicflyer_robots.headers.txt](../evidence/clicflyer_robots.headers.txt)
- [evidence/clicflyer_robots.snippet.txt](../evidence/clicflyer_robots.snippet.txt)
- [evidence/d4d_cat.hdr](../evidence/d4d_cat.hdr)
- [evidence/d4d_online_home.headers.txt](../evidence/d4d_online_home.headers.txt)
- [evidence/d4d_online_home.snippet.txt](../evidence/d4d_online_home.snippet.txt)
- [evidence/d4d_online_robots.headers.txt](../evidence/d4d_online_robots.headers.txt)
- [evidence/d4d_online_robots.snippet.txt](../evidence/d4d_online_robots.snippet.txt)
- [evidence/dealhabibi_home.headers.txt](../evidence/dealhabibi_home.headers.txt)
- [evidence/dealhabibi_home.snippet.txt](../evidence/dealhabibi_home.snippet.txt)
- [evidence/dealhabibi_robots.headers.txt](../evidence/dealhabibi_robots.headers.txt)
- [evidence/dealhabibi_robots.snippet.txt](../evidence/dealhabibi_robots.snippet.txt)
- [evidence/dealoasis_deal.hdr](../evidence/dealoasis_deal.hdr)
- [evidence/dealoasis_home.headers.txt](../evidence/dealoasis_home.headers.txt)
- [evidence/dealoasis_home.snippet.txt](../evidence/dealoasis_home.snippet.txt)
- [evidence/dealoasis_robots.headers.txt](../evidence/dealoasis_robots.headers.txt)
- [evidence/dealoasis_robots.snippet.txt](../evidence/dealoasis_robots.snippet.txt)
- [evidence/dubaipoints_deals.headers.txt](../evidence/dubaipoints_deals.headers.txt)
- [evidence/dubaipoints_deals.snippet.txt](../evidence/dubaipoints_deals.snippet.txt)
- [evidence/dubaipoints_robots.headers.txt](../evidence/dubaipoints_robots.headers.txt)
- [evidence/dubaipoints_robots.snippet.txt](../evidence/dubaipoints_robots.snippet.txt)
- [evidence/emax_home.headers.txt](../evidence/emax_home.headers.txt)
- [evidence/emax_home.snippet.txt](../evidence/emax_home.snippet.txt)
- [evidence/emax_pdp.hdr](../evidence/emax_pdp.hdr)
- [evidence/emax_robots.headers.txt](../evidence/emax_robots.headers.txt)
- [evidence/emax_robots.snippet.txt](../evidence/emax_robots.snippet.txt)
- [evidence/faces_pdp.hdr](../evidence/faces_pdp.hdr)
- [evidence/faces_uae_home.headers.txt](../evidence/faces_uae_home.headers.txt)
- [evidence/faces_uae_home.snippet.txt](../evidence/faces_uae_home.snippet.txt)
- [evidence/faces_uae_robots.headers.txt](../evidence/faces_uae_robots.headers.txt)
- [evidence/faces_uae_robots.snippet.txt](../evidence/faces_uae_robots.snippet.txt)
- [evidence/greedy_ae_home.headers.txt](../evidence/greedy_ae_home.headers.txt)
- [evidence/greedy_ae_home.snippet.txt](../evidence/greedy_ae_home.snippet.txt)
- [evidence/greedy_ae_robots.headers.txt](../evidence/greedy_ae_robots.headers.txt)
- [evidence/greedy_ae_robots.snippet.txt](../evidence/greedy_ae_robots.snippet.txt)
- [evidence/greedy_pdp.hdr](../evidence/greedy_pdp.hdr)
- [evidence/jumbo_home.headers.txt](../evidence/jumbo_home.headers.txt)
- [evidence/jumbo_home.snippet.txt](../evidence/jumbo_home.snippet.txt)
- [evidence/jumbo_pdp.hdr](../evidence/jumbo_pdp.hdr)
- [evidence/jumbo_robots.headers.txt](../evidence/jumbo_robots.headers.txt)
- [evidence/jumbo_robots.snippet.txt](../evidence/jumbo_robots.snippet.txt)
- [evidence/lulu_hypermarket_home.headers.txt](../evidence/lulu_hypermarket_home.headers.txt)
- [evidence/lulu_hypermarket_home.snippet.txt](../evidence/lulu_hypermarket_home.snippet.txt)
- [evidence/lulu_hypermarket_robots.headers.txt](../evidence/lulu_hypermarket_robots.headers.txt)
- [evidence/lulu_hypermarket_robots.snippet.txt](../evidence/lulu_hypermarket_robots.snippet.txt)
- [evidence/namshi_home.headers.txt](../evidence/namshi_home.headers.txt)
- [evidence/namshi_home.snippet.txt](../evidence/namshi_home.snippet.txt)
- [evidence/namshi_robots.headers.txt](../evidence/namshi_robots.headers.txt)
- [evidence/namshi_robots.snippet.txt](../evidence/namshi_robots.snippet.txt)
- [evidence/namshi_search.hdr](../evidence/namshi_search.hdr)
- [evidence/nike_plp.hdr](../evidence/nike_plp.hdr)
- [evidence/nike_uae_home.headers.txt](../evidence/nike_uae_home.headers.txt)
- [evidence/nike_uae_home.snippet.txt](../evidence/nike_uae_home.snippet.txt)
- [evidence/nike_uae_robots.headers.txt](../evidence/nike_uae_robots.headers.txt)
- [evidence/nike_uae_robots.snippet.txt](../evidence/nike_uae_robots.snippet.txt)
- [evidence/noon_pdp.hdr](../evidence/noon_pdp.hdr)
- [evidence/noon_uae_deals.headers.txt](../evidence/noon_uae_deals.headers.txt)
- [evidence/noon_uae_deals.snippet.txt](../evidence/noon_uae_deals.snippet.txt)
- [evidence/noon_uae_home.headers.txt](../evidence/noon_uae_home.headers.txt)
- [evidence/noon_uae_home.snippet.txt](../evidence/noon_uae_home.snippet.txt)
- [evidence/noon_uae_robots.headers.txt](../evidence/noon_uae_robots.headers.txt)
- [evidence/noon_uae_robots.snippet.txt](../evidence/noon_uae_robots.snippet.txt)
- [evidence/noon_uae_search.headers.txt](../evidence/noon_uae_search.headers.txt)
- [evidence/noon_uae_search.snippet.txt](../evidence/noon_uae_search.snippet.txt)
- [evidence/pagination_check.json](../evidence/pagination_check.json)
- [evidence/pricegate_home.headers.txt](../evidence/pricegate_home.headers.txt)
- [evidence/pricegate_home.snippet.txt](../evidence/pricegate_home.snippet.txt)
- [evidence/pricegate_robots.headers.txt](../evidence/pricegate_robots.headers.txt)
- [evidence/pricegate_robots.snippet.txt](../evidence/pricegate_robots.snippet.txt)
- [evidence/probe_batch1.json](../evidence/probe_batch1.json)
- [evidence/probe_batch2.json](../evidence/probe_batch2.json)
- [evidence/product_page_extraction.json](../evidence/product_page_extraction.json)
- [evidence/robots_analysis.json](../evidence/robots_analysis.json)
- [evidence/sasta_ae_home.headers.txt](../evidence/sasta_ae_home.headers.txt)
- [evidence/sasta_ae_home.snippet.txt](../evidence/sasta_ae_home.snippet.txt)
- [evidence/sasta_ae_robots.headers.txt](../evidence/sasta_ae_robots.headers.txt)
- [evidence/sasta_ae_robots.snippet.txt](../evidence/sasta_ae_robots.snippet.txt)
- [evidence/sephora_uae_home.headers.txt](../evidence/sephora_uae_home.headers.txt)
- [evidence/sephora_uae_home.snippet.txt](../evidence/sephora_uae_home.snippet.txt)
- [evidence/sephora_uae_robots.headers.txt](../evidence/sephora_uae_robots.headers.txt)
- [evidence/sephora_uae_robots.snippet.txt](../evidence/sephora_uae_robots.snippet.txt)
- [evidence/sharaf_dg_home.headers.txt](../evidence/sharaf_dg_home.headers.txt)
- [evidence/sharaf_dg_home.snippet.txt](../evidence/sharaf_dg_home.snippet.txt)
- [evidence/sharaf_dg_pdp_cloudflare_challenge.snippet.txt](../evidence/sharaf_dg_pdp_cloudflare_challenge.snippet.txt)
- [evidence/sharaf_dg_robots.headers.txt](../evidence/sharaf_dg_robots.headers.txt)
- [evidence/sharaf_dg_robots.snippet.txt](../evidence/sharaf_dg_robots.snippet.txt)
- [evidence/sharaf_dg_search.headers.txt](../evidence/sharaf_dg_search.headers.txt)
- [evidence/sharaf_dg_search.snippet.txt](../evidence/sharaf_dg_search.snippet.txt)
- [evidence/sharaf_pdp.hdr](../evidence/sharaf_pdp.hdr)
- [evidence/sitemap_check.txt](../evidence/sitemap_check.txt)
- [evidence/terms_of_use_excerpts.json](../evidence/terms_of_use_excerpts.json)
- [evidence/virgin_megastore_home.headers.txt](../evidence/virgin_megastore_home.headers.txt)
- [evidence/virgin_megastore_home.snippet.txt](../evidence/virgin_megastore_home.snippet.txt)
- [evidence/virgin_megastore_robots.headers.txt](../evidence/virgin_megastore_robots.headers.txt)
- [evidence/virgin_megastore_robots.snippet.txt](../evidence/virgin_megastore_robots.snippet.txt)
- [evidence/virgin_pdp.hdr](../evidence/virgin_pdp.hdr)
