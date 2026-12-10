# Data verification report: DealOasis records checked against the original retailers

Run: 10 December 2026, Dubai time (UTC+4). Script: [scripts/verify_against_retailers.py](scripts/verify_against_retailers.py). Output: [REAL_AGGREGATOR_DATA/dealoasis_verification_sample_2026-12-10.csv](REAL_AGGREGATOR_DATA/dealoasis_verification_sample_2026-12-10.csv).

DealOasis is the only platform collected (see AGGREGATOR_RESEARCH.md for why). Nothing from Greedy, Sasta, Fynds, Pricena or D4D Online was exported or verified as a dataset.

## Sample

- 130 DealOasis deal records were collected between 12:03:21 and 12:17:26.
- A sample of **30 records** was spread across all **19 retailers** in the data, up to 2 per retailer, chosen with a fixed random seed.
- Each retailer product page was opened once with a plain GET, 5 s apart, between 12:17:52 and 12:21:23. Blocked pages were recorded and not retried.
- The price was read from the retailer page's structured data (JSON-LD Offer price) or price meta tags. A match means within 0.5% or AED 0.5.

## Result

| Outcome | Count |
|---|---|
| Current price **matches** the retailer page | **21** (20 via JSON-LD; 1 Centrepoint via the page's 'product:price:sale_price' meta, because Centrepoint's JSON-LD shows the old price) |
| Price differs from the retailer page | **0** |
| Retailer page **blocked**: HTTP 403 | 6 (Ounass 2, Virgin Megastore 2, Sharaf DG 2) |
| Retailer page **blocked**: CAPTCHA page with HTTP 200 | 2 (Amazon.ae) |
| No response (timeout) | 1 (Noon) |

- **Accuracy where the retailer page could be read: 21/21 current prices matched.**
- **Coverage of automatic verification: 21/30 (70%).** The other 9 (30%) could not be checked automatically. They are exactly the big electronics and marketplace retailers: Amazon.ae, Noon, Sharaf DG and Virgin Megastore, plus Ounass.
- **Previous ("was") price:** DealOasis's was-price appeared on the retailer's own page in 21/21 readable checks. **So it is the retailer's strike-through price, not independent price history.** It does not prove the product was ever sold at that price.
- **Availability:** the 21 readable retailer pages said InStock in their structured data. DealOasis itself says InStock for all 130 records, so its availability field carries no information. Size or colour availability was not checked.
- **Second check:** the daily workflow re-checked its 10 shortlisted deals at about 12:24–12:25 (run 2), 5–8 minutes after the first check. All 10 prices were still confirmed. See DAILY_WORKFLOW_TEST.md.

| # | Retailer | Product (DealOasis title) | DealOasis now / was (AED) | Retailer page HTTP | Retailer price found | Result |
|---|---|---|---|---|---|---|
| 1 | Ounass | René Caovilla Braid 105 Embellished Sandals in Satin & Nappa | 3600 / 6000 | 403 | - | blocked |
| 2 | Sun & Sand Sports | adidas Kids' Colour Pop Tracksuit Green | 165 / 239 | 200 | 165.0 | price_match |
| 3 | Levelshoes | Balenciaga Pocket sneakers | 1335 / 2225 | 200 | 1335.0 | price_match |
| 4 | Nike | Air Jordan 4 Retro "Tour Yellow" Men's Shoes | 779 / 1099 | 200 | 779.0 | price_match |
| 5 | Virgin Megastore | Ultrahuman Ring AIR Smart Ring - Size | 949 / 1369 | 403 | - | blocked |
| 6 | Sharaf DG | Echelon Smart Rowing Machine - Row-s | 4995 / 7995 | 403 | - | blocked |
| 7 | Mumzworld | Baby Brezza - Pro Advanced Formula Dispenser Machine - Oatme | 999 / 1399 | 200 | 999.0 | price_match |
| 8 | Puma | F1® Abu Dhabi Graphic Tee Men | 99 / 199 | 200 | 99.0 | price_match |
| 9 | Azadea | Urban Outfitters Red Uo Dj Snoopy Relaxed T-Shirt | 119 / 169 | 200 | 119.0 | price_match |
| 10 | Amazon | UGREEN Power Bank 20000mAh 100W Laptop Fast Charging Portabl | 176.03 / 259 | 200 | - | blocked (CAPTCHA page with HTTP 200) |
| 11 | Danubehome | Marius Stool - Black | 35 / 59 | 200 | 35.0 | price_match |
| 12 | Lulu | Al Kabeer Whole Wheat Paratha Value Pack 3 x 400 g | 12.5 / 23.7 | 200 | 12.5 | price_match |
| 13 | Gap | Baby & Toddler Sherpa-Lined Heavyweight Puffer Coat | 257.4 / 429 | 200 | 257.4 | price_match |
| 14 | Reef Perfumes | Glow Bundle | 111 / 195 | 200 | 111.0 | price_match |
| 15 | Homes R Us | Braxton Bedroom Set, Antique Walnut | 2766 / 3696 | 200 | 2766.0 | price_match |
| 16 | Damas | Dubai Mother Of Pearl Reversible Bracelet in 18K Yellow Gold | 1155 / 1650 | 200 | 1155.0 | price_match |
| 17 | Centrepoint | Guess Women's Gold Analog Leather Strap Watch / GW0608L2 | 344 / 599 | 200 | 599.0 | match (sale price 344 in page meta; JSON-LD shows old price 599) |
| 18 | ACE | Galvanized Metal Shed (213 x 127 x 195 cm) | 899 / 1199 | 200 | 899.0 | price_match |
| 19 | Noon | UNS 10" Selfie Ring Light,83" Foldable Tripod For iPhone Wit | 109 / 163 | none (timeout) | - | no_response |
| 20 | Ounass | Maje Rimora Dress in Viscose-knit | 645 / 1290 | 403 | - | blocked |
| 21 | Sun & Sand Sports | adidas Women's All Me Essentials Full-Length Leggings Purple | 145 / 209 | 200 | 145.0 | price_match |
| 22 | Levelshoes | Roger Vivier Belle Vivier Vanity mini bag | 4980 / 8300 | 200 | 4980.0 | price_match |
| 23 | Nike | Air Jordan 4 Retro 'Comic' Men's Shoes | 699 / 999 | 200 | 699.0 | price_match |
| 24 | Virgin Megastore | GoPro Max2 | 1489 / 2259 | 403 | - | blocked |
| 25 | Sharaf DG | Afra Bagless Cyclonic Vacuum Cleaner Blue/Back - AF0700VCBL | 169 / 249 | 403 | - | blocked |
| 26 | Mumzworld | Little Learners - Jungle Jumperoo - 360° Rotating Activity C | 279 / 549 | 200 | 279.0 | price_match |
| 27 | Puma | Speedcat OG Sneakers Unisex | 359 / 519 | 200 | 359.0 | price_match |
| 28 | Azadea | Urban Outfitters Green Bdg Trail Star Utility Skirt | 59 / 239 | 200 | 59.0 | price_match |
| 29 | Amazon | UGREEN 6-in-1 Surge Protector Power Strip with 3 AC Outlets  | 67.48 / 99 | 200 | - | blocked (CAPTCHA page with HTTP 200) |
| 30 | Danubehome | Dario Office Table-Natural Oak/White | 239 / 449 | 200 | 239.0 | price_match |

## Field completeness (130 DealOasis records)

| Field | Filled | Notes |
|---|---|---|
| Title | 130 | Product name as posted. Model codes sometimes inside it. |
| Brand | **0** | Not provided as a field. Often the first word of the title, but we did not infer it. |
| Model | **0** | Not provided. |
| Variant (size / colour / storage) | **0** | Not provided. Fashion deals have no size information. |
| Current price | 130 | Visible price agrees with JSON-LD lowPrice on all 130. |
| Previous displayed price | 130 | The retailer's strike-through price (see above). |
| Displayed discount % | 130 | Agrees with the discount computed from the two prices within 1.5 points on all 130. |
| Retailer name | 130 | From the page title ("… at Puma"). |
| Retailer product URL | 130 | Direct product URL, not an affiliate redirect, in all 30 sampled. |
| Category | 130 | Coarse labels. 74 are "Fashion" and 20 "General". |
| Image URL | 130 | Usually the retailer's CDN image. |
| Availability | 130, but constant InStock | Not informative. |
| Posted date | 130 | All 130 were "10 December 2026". |

**Duplicates:** 0 duplicate retailer URLs and 0 duplicate (retailer + title) pairs among the 130.
**Cross-platform matches:** 0 of 130 matched a product on Greedy /deals (60), Pricena price drops page 1 (39) or Fynds /api/offers (47). See AGGREGATOR_RESEARCH.md.

## What this proves and what it does not

- It proves that, today, DealOasis records point at real retailer product pages. Where those pages are readable, the posted price was the live price at check time (21/21).
- It does not prove repeatability over days. One collection day is not a trend. Re-run collect_dealoasis.py on later days to measure that.
- It does not give independent price history. "Was" prices are retailer claims.
- It does not cover the retailers most important for electronics. Amazon, Noon, Sharaf DG and Virgin blocked automatic checks, and those deals still need a manual look in a normal browser.
