"""Phase A round 2: a few ordinary page reads per platform to describe what it shows (no dataset export from
platforms whose terms prohibit automated/commercial use). One GET each, no retries."""
import json
from common import get, text
U = [
 ("fynds","https://fynds.ae/api/featured"), ("fynds","https://fynds.ae/api/collections"),
 ("fynds","https://fynds.ae/api/category-groups"), ("fynds","https://fynds.ae/api/category"),
 ("greedy","https://greedy.ae/deals.md"),
 ("pricena","https://ae.pricena.com/en/search/pricedrops?ref=quicklinks"),
 ("dealoasis","https://dealoasis.me/contact?topic=partnership"),
 ("sasta","https://sasta.ae/sitemap-index.xml"),
]
for p,u in U:
    st,b,f = get(u,p,"phaseA_round2")
    if b: print("   ", (b if ('/api/' in u or u.endswith(('.md','.xml'))) else text(b))[:700].replace("\n"," | "))
