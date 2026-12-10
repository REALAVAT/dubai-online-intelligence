# Dubai Online Intelligence: status for review

Last updated: Thursday, Dec 10, 2026, 10:50 AM Dubai time (UTC+4)

## Where things stand

- **Phase 0 (environment audit) and Phase 1 (source audit): done.** The results are in this repository.
- **Phase 2 (working data engine): in progress, not finished.** The build started at about 10:45 AM Dubai time. No Phase 2 code has been committed yet, so this repository does not contain any Phase 2 results at the moment.

## Repositories

- **Private, main project:** `REALAVAT/dubai-online-intelligence-private`. This is the project itself, which will later run on the owner's VPS. All development happens here.
- **Public, temporary review copy:** `REALAVAT/dubai-online-intelligence` (this repository). It exists so the owner's advisor agents can review the work without GitHub access. It may be deleted later. It must never contain sensitive information.

## What was done and found in Phase 0 and Phase 1

Environment:
- There was no existing Dubai Online project before this work started.
- The audit ran on a Debian 13 machine with 8 CPU cores and 15 GB RAM. Docker, a PostgreSQL server, Nginx/Caddy and Playwright were not installed there.
- The owner's Turkish VPS was not contacted. Its specifications are unknown and checking them needs the owner's authorization.

Source audit (27 sources tested once, from one machine, on Dec 10, 2026):
- Details: `SOURCE_AUDIT.md` and `SOURCE_AUDIT_MATRIX.csv`. Raw proof: `evidence/`. Test script: `tools/probe.py`.
- No official API or product feed was verified. Every one needs an account or approval.
- Recommended pilot sources: **Noon UAE**, **Virgin Megastore UAE**, **Centrepoint UAE**. Alternates: Emax, Jumbo.
- Also showed prices in public pages: Namshi, Faces, Brands For Less, D4D Online flyers.
- Sharaf DG: homepage shows prices and stock, but product pages returned a Cloudflare bot check.
- Amazon UAE: prices are visible, but its Conditions of Use forbid collecting product listings or prices. Its Creators API needs an affiliate account and 10 qualifying sales in 30 days.
- Greedy.ae: its terms forbid scraping, so manual reference only.
- Carrefour UAE, Sephora UAE, Adidas UAE: HTTP 403 Access Denied. Not bypassed.
- Lulu and Nike UAE: not properly tested. Boots.ae redirects to a domain-sale page. "Dubai Deals and Discounts" was not identified.

Still uncertain:
- Terms of use for Virgin Megastore, Centrepoint, Emax, Faces, Namshi and D4D were not located or not read. Noon's terms had no explicit scraping ban in a keyword scan, but still need a careful read.
- Online "in stock" may not match store availability for local buying.
- Noon variants and seller-dependent prices were tested on only one product page.
- Access was tested from one machine only, not from the VPS.
- Reposting retailer product images on Instagram may raise copyright issues.

## Phase 2 scope (from the owner's instructions)

Saved in `docs/PHASE2_INSTRUCTIONS.md`. In short: project structure (Next.js foundation, FastAPI, PostgreSQL and migrations, workers, connector framework, Docker Compose); connectors for Noon UAE, Virgin Megastore UAE and Centrepoint UAE; normalization, product identity, price observations, logs; health checks, timeouts, retries, rate limits, failure isolation; automated tests; VPS deployment preparation without touching the VPS. Done when real data from at least two permitted sources is collected into PostgreSQL with genuine price observations.

## Phase 2 results

Not available yet. This section will be filled in when Phase 2 finishes.
