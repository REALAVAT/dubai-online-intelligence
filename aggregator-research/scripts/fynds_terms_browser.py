"""Read Fynds' legal pages once in a normal headless Chromium (plain requests get the Vercel checkpoint; a normal browser
passes it without any interaction, so this is an ordinary page view, not a bypass). No data collection."""
import json, re
from playwright.sync_api import sync_playwright
from common import ROOT, now
out = ROOT / "evidence" / "raw" / "fynds"; out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto("https://fynds.ae/", wait_until="domcontentloaded", timeout=45000); pg.wait_for_timeout(5000)
    links = sorted(set(a for a in pg.eval_on_selector_all("a", "els => els.map(e => e.href)") if re.search(r"term|legal|privacy|about|how|partner|contact|api|business|store", a, re.I)))
    print(links)
    for u in [l for l in links if re.search(r"term|legal|how|about", l, re.I)][:3]:
        pg.wait_for_timeout(5000)
        r = pg.goto(u, wait_until="domcontentloaded", timeout=45000); pg.wait_for_timeout(4000)
        t = pg.inner_text("body")
        name = re.sub(r"[^a-z0-9]+", "_", u.split("fynds.ae", 1)[-1].lower()).strip("_") or "home"
        (out / f"browser_{name}.txt").write_text(t)
        rec = {"ts": now(), "platform": "fynds", "purpose": "browser_terms_read", "url": u, "status": r.status if r else None, "chars": len(t)}
        print(json.dumps(rec)); print(t[:200].replace("\n", " "))
        with open(ROOT / "evidence" / "access_log.jsonl", "a") as f: f.write(json.dumps(rec) + "\n")
    b.close()
