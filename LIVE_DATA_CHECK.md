# Live data check, Dec 10, 2026, 11:17-11:19 AM Dubai time

Question: can we still collect real product and price data from UAE retailers?

Tested from the assistant's own machine with single, polite page requests. No bot checks were bypassed.

## Reachable, with real product data in the page

| Source | Page | Result |
|---|---|---|
| Centrepoint UAE | /ae/en/c/beautyandpersonalcare | HTTP 200. 84 products in structured data (JSON-LD) with AED price and stock status. Examples: Dior Sauvage Eau de Parfum 60 ml, AED 386, InStock; Maybelline Sky High Mascara 7 ml, AED 63, InStock. |
| Sharaf DG | homepage | HTTP 200. 86 products in structured data with AED price and stock status. Examples: DJI Osmo Pocket 4P combo, AED 2699; Dyson Airwrap Co-anda2x, AED 2159.2. Product pages were behind a Cloudflare check in the morning audit. |
| Jumbo Electronics | homepage | HTTP 200. Product data embedded in the page, with price and earlier price. Example: Motorola Razr Fold 16GB RAM 5G 512 GB, price 4499, earlier price (cost field) 6999. |

## Not reachable now

| Source | Result |
|---|---|
| Noon UAE | Connection dropped (HTTP/2 internal error) or timed out. |
| Virgin Megastore UAE | HTTP 403 Access Denied. |
| Namshi | Connection dropped (HTTP/2 internal error). |
| Emax | Homepage HTTP 200, but no product prices found on the homepage; sitemap returned empty. |

## Context

- At about 9:45 AM the same day, the morning audit got normal HTTP 200 responses from Noon and Virgin Megastore. Access changed within about 90 minutes.
- The Phase 2 build's first collection attempt (about 11:05 AM) got no products: Noon timed out, Virgin Megastore returned 403, Centrepoint robots.txt returned a 403 challenge.
- Access needs to be checked over several days before relying on it.
- Terms of use for scheduled collection have not been fully reviewed for these sources.
- Raw saved pages from this check are kept privately and are not published here.
