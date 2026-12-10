# ENVIRONMENT.md - Dubai Online Intelligence (Phase 0)

Audit date: 2026-12-10, 09:40-09:55 Dubai time (UTC+4). Auditor: Grok Bot (executor). Read-only audit; nothing installed, deployed or purchased.

> Note: the executor could not open Ahmad's attached project spec (the file is private to the main conversation). This phase followed the brief relayed by the main agent, including the 20 source fields from spec section 7. Before Phase 2, check these docs against the spec.

## 1. Box (where this audit ran)
| Item | Value |
|---|---|
| OS | Debian GNU/Linux 13 (trixie), kernel 6.12, x86_64 |
| CPU | 8 vCPU, Intel Xeon |
| RAM | 15 GiB (about 12 GiB available), no swap |
| Disk | / 128 GB (121 GB free); /workspace 125 GB (106 GB free) |
| Python | 3.13.5, pip 25.1.1, uv 0.13.8 |
| Node | v24.22.1, npm 11.21.1, pnpm 10.34.6 |
| PostgreSQL | psql client 17.12 only. **No server installed** |
| Docker / Compose | **Not installed** |
| Nginx / Caddy | Not installed |
| Redis | Not installed |
| Browser | Google Chrome 156 (headless works). Playwright not installed |
| git / curl / wget | present |
| Outbound HTTP | Works. DNS resolves through a proxy range (198.18.x.x). Some TLS handshakes fail (dealhabibi.com, pricegate.ae: curl error 35) |

The box is shared with Ahmad's other agents and can be replaced, so it is a **dev/audit box, not the production host**. Production should run on the VPS once Ahmad authorizes access.

## 2. Existing Dubai Online project?
- **Box:** none. Searched /workspace and /home/box (depth 4) for `*dubai*` and `*deal*`. The only hits were unrelated: `/workspace/outreach/*dental*dubai*.html` and `/workspace/psi-audits/brewscafedubai.com.json` from earlier freelance work. `/workspace/dubai-online-intelligence` was created by this audit. Nothing was overwritten or removed.
- **Windows PC: not checked.** The attachment came from machine 62646745-..., which is Ahmad's **iPhone 16 Pro Max**, not a Windows PC. His Windows machines (DESKTOP-B9643BD, the Trigkey mini PC, and the AVAT laptop) were **offline** at audit time, so D:\Github-Repositories could not be searched. To do: re-check when the PC is online.

## 3. VPS (Turkey)
- **Specs: not checked. Needs Ahmad's authorization.** No connection was attempted.
- On the box: SSH keys `~/.ssh/irandiscord_vps` and `~/.ssh/discord_poc` (from earlier projects), `known_hosts` with 15 **hashed** entries (hosts unreadable by design), and **no** `~/.ssh/config`. An env var named `TR1_ROOT_PASSWORD` exists (value not read). The name suggests a Turkey server, but which VPS it belongs to is unconfirmed.
- Needed from Ahmad: which VPS to use (IP/host), permission to log in read-only for specs (CPU/RAM/disk/OS/Docker), and whether it already hosts other services (for example the irandiscord project).

## 4. Credentials and integrations (names only, no values read)
- Env var names present: RESEND_API_KEY, SUPABASE_ACCESS_TOKEN, VERCEL_TOKEN, CLOUDFLARE_API_TOKEN, GOOGLE_OAUTH_CLIENT_SECRET, TR1_ROOT_PASSWORD, IR2_ROOT_PASSWORD, SHOCKBYTE_SFTP_PASSWORD, DISGO_KEYS_ZIP_PASS. All come from other projects.
- **Absent:** Telegram bot token, Amazon Associates / Creators API credentials, Admitad account, Noon partner credentials, any DATABASE_URL.
- Connectors available to the bot: GitHub, Render, X, Cursor Origin.

## 5. Proposed project structure (not built yet)
```
dubai-online-intelligence/
  README.md  CHANGELOG.md  ENVIRONMENT.md  SOURCE_AUDIT.md  SOURCE_AUDIT_MATRIX.csv
  evidence/                 # raw proof from audits (snippets, headers, JSON)
  tools/probe.py            # polite source probe used in Phase 1
  apps/
    web/                    # Next.js dashboard (review queue, deal cards, approve/reject)
    api/                    # FastAPI: sources, products, price snapshots, deals, review actions
  workers/
    collectors/<source>/    # one module per source (noon, virginmegastore, centrepoint...)
    scheduler/              # low-rate schedules per source (respect robots / crawl-delay)
    validators/             # price sanity, duplicate detection, cross-source checks
    notifier/               # Telegram bot: alerts to Ahmad for manual verification
  db/migrations/            # PostgreSQL schema (sources, products, offers, price_history, deals, audit_log)
  infra/
    docker-compose.yml      # postgres, api, web, workers, caddy
    Caddyfile               # TLS reverse proxy (Caddy preferred over Nginx for auto-HTTPS)
  docs/
```
Principles: every price stores source URL, fetch time, HTTP status and raw-evidence hash. Nothing is labeled "verified" until a human or a second fetch confirms it. No mock data in production tables.

Box gaps for local development: Docker and a Postgres server are missing. Phase 2 needs either local installs (or a uv venv plus a Postgres binary) or the VPS.
