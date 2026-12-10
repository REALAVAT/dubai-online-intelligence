"""Evidence screenshots with a normal headless Chromium (no stealth). One page view each."""
import sys, json
from playwright.sync_api import sync_playwright
from common import ROOT, now
SHOTS = [
 ("dealoasis_deal_page", "https://dealoasis.me/deal/177b9db9-760f-4c51-8e24-191b246e17d8"),
 ("greedy_deals_page", "https://greedy.ae/deals"),
 ("fynds_home_checkpoint", "https://fynds.ae/"),
]
out = ROOT / "evidence" / "screenshots"; out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 1400})
    for name, url in SHOTS:
        rec = {"ts": now(), "name": name, "url": url}
        try:
            r = pg.goto(url, wait_until="domcontentloaded", timeout=45000); pg.wait_for_timeout(5000)
            rec["status"] = r.status if r else None; rec["title"] = pg.title()
            pg.screenshot(path=str(out / f"{name}.png"))
        except Exception as e:
            rec["error"] = repr(e)[:200]
        print(json.dumps(rec))
        with open(ROOT / "evidence" / "access_log.jsonl", "a") as f: f.write(json.dumps({**rec, "platform": name.split("_")[0], "purpose": "screenshot"}) + "\n")
        pg.wait_for_timeout(4000)
    b.close()
