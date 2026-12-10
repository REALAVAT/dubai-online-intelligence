# SOURCE_AUDIT.md - Phase 1 Source Audit

Date: 2026-12-10 (Dubai time, UTC+4). The full per-source detail (all 20 fields plus status and evidence) is in **SOURCE_AUDIT_MATRIX.csv**. Raw proof is in **evidence/**.

## Method (what was really done)
- Requests came from the box with curl, using a standard desktop Chrome user-agent and Accept-Language en-AE. Each URL got one fetch, with about 2-2.5 s between requests. In total about 80 requests across 25 domains. Script: `tools/probe.py`.
- For each source: robots.txt was fetched and checked with Python's robotparser for `*` on the paths used. Home, deals, search or product pages were checked for HTTP status, bot-challenge markers, JSON-LD Product/Offer/ItemList data, embedded state JSON, AED prices, availability and variant keys. Pagination (page=2) was checked on Noon, Amazon and Namshi. Sitemaps were checked on Noon, Virgin, Emax and Sharaf DG.
- Terms of use were read with keyword scans where a terms page could be found (Amazon.ae, Noon, Greedy, Jumbo, Sharaf DG).
- **Not done:** no CAPTCHA solving, no retries around 403s or challenges, no logins, no IP rotation. Sharaf DG's embedded Algolia search key was seen but **not called**. No affiliate or API accounts were created.
- Evidence holds only truncated snippets (≤3 KB per page), robots.txt files, response headers (cookie values redacted) and extracted JSON. Full HTML was not kept.

## Status legend
VERIFIED API / VERIFIED FEED are not used for any source: **no API or feed was actually verified** (all need accounts). "PUBLIC PAGE AVAILABLE" means product data was *observed* in public HTML in this test. It does not mean legal clearance, and online "InStock" is not store stock.

## Ranked sources
| Rank | Source | Status | Prices | Stock | Test result |
|---|---|---|---|---|---|
| 1 | Noon UAE | PUBLIC PAGE AVAILABLE | YES (tested) | PARTIAL (tested) | Verified price+availability+image extraction on 1 PDP; ItemList on search and deals pages; pagination works |
| 2 | Virgin Megastore UAE | PUBLIC PAGE AVAILABLE | YES (tested) | PARTIAL (tested) | Verified price, InStock, image, SKU on 1 PDP |
| 3 | Centrepoint UAE | PUBLIC PAGE AVAILABLE | YES (tested) | PARTIAL (tested) | Verified product list with price+stock on 1 category page |
| 4 | Sharaf DG | PUBLIC PAGE AVAILABLE | YES on homepage | YES on homepage JSON-LD (InStock) | Homepage price/stock verified; PDP FAILED with 403 challenge |
| 5 | Emax | PUBLIC PAGE AVAILABLE | YES (tested) | PARTIAL | Verified price+stock on 1 PDP |
| 6 | Namshi | PUBLIC PAGE AVAILABLE | YES (tested) | PARTIAL | Verified price+stock on search page |
| 7 | Jumbo Electronics | PUBLIC PAGE AVAILABLE | YES (tested) | PARTIAL | Price/stock extracted; title/description mismatch observed |
| 8 | Faces UAE | PUBLIC PAGE AVAILABLE | YES (tested) | PARTIAL | Verified price+stock on 1 PDP |
| 9 | Brands For Less | PUBLIC PAGE AVAILABLE | YES | Not confirmed | Prices present in embedded JSON on 1 category page |
| 10 | D4D Online (flyers) | PUBLIC PAGE AVAILABLE | YES | NO (flyers) | Prices visible on mobiles category page |
| 11 | Amazon UAE | APPROVAL REQUIRED | Technically yes in HTML (tested | Technically yes (tested PDP | HTML data present but automated use is ToS-prohibited; API not testable (no account) |
| 12 | DealOasis | PUBLIC PAGE AVAILABLE | YES in text (e.g. 'AED 520, was AED 1040'); JSON-LD price field was 0 | JSON-LD says InStock (unreliable) | Deal page parsed: title/price text present |
| 13 | Sasta.ae | PUBLIC PAGE AVAILABLE | Partially (links to retailer PDPs; AED not found in raw home HTML) | No | Home fetched; retailer links visible |
| 14 | DubaiPoints (bank/card deals) | PUBLIC PAGE AVAILABLE | Some AED mentions (22) | N/A | Page fetched |
| 15 | Greedy.ae | MANUAL ONLY | Yes visible (AED 3,552...) | No | Pages load; ToS forbids automation |
| 16 | Lulu Hypermarket | NOT TESTED | Not confirmed (Next.js streamed data; no JSON-LD products on home) | Not confirmed | Home 200; product data not verified |
| 17 | Nike UAE | NOT TESTED | Not confirmed | Not confirmed | Home only |
| 18 | Carrefour UAE | ACCESS RESTRICTED | No (blocked) | No | HTTP 403 on 2 page requests |
| 19 | Sephora UAE | ACCESS RESTRICTED | No (blocked) | No | HTTP 403 |
| 20 | Adidas UAE | ACCESS RESTRICTED | No (blocked) | No | HTTP 403 |
| 21 | ClicFlyer | MANUAL ONLY | No (site redirects to B2B corporate page) | No | Redirect to /corporate/ |
| 22 | Admitad (network) | APPROVAL REQUIRED | Unknown until approved | Unknown | Not testable without account |
| 23 | Noon Partners API | ACCOUNT REQUIRED | Own offers only | Own stock only | Docs read only |
| 24 | DealHabibi | FAILED | Unknown | Unknown | Fetch failed |
| 25 | PriceGate | MANUAL ONLY | In extension only | No | Website fetch failed |
| 26 | Boots UAE | FAILED | No | No | Redirect to domain broker |
| 27 | Dubai Deals and Discounts | NOT TESTED | Unknown | Unknown | Not identified |

### Verified access vs theoretical
**Verified in this test (data observed in public HTML/JSON-LD):** Noon, Virgin Megastore, Centrepoint, Emax, Jumbo, Faces, Namshi, Brands For Less, Sharaf DG (homepage only), D4D Online, DealOasis, Greedy (but terms forbid scraping), Amazon (but terms forbid it).

**Theoretical / gated (not tested; needs accounts or approval):**
- **Amazon Creators API** has replaced PA-API 5.0, which now returns 403. It uses OAuth2 credentials (Credential ID/Secret, v3 via Login with Amazon) and supports the www.amazon.ae locale. Access needs Amazon Associates enrollment for the marketplace **and 10 qualifying sales in the last 30 days**, and access is lost after 30 days with no sales. Starting limit is about 1 req/s and 8,640/day (third-party sources: keywordrush, apinoa, Amazon migration docs). This is an affiliate program, so it fits Ahmad's model poorly.
- **Admitad** lists programs for Noon, Namshi and Sharaf DG (794 UAE advertisers). Product feeds exist only where an advertiser uploads one, and access needs a publisher account plus per-program approval. Admitad program pages returned 403 to the web-fetch tool, so feed availability per retailer is **unverified**. Affiliate feeds are a technical possibility only.
- **Noon Partners API** is for sellers only: trade license, service-account keys, and it covers your own offers. It cannot discover deals.

### Blocked or failed (honest list)
- Carrefour UAE: 403 "Access Denied" on home and search. Sephora UAE: 403. Adidas UAE: 403. Not bypassed.
- Sharaf DG product pages: 403 Cloudflare "Just a moment..." challenge (the homepage works).
- DealHabibi and pricegate.ae: TLS handshake failure from the box (curl 35), and the web-fetch tool got HTTP 500.
- boots.ae redirects to a domain-sale page, so there is no Boots e-shop at that domain.
- Nike UAE: the guessed category URL returned 404, so listing data is not verified.
- Lulu: the homepage loads, but product data was not verified. www robots.txt returned 522 once.
- "Dubai Deals and Discounts": no matching site was found. Need the exact handle or URL from Ahmad.

## Terms-of-use findings (important)
- **Amazon.ae Conditions of Use explicitly prohibit** data mining, robots or extraction tools, and "any collection and use of product listings, descriptions, or prices" without written consent. So: **no automated Amazon collection**. Use manual checks, or the Creators API if Ahmad ever qualifies.
- **Greedy.ae terms**: "You may not scrape, bulk-download or resell our data". Manual reference only.
- **Noon UAE Terms of Use**: a keyword scan found no explicit robot or scraping clause (only harvesting user info, and acting to cause loss to noon). robots.txt allows search, deals and product paths for generic agents. This still needs a careful human read before production.
- Virgin, Centrepoint, Emax, Faces, Namshi, D4D: terms not located or not read yet. **Read them before the pilot runs on a schedule.**
- Reposting retailer product images on Instagram may raise copyright issues. Prefer Ahmad's own photos of products he buys, or check the brand's rules.

## Recommended technical pilot (2-3 sources)
1. **Noon UAE** has the highest business value: broad catalogue plus a weekly deals page. Strongest verified access: JSON-LD Product price, availability and image on product pages; ItemList with isBuyable on search and deals; sale_price in search HTML; working pagination; product sitemaps (6,146 sitemap files). robots allows it and no explicit ToS ban was found. All requests were fast 200s with no challenge.
2. **Virgin Megastore UAE** has clean schema.org JSON-LD on product pages (price, InStock, SKU, image) and a dedicated product sitemap, which makes it easy to validate the pipeline end to end (electronics, gaming, toys).
3. **Centrepoint UAE** brings fashion, beauty and home diversity. Category pages carry a JSON-LD ItemList of Products with price and stock, so one request yields many items. Also covers the Landmark brands (Babyshop, Splash, Lifestyle).
   - Alternates: Emax or Jumbo (electronics, JSON-LD on product pages; Jumbo had a title/description mismatch). Sharaf DG is high value, but its product pages are behind a Cloudflare challenge.
   - Amazon stays **manual** (ToS). D4D Online can be a weekly manual or low-rate source for Carrefour and Lulu flyer offers, since those sites are blocked or unverified.

Pilot rules: 1 request every few seconds per domain at most, robots and crawl-delay respected, a cache, identifiable logging, stop on any 403 or challenge, and a human verification step before anything is posted.

## Still uncertain
- Whether JSON-LD "InStock" matches real availability for Ahmad's local buying (online versus store stock).
- Noon variant data, and whether prices differ by seller or location (only one PDP tested).
- Namshi pagination parameter. Centrepoint pagination.
- Terms of use for Virgin, Centrepoint, Emax, Faces, Namshi, D4D. Whether the Noon ToS allows commercial monitoring.
- Admitad feed availability per retailer in UAE.
- How stable this access is over time and from the VPS IP. Results came from one run on 2026-12-10 from the box IP. Turkish datacenter IPs may be treated differently.
