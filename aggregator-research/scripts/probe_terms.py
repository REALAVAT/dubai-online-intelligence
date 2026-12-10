"""Phase A/B: one GET each of terms/about/llms/sitemap pages not yet read."""
from common import get, text
U = [
 ("greedy","https://greedy.ae/llms.txt"),
 ("pricena","https://ae.pricena.com/en/terms-conditions"),
 ("pricena","https://ae.pricena.com/en/about"),
 ("d4d","https://d4donline.com/terms"),
 ("d4d","https://d4donline.com/en/united-arab-emirates/dubai/products/2/mobiles"),
 ("fynds","https://fynds.ae/sitemap.xml"),
 ("fynds","https://fynds.ae/api/offers"),
 ("dealoasis","https://dealoasis.me/new"),
]
for p,u in U:
    st,b,f = get(u,p,"phaseA_terms")
    if b: print("   ", (b if u.endswith(('.txt','.xml')) or '/api/' in u else text(b))[:300].replace("\n"," | "))
