"""Evidence screenshots: render SAVED server responses (fetched by plain HTTP during collection/verification)
in Chromium with JavaScript disabled, loading only public images/CSS/fonts. A banner states the source file and
fetch time. This does not contact the protected page itself (live Playwright loads hit a Cloudflare challenge).
Usage: render_evidence.py DAY FILE[:label] ..."""
import sys, json, pathlib
from playwright.sync_api import sync_playwright
from common import day_dir
day = sys.argv[1]
log = [json.loads(l) for l in open(day_dir(day) / "access_log.jsonl")]
out = day_dir(day) / "screenshots"; out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(java_script_enabled=False, viewport={"width": 1366, "height": 1100})
    ctx.route("**/*", lambda r: r.continue_() if r.request.resource_type in ("image", "stylesheet", "font") else r.abort())
    for arg in sys.argv[2:]:
        f = day_dir(day) / "raw" / "centrepoint" / arg
        when = next((x["at"] + " (HTTP " + str(x["status"]) + ")" for x in reversed(log) if x.get("event") == "http_get" and x.get("url") and arg.startswith("pdp_") and x["url"].endswith("/" + arg[4:-5])), "")
        if not when:
            when = next((x["at"] + " (HTTP " + str(x["status"]) + ")" for x in log if x.get("event") == "http_get" and "listing_" in arg and arg.split("_")[1] in x["url"] and x["url"].endswith("p=" + arg.split("_p")[-1][:-5])), "")
        pg = ctx.new_page()
        pg.set_content(f.read_text(), wait_until="load", timeout=90000)
        pg.wait_for_timeout(3000)
        pg.evaluate("""(t)=>{const d=document.createElement('div');d.textContent=t;d.style.cssText='position:fixed;top:0;left:0;right:0;z-index:2147483647;background:#111;color:#ff0;font:14px monospace;padding:6px';document.body.appendChild(d)}""",
                    f"EVIDENCE: saved server HTML {arg} - fetched {when} Dubai - rendered offline, JS off")
        y = pg.evaluate("""()=>{const e=document.querySelector('#details-price')||document.querySelector('h1');return e?Math.max(0,e.getBoundingClientRect().top+window.scrollY-250):0}""")
        pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(1500)
        pg.screenshot(path=str(out / (arg.replace('.html', '') + ".png")))
        print("saved", out / (arg.replace('.html', '') + ".png"), when)
        pg.close()
    b.close()
