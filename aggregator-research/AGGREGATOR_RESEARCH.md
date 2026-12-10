# Aggregator research: six UAE deal and price-comparison platforms

Run: 10 December 2026, 11:58–12:26 Dubai time (UTC+4). Every request is in [evidence/access_log.jsonl](evidence/access_log.jsonl) (226 HTTP requests plus 6 browser page views).
Method: plain HTTP GETs with one ordinary browser user agent, 5 s apart, no retries of blocked URLs, no proxies, no stealth, no CAPTCHA solving, no logins, no forms, nobody contacted.
Platforms whose terms forbid automated or commercial use got only a few ordinary page reads to describe what they show. **No dataset was exported from them.**

## Summary

| Platform | What it really is | Terms on automated collection / commercial reuse | Usable today? |
|---|---|---|---|
| DealOasis (dealoasis.me) | UAE deal feed: one page per deal, with price, "was" price, retailer and a link to the retailer's product page | No clause on automated collection. robots.txt allows "/" and "/deal/" for all agents. Silence is not explicit permission. | **Yes. Collected 130 records** |
| Greedy.ae | UAE price comparison with 30-day price history. Claims 130,770 products and 39 stores. | **Forbidden**: "You may not scrape, bulk-download or resell our data… Personal, non-commercial use is what the service is for." | No, needs written permission |
| Sasta.ae | UAE price comparison, mainly phones, tablets and laptops (new and pre-owned). Claims 38 stores and 1,578 products. | **Forbidden without written permission**: no scraping, no copying by hand in bulk, no building "a price tracker, database, app or service" | No, needs written permission |
| Fynds.ae | UAE price comparison. Says it compares 7 stores and tracks 120,000+ products. | **Forbidden**: "scrape, copy or reproduce our content, prices or data for commercial purposes, or access Fynds by automated means, without our written permission" | No, needs written permission. Plain requests also hit a Vercel Security Checkpoint (HTTP 429). |
| Pricena (ae.pricena.com) | GCC price comparison with a two-week "price drops" list and price-history graphs | **Forbidden**: "Commercial use or use on behalf of any third party is prohibited, except as explicitly permitted by us in advance." | No, needs prior permission |
| D4D (www.d4d.com) | **Not a UAE deal site.** www.d4d.com redirects to d4d.com, "Crypto Underground", an AI crypto-trading and memecoin scanner. The UAE flyer platform is **D4D Online, d4donline.com**. | D4D Online: personal / non-commercial licence. "Any reproduction or use … other than personal use requires the explicit conditional written permission." | No, needs written permission. Its prices are also labelled "AI-generated". |

No platform publishes an official public API, data feed or data export. None was found on the sites or in web searches; the only search hits were third-party scraping services, which we did not use. Each platform has a contact route, listed below. None advertises a paid data product.

---

## 1. DealOasis — https://dealoasis.me/

- **What it is:** a "UAE deals community". Each deal has its own page at /deal/<uuid>. The Organization JSON-LD says "verified daily price drops in AED from 25+ UAE stores … checked against the store's real old price". The deal page itself says: "Community-shared deal. Verify availability and terms before purchasing."
- **Retailers seen in our 130 records (19):** Ounass 16, Sun & Sand Sports 15, Level Shoes 14, Nike 12, Virgin Megastore 12, Sharaf DG 12, Mumzworld 9, Puma 8, Azadea 8, Amazon.ae 7, Danube Home 4, Lulu 3, Gap 3, Reef Perfumes 2, Homes R Us 1, Damas 1, Centrepoint 1, ACE 1, Noon 1. Its sitemap also has store landing pages for Amazon, Noon, Namshi, Carrefour, Sharaf DG, Centrepoint, Brands For Less, Jashanmal, Farfetch, Adidas, Nike, Sun & Sand and others.
- **Categories (its own labels, 130 records):** Fashion 74, General 20, Electronics 17, Home & Garden 14, Sports 2, Food 2, Supermarkets 1. Mapped to Dubai Online's priority list: Fashion 68, Electronics & smartphones 19, Home & living 14, Sports & lifestyle 12, Home appliances 3, Laptops 1, Cosmetics/personal care 1, **Perfumes 1**, and not a priority category 11 (baby products, groceries).
- **Product-level deals:** yes, one product per deal.
- **Current price:** yes, 130/130 (visible and in Product JSON-LD).
- **Previous price:** yes, 130/130 ("AED 419 AED 599 -30% off"). The previous price was found on the retailer's own page in 21/21 readable checks, so it is **the retailer's strike-through price, not independent price history.**
- **Independent price history:** none shown.
- **Availability:** JSON-LD says InStock on 130/130. That is a constant, not a stock check. Sizes and variants are not given.
- **Original retailer product URL:** yes, 130/130 (JSON-LD offers.url and the "Grab This Deal" link).
- **Exact model / variant / brand:** not as fields. Brand, model and variant are 0/130. The model is sometimes in the title, for example "Philips Lumea IPL 8000 Series … BRI948/00".
- **Last updated:** the deal page shows a date ("10 December 2026"). The sitemap gives a lastmod time for each deal.
- **Refresh frequency:** daily batches. Deals per sitemap lastmod day: 2 Dec 77, 3 Dec 19, 4 Dec 31, 5 Dec 75, 6 Dec 115, 7 Dec 15, 8 Dec 234, 10 Dec 116 (1,113 deal URLs in total). Observation: today's deals were all posted by "Community Member" with 0 votes, and their lastmod times are seconds apart (about 05:16 UTC). That looks like a batch import more than individual community posts. This is an inference, not something the site states.
- **Automatic access:** public HTML plus sitemap.xml. robots.txt: "User-Agent: * Allow: / Allow: /deal/ … Disallow: /api/". All 131 collection requests (sitemap plus 130 deal pages) returned HTTP 200, with no challenge pages.
- **API / feed / partnership:** no API (robots.txt disallows /api/). No feed. The contact form has a "Stores & partnerships" topic (https://dealoasis.me/contact?topic=partnership).
- **Terms** (https://dealoasis.me/terms, "Last updated: 07/12/2026"): "By using DealOasis, you agree to post lawful content and respect other users. Spam, scams, and abusive behavior are prohibited. Deals are community-submitted. Users should verify price, stock, and seller conditions before purchase." There is no clause on automated collection or commercial reuse. **This is silence, not explicit permission.** A short written OK through the partnership form would remove the doubt.

## 2. Greedy.ae — https://greedy.ae/

- **What it is:** a price-comparison engine that also keeps price history. Home page: "130,770 products · 39 UAE stores · every price time-stamped". /llms.txt says "130775 published products across 39 UAE retailers".
- **Retailers:** 39 claimed. The /deals page we read showed Sharaf DG 17, Amazon.ae 14, Samawa 12, Gold Apple 6, Menakart 5, Jumbo 2, H&M 1, Armani Beauty 1, Jashanmal 1 and Noon 1.
- **Categories (from its llms.txt):** Fragrances 17,519, Makeup 14,136, Skincare 11,903, Kitchen & Dining 6,291, Small Appliances 5,164, plus fashion, shoes, peripherals, large appliances, books and more. **This is the strongest beauty, perfume and electronics coverage of the six.**
- **Product-level deals:** yes. https://greedy.ae/deals lists "Real price drops only: in stock, price checked in the last 14 days, and at least 10 % and AED 5 below the product's median price 8–30 days ago". At 12:03 it showed 60 drops.
- **Current / previous price:** yes. Its previous price is its **own recorded median from 8–30 days ago**, not the store's list price. Its home page says the drops are "Measured against the prices Greedy.ae recorded — never list prices".
- **Independent price history:** yes. About page: "a 30-day price history".
- **Availability:** yes. About page: "stock status" for each store offer.
- **Retailer URLs:** via "Go to store" links, which its terms describe as affiliate links.
- **Model / variant:** about the best of the six. "A model sold in several storage sizes has one page per size". Its JSON-LD has sku, and a GTIN "when known".
- **Last updated:** each offer shows when it was last checked, for example "6 h ago (2026-12-10 06:02 GST)". On /deals the check ages ranged from 4 hours to 12 days.
- **Refresh frequency (its own statement):** "Measured at 2026-12-10 06:29 UTC: of 172368 live store offers, 49% were re-checked at the store in the last 24 hours and 74% in the last 72 hours."
- **Automatic access, technically:** JSON-LD, Markdown versions of pages (.md) and sitemaps exist, and a plain request for /deals.md returned 200. A normal headless browser on /deals got a Cloudflare "Verify you are human" page (HTTP 403, see screenshot). We did not try to get past it.
- **API / partnership:** no public API. robots.txt disallows /api/ and says "Content-Signal: search=yes, ai-input=yes, ai-train=no, use=reference". Contact: legal@greedy.ae and https://greedy.ae/contact.
- **Terms** (https://greedy.ae/terms, "Last updated: 1 July 2026"): "5. Acceptable use — You may not scrape, bulk-download or resell our data; interfere with the service's operation; or use it in violation of UAE law. Personal, non-commercial use is what the service is for." Section 4: "We may suspend accounts used for scraping…". **Not usable for automated or commercial collection without written permission.** Dubai Online's use is commercial, so even regular manual use for the business falls outside "personal, non-commercial".

## 3. Sasta.ae — https://sasta.ae/

- **What it is:** a price comparison for phones, tablets and laptops, new and pre-owned, with its own condition grades. It also lists TVs, air conditioners, cameras, appliances, beauty (78 models) and personal care (25 models). It is run by KASP Digital LLC, UAE.
- **Coverage (its about page):** "Stores compared 38 · Products 1578 · Offers tracked 23,333 · Last price check 8 Dec 2026". The home page says "38 stores · 71 brands · 1,500+ products · Prices refreshed daily". **When we read it on 10 Dec, the last price check it showed was 8 Dec**, two days earlier.
- **Product-level / current price:** yes, for example "Buy iPhone 18 Pro Max for AED 5,099 at iPoint". It is model-matched by storage, colour and region. Its "Deals" menu is product comparisons, not a discount feed.
- **Previous price / history:** none seen on the pages we read.
- **Availability:** not seen.
- **Retailer URLs:** yes. Affiliate links for noon, Jumbo, iSTYLE, Revibe, Huda Beauty and Sharaf DG, per its terms.
- **Model / variant:** strong for phones and laptops (storage, colour, region, condition).
- **Last updated:** "every product page shows when we last checked".
- **Automatic access:** robots.txt "Allow: /" with a sitemap. No API.
- **Terms** (https://sasta.ae/terms/, "Last updated 4 November 2026"): "Without our written permission, you may not: scrape, crawl or otherwise collect the site's prices, offers, condition grades or store ratings with bots, scripts or other automated tools, or by copying them by hand in bulk; republish, resell or reuse that data, or use it to build a price tracker, database, app or service of your own; get around anything that limits access to the site… For any other use of the data, email anchal@sasta.ae." **Prohibited without permission. Permission is explicitly offered by email.**

## 4. Fynds.ae — https://fynds.ae/

- **What it is:** a UAE price comparison run by Vinna Global FZ-LLC (RAKEZ). Its about page says "stores compared 7 · products tracked 120,000+ · promo codes tested by us 13".
- **Access:** plain HTTP requests for /, /terms, /about and /sitemap.xml got HTTP 429 "Vercel Security Checkpoint". robots.txt loaded, and it explicitly allows /api/offers, /api/featured, /api/category, /api/collections and /api/category-groups. /api/offers and /api/featured answered once each (HTTP 200). The next three /api/ calls got the 429 checkpoint, so we stopped. A normal headless browser loaded the home, /about and /terms pages without any interaction, and that is how we read the terms.
- **What the /api/offers response showed (read once, not exported):** 47 deals with lowest_price, original_price, discount_percent and store_name: Jumbo 15, Jashanmal 15, Menakart 15, Noon 2. Categories: Electronics 20, Home 14, Gaming 5, Beauty 5, Fashion 3. **The feed is stale:** "refreshed_at": "2026-11-26T03:56:04Z" (26 Nov, 07:56 Dubai time), and items were last seen 20–26 Nov, two weeks before our read. There are no retailer product URLs, only /api/go redirects, which robots.txt disallows.
- **Price history:** its terms mention "price history charts, the Fynds Score". We did not see them, because product pages were not opened.
- **Terms** (https://fynds.ae/terms, "Last updated: 8 October 2026"): "12. Acceptable use — You must not: scrape, copy or reproduce our content, prices or data for commercial purposes, or access Fynds by automated means, without our written permission". Section 13: "You may use Fynds for your own personal, non-commercial purposes only." Contact: hello@fynds.ae. **Prohibited without permission.** robots.txt allowing /api/offers does not override the terms, so the 47-record response is kept as evidence only (private repo) and not published as a dataset.

## 5. Pricena — https://ae.pricena.com/

- **What it is:** a GCC price comparison run by Pricena FZ LLC, covering the UAE, Saudi Arabia, Egypt, Kuwait and Qatar. It claims "thousands of products from hundreds of online shops". It has very broad categories, from electronics to beauty, fashion, home, grocery and car parts.
- **Deals:** https://ae.pricena.com/en/search/pricedrops shows "products which had reduction in prices in the past two weeks" ("1500+ results"). Each row looks like "Price was AED 296 (14% drop) … AED 255 … compare 2 online shops … Noon 255 AED". It offers a price-history graph for each product, and min and average price arrows.
- **Previous price / history:** yes, its own two-week price-drop measurement and a history graph.
- **Availability:** there is a "Show out of stock" filter. Stock was not tested per product.
- **Retailer URLs:** through "Go to Shop" links.
- **Model:** sometimes. Titles include model codes or ASINs (for example "LIDE300", "B0CKM2SSK3").
- **Automatic access:** the pages load as plain HTML (HTTP 200). robots.txt blocks several internal endpoints (getProductDetails, getProductStoresOptions and others). No public API. The "online merchants section" is for stores that want to list products, not a data feed.
- **Terms** (https://ae.pricena.com/en/terms-conditions): "We grant you a non-transferable and revocable license to use the Site … for the purpose of consulting information provided on the Site. **Commercial use or use on behalf of any third party is prohibited, except as explicitly permitted by us in advance.**" It also says the site contents are protected "as a collective work under UAE copyright laws". **Prohibited without prior permission.** Contact: https://ae.pricena.com/en/contact.

## 6. D4D — https://www.d4d.com/ (confirmed: not a UAE deal platform)

- **www.d4d.com** redirects to d4d.com, whose title is "AI Crypto Trading Agent & Memecoin Scanner | Crypto Underground". Its robots.txt header reads "robots.txt for Crypto Underground (d4d.com)". **It has nothing to do with UAE shopping.**
- The UAE platform people call "D4D" is **D4D Online, https://d4donline.com**, run by VOIX ME TECHNOLOGIES W.L.L. It aggregates hypermarket and electronics **flyers**: Lulu, Nesto, Carrefour, Mark & Save and others. Its product pages (for example /en/united-arab-emirates/dubai/products/2/mobiles, "Mobiles · 157 products") show "22 % Off AED 499.00 AED 389.00 … Nesto Hypermarket", and next to every price: "**⚠️ Prices are AI-generated. Official flyer prices prevail in case of any mismatch.**" There was no JSON-LD on that page. Offers expire with the flyer. There are no retailer product URLs, because offers point to flyers.
- **Terms** (https://d4donline.com/terms, an app licence): "a limited, non-exclusive, non-transferable, non-sub licensable license to use the Licensed Application for personal and/or non-commercial use". "Any reproduction or use of the App Provider copyright material other than personal use requires the explicit conditional written permission of the App Provider." It also has a paid consumer "D4D Premium" subscription, which is not a data product. robots.txt allows everything, but the terms still apply. **Prohibited without written permission**, and the prices are AI-read from flyer images, so they would need checking even with permission.

---

## Which three were selected for the data test, and why

Only **one** of the six platforms has terms that do not forbid automated collection: **DealOasis**. The brief said not to bulk-collect from platforms that forbid it, so:

1. **DealOasis: collected.** 130 records, sampled verification and the daily workflow. See [REAL_AGGREGATOR_DATA/](REAL_AGGREGATOR_DATA/).
2. **Greedy.ae: not collected.** It is the most valuable source in principle (price history, beauty, perfume and electronics, per-offer timestamps), but its terms forbid it. One read of its /deals.md page (60 rows) is described here and used only to test cross-platform matching. It was not exported.
3. **Sasta.ae / Fynds / Pricena / D4D Online: not collected,** because their terms forbid it. What a permission route would give is in [RECOMMENDED_DATA_STRATEGY.md](RECOMMENDED_DATA_STRATEGY.md).

We are saying this plainly: **fewer than three platforms can be collected legitimately today. Only DealOasis can.**

## Cross-platform matching test

We compared the 130 DealOasis titles with three lists from the single reads above: Greedy /deals (60 rows), Pricena price drops page 1 (39 rows) and Fynds /api/offers (47 rows). We used normalised word overlap (Jaccard ≥ 0.5). **0 of 130 DealOasis deals matched a product on another platform.** The platforms cover different stores and products. DealOasis today was mostly brand fashion and sportswear stores (Ounass, Level Shoes, Nike, Sun & Sand). Greedy was mostly perfume and electronics at Sharaf DG, Amazon and Samawa. Fynds was mostly Jumbo, Jashanmal and Menakart. So, from what we saw today, combining aggregators adds coverage, but it does not confirm the same deal across platforms.
