# Source reliability report — Day 1, 10 Dec 2026 (Dubai time)

Full request log: `runs/2026-12-10/access_summary.csv` (63 requests).

## Centrepoint UAE — PASS (day 1, provisional)

**Access (11:28–11:40 AM):** 46 plain HTTP GET requests, all HTTP 200: robots.txt, home, 5 category pages (2 exploratory, 3 for the collection), 3 pagination-edge pages, 1 terms page, 21 product pages (+ 14 product pages from a first verification run whose report had a bug and was discarded).
**Playwright (11:30 AM):** a normal headless Chromium load of the beauty category got HTTP 403 with Cloudflare's "Performing security verification" page (screenshot `runs/2026-12-10/raw/centrepoint/pw/beauty_p1.png`). Stopped there, as instructed. Earlier today (11:05 AM) the Phase 2 collector also got a 403 challenge on robots.txt. So access depends on the client and can change.

**robots.txt:** allows category (`/c/`) and product (`/p/`) pages for all agents; it disallows cart, checkout, account, coupon/voucher, `?q=` and some filter parameters. The `?p=N` pagination parameter is not disallowed.
**Terms:** the terms page (`/ae/en/static/termsandconditions`) returns 200 but its text is loaded by JavaScript; it is not in the server HTML and a separate web-fetch tool got only the page footer. **Terms not read.** Commercial-use position unknown.

**Methods tested**
| Method | Result |
|---|---|
| Plain HTML GET + embedded page state (`__NEXT_DATA__` → base64 `initialState` → `algoliaProductReducer.data.hits`, the search-engine payload the site renders from) | **Works.** 84 products per page with title, brand, id, colour, sizes, current price, was-price, in-stock flag, image, URL. Used for the CSV. |
| JSON-LD on listing pages (ItemList of Product/Offer) | **Works.** 84 items per page. Price and availability equal the embedded state for all 252 products. No previous price, SKU or variant in JSON-LD. |
| JSON-LD on product pages | **Unreliable for price.** Equal to the displayed price on only 11 of 20 pages. For discounted products with colour/size variants it shows the pre-discount price (e.g. lip gloss 168462657 shows 55, page displays 39 with 55 struck through). |
| Product page server HTML (`id="details-price"` block, h1, "Color :") | **Works**; this is what a shopper sees, and was used as the truth for verification. |
| Playwright rendering | **Blocked** (Cloudflare check). |
| Passive JSON/XHR capture | **Not possible**, because the browser path was blocked. The embedded state above is the same search payload, delivered in the HTML. |

**Pagination:** works and is consistent. Beauty category: 6,544 products, 78 pages of 84 (77×84 + 76 on page 78 = 6,544). `?p=79` returns 0 products. No-parameter URL = `?p=1` (same order). Pages 1 and 2 share 0 products.
**Variants:** each listing row is one colour of a product. The listing gives only a general colour ("Pink"); the exact shade ("Sweet Rose") is only on the product page (8 of the 20 checked had a shade). Shoe rows list available sizes; the product page lists sizes for all colours together, with no per-colour size stock in the server HTML. Per-size stock was not captured.
**Extraction errors:** none in collection. One listing price disagreed with its product page (below).
**Open risks:** Cloudflare protection (challenged the browser and, earlier, robots.txt); terms unread; no out-of-stock product appeared in the 252, so out-of-stock handling is untested; repeatability unproven until day 2.

## Noon UAE — FAIL (day 1)

**Access:** robots.txt returned 200 twice (11:27 and 11:42 AM). Every other request got no answer: home page at 11:27 and 11:41, electronics category at 11:27 and 11:38, weekly deals page at 11:37, sitemap at 11:38 all timed out (30–45 s, no response). Playwright at 11:30: `net::ERR_HTTP2_PROTOCOL_ERROR` on the home page. Same pattern as the 11:05–11:24 checks; the morning audit (about 9:45 AM) had got 200s.
**robots.txt:** allows catalogue, deals and product pages for all agents; disallows search, cart, checkout, wishlist, account and internal `/_svc/`, `/_serverFn/` paths.
**Terms:** the earlier audit found no explicit scraping clause in a keyword scan; not re-read today.
**Methods:** none could be tested — no product or listing page was returned. 0 products. JSON-LD, pagination and variants untested today.
**Note:** the failure is silent (connection held open, then dropped), which looks like the site refusing this connection, but the cause is not confirmed.

## Virgin Megastore UAE — FAIL (day 1)

**Access:** robots.txt returned 200 (11:28 AM). Home (11:28, 11:42), category (11:28), sitemap (11:39) and a product page (11:39) all returned **HTTP 403 "Access Denied"** (Akamai). Playwright at 11:30: 403 Access Denied (screenshot `runs/2026-12-10/raw/virgin/pw/home.png`).
**robots.txt:** disallows cart, checkout, account, search and `q=`/`sort=` parameters; product and category paths allowed.
**Terms (from the earlier audit):** personal use only; commercial use prohibited. Even if access returned, this source is not usable for a business without Virgin's permission.
**Methods:** none could be tested. 0 products.

## What day 2 (11 Dec) needs
Run `scripts/run_day.sh 2026-12-11` on this computer (venv at `.venv`), then commit `runs/2026-12-11/`. It repeats the same requests, re-verifies 20 product pages and writes `runs/2026-12-11/centrepoint_compare_2026-12-10.csv` (price and field changes per product). Noon and Virgin are rechecked for access only; if either returns product pages, a collector still has to be written for it. Nobody has scheduled day 2 yet.


---

# Day 2 — 11 Dec 2026 (Dubai time)

Rerun of the same collection with `scripts/run_day.sh 2026-12-11`, 11:30–11:38 AM. Day-1 files were not changed (checked by checksum before and after).

**Script problem:** `run_day.sh` stopped at its line 14 with `scripts/run_day.sh: line 14: s_products: unbound variable`. The line uses `$DAY/$s_products.csv`, and with `set -u` bash reads `$s_products` as one variable name. All collection, access checks and verification had already finished. The three remaining steps were then run by hand with the same commands the script intended: write header-only `noon_products.csv` and `virgin_products.csv`, `compare_days.py 2026-12-10 2026-12-11 centrepoint`, `access_summary.py 2026-12-11`. The script file itself was not edited.

## Day-2 decision (after two days)

| Source | Day-2 decision | Day-2 access | Products extracted | Independently checked |
|---|---|---|---|---|
| Centrepoint UAE | **PASS** — plain page requests worked on both days; the Playwright browser was blocked by Cloudflare on both days | 30 plain HTTP requests, all 200; Playwright 403 "Just a moment..." | 252 (same 3 listing pages) | 20 product pages: current price 20/20, previous price 20/20, title 19/20 (1 differs only by a trailing space) |
| Noon UAE | **FAIL** | robots.txt 200; home, category, deals and sitemap timed out; Playwright `ERR_HTTP2_PROTOCOL_ERROR` | 0 | none |
| Virgin Megastore UAE | **FAIL** | robots.txt 200; home, category, sitemap, product page and Playwright all 403 "Access Denied" | 0 | none |

## Centrepoint UAE — day 2

**Access (11:32–11:37 AM):** 30 plain HTTP GET requests, all HTTP 200 (robots.txt, home, beauty category, 3 collection pages, 20 product pages, 3 pagination pages, terms). Playwright at 11:35 AM: HTTP 403 Cloudflare "Just a moment..." on the beauty category, same as day 1.
**Collection:** beauty pages 1–2 and men's shoes page 1, 84 products each = **252 rows, 252 unique IDs and URLs**, collected 11:35:31–11:35:42 AM. Re-reading the saved listing pages gives the same 252 IDs with the same titles, current prices and previous prices as the CSV.
**Category size changed:** beauty and personal care shows 7,640 products on 91 pages (day 1: 6,544 on 78). Men's shoes shows 4,396 products on 53 pages (day 1: 4,210 on 51).
**Pagination test:** the script checks fixed page numbers taken from day 1. No-parameter URL = `?p=1` (same order), as on day 1. `?p=78` now returns 84 products and is no longer the last page; `?p=79` returns 84 products and is no longer past the end. The past-the-end behaviour was therefore **not retested** on day 2.
**Terms:** the terms page returns 200, but its text is still not in the server HTML (88 characters of page state, no keyword hits). **Terms still not read.**

**Repeatability against day 1** (`runs/2026-12-11/centrepoint_compare_2026-12-10.csv`, 352 IDs):
- 152 products are in both days; 100 are only on day 1 and 100 only on day 2. Of the 152, 126 are unchanged in every compared field and 26 changed.
- Same category overlap: beauty 142 of 168 on each day; men's shoes only 10 of 84 on each day (the men's shoes page 1 listing turned over almost completely).
- 25 products moved between beauty page 1 and page 2 (14 from p1 to p2, 11 from p2 to p1).
- **Current price changed for 2 of the 152:**
  - Flormar Style Matic Lipliner (164735903): 42 → 45 AED. This is the product whose day-1 listing price (42) disagreed with its day-1 product page (45). The day-2 listing shows 45. Its day-2 product page was not opened, so 45 is not re-confirmed on day 2.
  - Burberry My Burberry Black Eau de Parfum for Women 90 ml (168444949): 332 → 400 AED; previous price 626 on both days.
- Previous price, title, brand, variant, availability, image URL and product URL: no changes among the 152.
- The listed shoe sizes changed for 5 common shoe rows: 3 list a different set of sizes, 2 only list the same sizes in a different order. Size lists were not checked against product pages.

## Noon UAE — day 2: FAIL
robots.txt 200 (11:30 AM). Home (11:30), electronics category (11:31 and 11:33), weekly deals (11:32) and sitemap (11:33) all timed out with no response. Playwright at 11:34 AM: `net::ERR_HTTP2_PROTOCOL_ERROR`. No product page was returned. 0 products. Same pattern as day 1.

## Virgin Megastore UAE — day 2: FAIL
robots.txt 200 (11:31 AM). Home (11:31), category (11:32), sitemap (11:34), product page 1035459 (11:34) and Playwright (11:34) all returned **HTTP 403 "Access Denied"**. 0 products. Same as day 1. Its terms (personal use only) still rule it out for business use without permission.
