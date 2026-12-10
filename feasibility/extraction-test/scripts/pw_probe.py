"""Playwright probe: normal headless Chromium load (default UA, no stealth). Saves screenshot, rendered HTML,
and passively captured JSON/XHR responses. Usage: pw_probe.py DAY SOURCE NAME URL"""
import sys, json, time, pathlib
from playwright.sync_api import sync_playwright
from common import day_dir, log, now
day, source, name, url = sys.argv[1:5]
out = day_dir(day) / "raw" / source / "pw"
out.mkdir(parents=True, exist_ok=True)
caps = []
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1366, "height": 900}, locale="en-US", timezone_id="Asia/Dubai")
    def on_resp(r):
        try:
            ct = r.headers.get("content-type", "")
            if "json" in ct and r.request.resource_type in ("xhr", "fetch"):
                body = r.text()
                caps.append({"url": r.url, "status": r.status, "bytes": len(body)})
                if len(body) > 2000:
                    fn = f"{name}_xhr_{len(caps):03d}.json"
                    (out / fn).write_text(body)
                    caps[-1]["file"] = fn
        except Exception as e:
            pass
    pg.on("response", on_resp)
    t = now(); status = None; err = ""
    try:
        resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
        status = resp.status if resp else None
        pg.wait_for_timeout(8000)
        for _ in range(4):
            pg.mouse.wheel(0, 2500); pg.wait_for_timeout(1500)
    except Exception as e:
        err = repr(e)[:300]
    try:
        pg.screenshot(path=str(out / f"{name}.png"), full_page=False)
        html = pg.content(); (out / f"{name}.html").write_text(html)
        title = pg.title()
    except Exception as e:
        html, title = "", ""; err += " | " + repr(e)[:200]
    log(day, source, "playwright_load", url=url, status=status, title=title, html_bytes=len(html), xhr_json=len(caps), error=err, at=t)
    (out / f"{name}_xhr_index.json").write_text(json.dumps(caps, indent=1))
    print(source, name, status, title, len(html), "xhr", len(caps), err)
    for c in sorted(caps, key=lambda c: -c["bytes"])[:8]: print("  ", c["status"], c["bytes"], c["url"][:160])
    b.close()
