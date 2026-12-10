"""One evidence screenshot of a verified retailer page (normal headless Chromium, one page view)."""
import json
from playwright.sync_api import sync_playwright
from common import ROOT, now
url = "https://ae.puma.com/ae/en/pd/puma-phase-small-13l-backpack-youth/091323.html"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 1100})
    r = pg.goto(url, wait_until="domcontentloaded", timeout=45000); pg.wait_for_timeout(7000)
    pg.screenshot(path=str(ROOT / "evidence/screenshots/retailer_puma_backpack_verified.png"))
    rec = {"ts": now(), "platform": "retailer_verify", "purpose": "screenshot", "url": url, "status": r.status if r else None, "title": pg.title()}
    print(json.dumps(rec)); open(ROOT / "evidence/access_log.jsonl", "a").write(json.dumps(rec) + "\n")
    b.close()
