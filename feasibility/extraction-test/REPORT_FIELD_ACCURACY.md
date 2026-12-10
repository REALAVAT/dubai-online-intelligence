# Field-by-field accuracy report — Day 1, 10 Dec 2026

## Centrepoint UAE

**Dataset:** `runs/2026-12-10/centrepoint_products.csv`, 252 products, 252 unique IDs and URLs, from beauty pages 1–2 and men's shoes page 1 (collected 11:31–11:32 AM Dubai time).

**Independent check:** 20 products (7 from beauty p1, 7 from beauty p2, 6 from men's shoes p1, spread across each page and including 11 discounted items). Each product page was opened with a separate request (11:34–11:36 AM) and compared with what the page displays (server-rendered price block, title, colour label) and the page's own product data. Details per product: `runs/2026-12-10/centrepoint_verification.json`.

| Field | Filled in CSV (of 252) | Checked | Match | Mismatch | Notes |
|---|---|---|---|---|---|
| Title | 252 | 20 | 20 | 0 | Equals the product page h1. |
| Brand | 252 | 20 | 20 | 0 | Equals the brand on the product page. |
| Exact model | 0 | — | — | — | Not exposed by the site. Left empty, not guessed. |
| SKU | 252 | 20 | 20 | 0 | Listing ID equals the product-page URL ID and exists in that page's variant list. Beauty IDs are numeric (e.g. 164343630); shoe IDs are style+colour codes (e.g. 233035-BBKBLACK). |
| Variant | 216 | 20 | 16 | 0 | 4 had no colour on either side (perfumes). Listing has the general colour only; the exact shade is only on the product page (8 of 16). Sizes: listed for 84 shoe rows. Per-size stock not captured. |
| Current price (AED) | 252 | 20 | **19** | **1** | Flormar Style Matic Lipliner (164735903): listing 42, product page 45 (and that page's JSON-LD says 39). The listing index can be out of date; recheck on the product page before posting a deal. |
| Displayed previous price | 87 | 20 | 20 | 0 | 11 checked items showed a struck-through price; all equal. 9 showed none on both sides. Empty when the site shows no previous price. |
| Availability | 252 | 20 | 20 | 0 | All "InStock" on both sides. No out-of-stock item seen in 252 rows, so out-of-stock is untested. |
| Seller | 0 | — | — | — | Not applicable: Centrepoint sells its own stock; no seller field. Left empty. |
| Product URL | 252 | 20 | 20 | 0 | All returned HTTP 200 with the same product. |
| Image URL | 252 | 20 | 20 | 0 | Listing image file is among the product page's images. |
| Collection timestamp | 252 | — | — | — | Time of the page request, +04:00. |

**Cross-method check (all 252):** listing JSON-LD price and availability equal the embedded data for 252 of 252.
**Warning:** product-page JSON-LD price equals the displayed price for only 11 of 20; do not use it for discounted variant products.
**Extra found:** for discounted variant products the product page data includes the sale end date (e.g. lip gloss 168462657 sale ends 2026-12-18 09:00 Dubai time).

## Noon UAE
No data: no listing or product page was returned (timeouts / dropped connections). Nothing to verify. CSV has headers only.

## Virgin Megastore UAE
No data: every page returned HTTP 403. Nothing to verify. CSV has headers only.
