"""Phase A probe: homepage, robots.txt and likely terms/about/api pages of each platform (one GET each, no retries)."""
import sys
from common import get, text
P = {
 "dealoasis": ["https://dealoasis.me/", "https://dealoasis.me/robots.txt", "https://dealoasis.me/terms", "https://dealoasis.me/about", "https://dealoasis.me/sitemap.xml"],
 "greedy": ["https://greedy.ae/", "https://greedy.ae/robots.txt", "https://greedy.ae/terms", "https://greedy.ae/about"],
 "sasta": ["https://sasta.ae/", "https://sasta.ae/robots.txt", "https://sasta.ae/terms", "https://sasta.ae/about"],
 "fynds": ["https://fynds.ae/", "https://fynds.ae/robots.txt", "https://fynds.ae/terms", "https://fynds.ae/about"],
 "pricena": ["https://ae.pricena.com/", "https://ae.pricena.com/robots.txt"],
 "d4d": ["https://www.d4d.com/", "https://www.d4d.com/robots.txt", "https://d4donline.com/robots.txt", "https://d4donline.com/en/united-arab-emirates/dubai/offers"],
}
for plat in (sys.argv[1:] or P):
    for u in P[plat]:
        st, body, final = get(u, plat, "phaseA_probe")
        if body and not u.endswith((".txt", ".xml")):
            print("   TEXT:", text(body)[:500])
        elif body:
            print("   BODY:", body[:600].replace("\n", " | "))
