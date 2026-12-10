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
