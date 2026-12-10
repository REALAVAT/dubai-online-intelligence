# Phase 2 instructions (received from Ahmad, Dec 10, 2026)

We are moving from Phase 0/1 into Phase 2: Working Data Engine.

The original PROJECT MASTER INSTRUCTIONS remain the authoritative project specification. Do not redesign the project or restart the source audit.

The completed source audit is accepted, with the documented limitations and unresolved legal/access questions preserved.

Next task: BUILD the actual Phase 2 system.

Development scope:
1. Establish the real project structure for: Next.js frontend foundation; FastAPI backend; PostgreSQL database and migrations; independent background workers; source connector framework; Docker Compose deployment configuration.
2. Implement the first three independent source connectors: Noon UAE, Virgin Megastore UAE, Centrepoint UAE.
3. Use only legitimate, permitted access methods. Do not bypass security controls or assume that public access automatically grants permission for scheduled commercial collection.
4. Implement actual product and offer normalization, product identity preservation, price observations, timestamps, source references, availability uncertainty, and structured collection logs.
5. Build database migrations for retailers, sources, products, product variants, offers, price history, and collection runs.
6. Implement source health checks, timeouts, retries, rate limits, and failure isolation.
7. Test against real source responses wherever permitted. Do not use mock products or fabricated prices as live data.
8. Add automated tests and document which components are implemented, tested locally, and tested against real sources.
9. Prepare the project for deployment on the existing Turkish VPS, but DO NOT connect to, modify, install anything on, or deploy to the VPS yet.
10. Do not send Telegram messages, publish content, purchase services, or perform externally visible actions.

Boundaries: no more research cycles on additional websites; no full dashboard yet; no AI scoring yet (Phase 3); no affiliate model; preserve original architecture; do not remove or overwrite existing audit evidence; keep all changes in GitHub with clear commits and documentation.

Before Phase 2 is complete, demonstrate a working end-to-end pipeline that collects real data from at least two permitted sources, stores it in PostgreSQL, and records genuine price observations. If a source requires legal review or permission, document the blocker and continue with the others.

Deliver: concise implementation report, test results, repository commit references, exact remaining blockers.
