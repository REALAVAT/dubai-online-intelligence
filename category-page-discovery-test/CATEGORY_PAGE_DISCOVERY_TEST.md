# Category-page discovery test (Dec 10, 2026)

**Question (Ahmad):** instead of discovering deals through DealOasis and our own keyword categories, can we use the retailers' own category trees and sale/deals sections as the primary discovery source? Measured on real data today, against the current method, with the existing verification, scoring and thresholds unchanged.

**Short answer: partly.** Retailer category pages are a much cheaper and more relevant way to find **perfume** deals (and watches) at a retailer we can already read, and their categories are cleaner than our keyword classifier. They do **not** replace DealOasis: with the retailers we are allowed to read, they cover only 5 retailers (DealOasis: 24), give **zero** electronics, phone or accessory products, and beauty, skincare, haircare and appliance pages produced **zero** good deals under the existing thresholds. Sale sections were not better than plain category pages. Recommended: a hybrid, see the end.

Times are Dubai time (UTC+4). Collection 5:46–5:48 PM; retailer-page verification 5:52–5:56 PM.

## What was done

1. **Audit** of the retailers already in our sources: robots.txt (with a wildcard-aware parser), home page navigation, one probe per candidate page, and a keyword scan of each terms page. Table: [CATEGORY_SOURCE_AUDIT.csv](CATEGORY_SOURCE_AUDIT.csv).
2. **Collection:** 16 fixed pages, one plain GET each, 5 s apart, no retries, robots.txt checked first. These were 6 Centrepoint category pages (fragrance p1–p2, makeup, skincare, haircare, men's watches), Faces beauty sale p1–p2 and the perfume category, ACE small-appliance offers and clearance, Danube Home kitchen appliances and sale, Sun & Sand Sports shoe sale (lower-priority contrast) and Lulu deals and electronics. Only values in the server HTML were kept. Script: [scripts/collect_category_pages.py](scripts/collect_category_pages.py).
3. **Same pipeline:** the new records were built with the same identity functions (`identity.py`) and scored by an **unchanged copy** of `deal-optimization/scripts/pipeline.py` with `configs/FINAL_CONFIG.json` (GOOD = Deal ≥ 72 and Confidence ≥ 75; TOP = 80/80 plus a comparable price). The run was on the **combined** universe (the existing 582 records plus the new ones), so comparable prices across sources are found the same way as before.
4. **Verification at the retailer:** an unchanged copy of `verify_retailers.py` (one GET per product page, no retries) plus image checks were run on every new record that could reach GOOD (a best-case pre-screen picked 26), plus a fixed random sample of 4 discounted listings per non-Centrepoint retailer (16) to measure listing reliability. That made 42 product pages.
5. **Categorisation check:** a random sample of 60 new records and 30 current DealOasis records, labelled by the analyst. These labels are judgements, not measured data.

**Inputs handled without loosening anything:** new sources have no DealOasis community votes, so they are treated like Centrepoint today (missing votes = 0). 16 Faces tiles with no readable price were not scored; they are counted as extraction failures. Faces "was" prices were accepted only when the tile is styled as on sale and the list price minus the analytics discount equals the shown price, because otherwise the number belongs to another size.

## Audit: who organises products this way

| Retailer | Category tree in page | Sale / offers section | Readable with plain HTTP | Retailer category on each product | Notes |
|---|---|---|---|---|---|
| Centrepoint | yes | none usable (the `&discount=` filter is disallowed by robots.txt) | yes | yes, breadcrumb | Category pages carry the was-price, so discounts are visible anyway |
| Faces | yes | yes, `/en/beauty-sale` | yes, first page only (`?start=48` returned page 1 again; `&sz=` is disallowed) | yes | Multi-size perfumes show a "from" price |
| ACE | yes | yes, offers (small appliances, clearance, "under AED X") | yes | page name only | Clearance is a mixed bag |
| Danube Home | yes | yes, `/c/sale` (but `/c/clearance-sale/` and `/danube-deals/` are disallowed) | yes | yes, 3 levels | Brand missing on 51 of 96 products |
| Sun & Sand Sports | yes | yes, `/sale/...` | yes | yes | Contrast only |
| Lulu | yes | yes, `/deals/` | **no**: product grid loads in the browser from `/api/`, which robots.txt disallows | n/a | Not collected |
| Brands For Less, Homes R Us | client-rendered nav / yes | – | not tested (kept the test small) | – | |
| Amazon, Noon, Sharaf DG, Virgin, Ounass, Namshi, Farfetch | – | deals pages exist | blocked (403) or no response earlier today; **not retried** | – | All electronics/phone priority retailers are here |

**Terms:** Faces, ACE, Sun & Sand Sports and Lulu all restrict commercial use of site content without written permission (quotes in [evidence/terms_scan.json](evidence/terms_scan.json)). Centrepoint's and Danube's terms pages are client-rendered and could not be read with plain HTTP. This applies equally to the current method, which already reads these retailers' product pages to verify prices, so **written permission or a legal read is needed before either method runs commercially.**

## Measured comparison (same definitions for both)

A = current discovery (DealOasis deal pages + 3 Centrepoint listing pages). B = retailer category/sale pages (this test). Full table: [DISCOVERY_COMPARISON.csv](DISCOVERY_COMPARISON.csv). "Deals" = products with a retailer-claimed previous price. Discounts are **retailer-claimed**.

| Measure | A. Current | B. Category/sale pages | B1. Sale pages only | B2. Category pages only |
|---|---|---|---|---|
| Page requests | 333 | 16 | 7 (incl. Lulu deals, no data) | 9 (incl. Lulu electronics, no data) |
| Products read | 582 | 739 priced (747 unique) | 149 | 590 |
| Deals | 416 | 435 | 127 | 308 |
| Deals per page request | 1.25 | 27.2 | 18.1 | 34.2 |
| Highest-priority share of deals | 21.6% | **47.8%** | 17.3% | 60.4% |
| Highest + secondary share | 37.5% | **75.4%** | 80.3% | 73.4% |
| Retailers with deals | **24** | 5 | 4 | 2 |
| Largest retailer share | 24.3% (Centrepoint) | 61.6% (Centrepoint) | 37.8% (Danube) | 87.0% (Centrepoint) |
| Concentration (HHI, 0–1) | **0.091** | 0.432 | 0.284 | 0.774 |
| Median claimed discount | 37.1% | 32.7% | 30.4% | 34.2% |
| Claimed discount > 75% (suspicious) | 17 | 4 | 2 | 2 |
| GOOD deals (existing thresholds) | 32 | **23 new** | 1 | 22 |
| of which highest-priority | 10 | **16** (all perfume) | 1 | 15 |
| Retailers among GOOD | 5 | 2 (Centrepoint 22, Faces 1) | 1 | 1 |

**Deals by category** (A → B): perfume 13 → **136**, beauty & skincare 36 → 72, home appliances 13 → 59, home & living 46 → 51, electronics 24 → **0**, smartphones & accessories 15 → **0**, laptops 2 → 0, fashion 210 → 97, sportswear 45 → 9.

101 of the 747 new products were already in A (Centrepoint's beauty listing). None of the 23 new GOOD deals were in A.

### The five questions

1. **Better coverage?** For perfume, beauty and appliances, yes: 10× the perfume deals and 2× the beauty deals from 16 requests instead of 333. For electronics, phones and accessories, **no**. There were 0 products, because the retailers that sell them either blocked us earlier today or load products in the browser (Lulu).
2. **More relevant?** Yes on category pages (60% highest-priority vs 22%). Sale sections were **not** more relevant at the highest tier (17%): Danube's sale page is mostly furniture and ACE clearance is mixed.
3. **More diverse retailers?** **No, worse.** 5 retailers instead of 24, and Centrepoint supplies 62% of deals and 22 of 23 new GOOD deals. In the combined shortlist Centrepoint goes from 14 of 32 to 36 of 56.
4. **Better discount opportunities?** More good deals in priority categories: **23 new GOOD, 16 of them perfumes**. The median claimed discount is lower (32.7% vs 37.1%), but there are far fewer suspicious >75% claims (4 vs 17). Sale pages gave 1 GOOD from 127 deals; plain category pages gave 22 from 308. Beauty (makeup, skin, hair): 0 GOOD. 36 of 72 beauty deals save less than AED 25 (median price AED 72.5), and the best reached Deal Score 53.9. Appliances: 0 GOOD. The best was 62.6, a Nutricook kettle; tier-2 or missing brands cap desirability. None of the 23 has a comparable price at another retailer, the same weakness as the current list.
5. **Cleaner categorisation?** Yes. On 60 sampled new products the retailer category was right 54 times, uninformative 6 times (ACE clearance) and **never wrong**. That came after I fixed one error in my own mapping, where "Furniture > TV & Media Units" was read as electronics. Our keyword classifier was right 50/60 on the same products. It misses perfumes without "EDP" in the name and appliances such as "Espresso machine with milk frother", which it called grocery. Retailer category first, keyword fallback: 58/60. DealOasis' own category on 30 current records: 22 right, 4 wrong, 4 "General". The keyword classifier on DealOasis titles: 29/30. Effect on qualification: **none**. A sensitivity run using keyword categories for the new records produced the same 23 GOOD.

## Verification of the new products (retailer's own page, 5:52–5:56 PM)

| Retailer | Checked | Price match | Mismatch |
|---|---|---|---|
| Centrepoint (candidates) | 24 | 24 | 0 |
| Faces (1 candidate + 4 sample) | 5 | 1 | **4** |
| ACE (sample) | 4 | 4 | 0 |
| Danube Home (sample) | 4 | 4 | 0 |
| Sun & Sand Sports (1 candidate + 4 sample) | 5 | 5 | 0 |

All 23 new GOOD deals matched on the retailer page. **Faces listing prices are not reliable:** 4 of 4 sampled perfumes showed a lower "from" price on the listing than the product page's price (for example YSL Black Opium AED 399 listed vs AED 535.5 on the page), because the listing shows the smallest size. Faces listings therefore must always be re-checked on the product page.

## New GOOD deals (all verified, all retailer-claimed discounts, no comparable price)

[CATEGORY_PAGE_GOOD_DEALS.csv](CATEGORY_PAGE_GOOD_DEALS.csv). There are 16 perfumes from Centrepoint (15) and Faces (1), plus 7 watches from Centrepoint (6 Adidas, 1 Guess). Highest: Dolce & Gabbana Q EDP 100 ml AED 317 (was 755, 76.3 / 91.5), Armani Code EDT 125 ml AED 369 (76.1 / 91.5), YSL Kouros EDT 100 ml AED 330 (76.0 / 91.5), Elie Saab Girl of Now Shine 90 ml AED 291 (75.7 / 91.5), Burberry Weekend EDP 100 ml AED 139 (75.2 / 91.5). The one Faces deal is Lancôme Trésor Midnight Rose EDP at AED 227.5 (was 455, 73.0 / 87.5); its size is not stated on the listing. The 7 watches sit at 72.2–72.5, just over the cutoff. Five of them are near-identical Adidas silicone watches, so they add little.

Combined shortlist (current + new, same rules): [COMBINED_SHORTLIST.csv](COMBINED_SHORTLIST.csv), 56 items. All 32 current deals still qualify.

## A problem the new data exposed: two false TOP deals

Adding the Sun & Sand Sports prices made two **current** Nike deals jump to TOP DEAL, ranked 1 and 2 in the combined list:
- Nike Pegasus 42 men's at Nike, AED 399, 84.4 / 87.0. The "comparable" is SSS's **Pegasus 42 EasyOn** (a different model) and SSS's **women's** Pegasus 42.
- Nike Pegasus 42 SE women's at Nike, AED 449, 82.1 / 87.0. The "comparable" is SSS's plain women's Pegasus 42 (not SE).

Both are "probable" matches (title-token Jaccard 0.75). The matcher drops gender words and treats EasyOn and SE as minor. **These TOP labels are not trustworthy.** I did not change the scoring. The smallest fix, for Ahmad to approve, would be to let only **exact** comparables unlock TOP. This matters more as sources are added.

## Verdict

- **Use retailer category pages as an added discovery source where the evidence supports it, not as the primary source.** Centrepoint fragrance (pages 1–2) and Centrepoint watches yielded 22 verified GOOD deals from 3 requests. That is the best yield seen today.
- **Do not switch to sale sections as the main source.** They were less relevant at the top priority tier, and only 1 GOOD deal came from 127 sale-page deals.
- **Keep DealOasis** for retailer breadth (24 vs 5) and for electronics and phone deals, which no readable retailer category page gave us today.
- **Use the retailer category as the initial classification, with keyword fallback.** It was never wrong in the sample and fixes the keyword classifier's misses. It did not change which deals qualify.
- **Keep product-page verification mandatory.** Faces listing prices failed 4 of 4.
- Beauty, skincare, haircare and appliance pages do not produce GOOD deals under the current thresholds, mainly because savings are small and brands rank low. Showing those categories would need a threshold decision by Ahmad, not more pages.

## Limitations

- One day, one read per page, first page of most categories. Centrepoint alone was 504 of 806 rows.
- Electronics and phones could not be tested at all. Every relevant retailer was blocked or browser-only, and none was retried or bypassed.
- Only 42 product pages were verified. Non-candidate records were scored without a product-page check, so their confidence is lower by design. The best-case pre-screen showed they could not reach GOOD even if verified.
- Category labels and "right/wrong" judgements are the analyst's own.
- Terms on four retailers restrict commercial reuse; two could not be read.

## Files

- [CATEGORY_SOURCE_AUDIT.csv](CATEGORY_SOURCE_AUDIT.csv): per-source audit
- [DISCOVERY_COMPARISON.csv](DISCOVERY_COMPARISON.csv): A vs B vs B1/B2/B3 metrics
- [CATEGORY_PAGE_PRODUCTS.csv](CATEGORY_PAGE_PRODUCTS.csv): all 747 extracted products with retailer category, mapped category, keyword category, scores and verification
- [CATEGORY_PAGE_GOOD_DEALS.csv](CATEGORY_PAGE_GOOD_DEALS.csv): the 23 new GOOD deals
- [COMBINED_SHORTLIST.csv](COMBINED_SHORTLIST.csv): current + new under the same rules
- [VERIFICATION_NEW.csv](VERIFICATION_NEW.csv): the 42 product-page checks
- [CATEGORIZATION_SAMPLE.csv](CATEGORIZATION_SAMPLE.csv): the 90 labelled records
- [results/](results/): scored outputs (main run with retailer categories, sensitivity run with keyword categories) and metrics.json
- [scripts/](scripts/): `common_cpd.py`, `audit_probe.py`, `collect_category_pages.py`, `terms_scan.py`, `build_cpd_universe.py`, `prescreen.py`, `verify_new.py`, `run_final.py`, `compare.py`, `categorization_check.py`, plus unchanged copies of `pipeline.py`, `identity.py`, `verify_retailers.py`
- [evidence/](evidence/): access log (all 164 requests returned HTTP 200), page stats, terms scan, run logs. Raw HTML is in the private repo only.

Nothing in `deal-optimization/` was changed. The current ranking and shortlist are untouched.
