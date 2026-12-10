"""Audit probe: one GET per candidate category / sale page; records structure (embedded state, JSON-LD) for the audit table."""
import re, json, sys
from common_cpd import get, jsonld, robots_ok
PAGES = [
 ("centrepoint", "https://www.centrepointstores.com/ae/en/c/beautyandpersonalcare-fragrance?p=1"),
 ("faces", "https://www.faces.ae/en/beauty-sale"),
 ("faces", "https://www.faces.ae/en/perfume"),
 ("lulu", "https://gcc.luluhypermarket.com/en-ae/deals/"),
 ("lulu", "https://gcc.luluhypermarket.com/en-ae/electronics/"),
 ("ace", "https://www.aceuae.com/en/category/offers/home-appliances-offers/Small-Appliances"),
 ("danube", "https://www.danubehome.com/ae/en/c/sale"),
 ("sssports", "https://en-ae.sssports.com/sale/shoes"),
 ("homesrus", "https://www.homesrus.ae/en/"),
 ("brandsforless", "https://www.brandsforless.com/en-ae/"),
]
out = []
for plat, u in PAGES:
    st, b, fin, ct = get(u, plat, "audit_probe")
    types = []
    for blk in jsonld(b):
        def walk(x):
            if isinstance(x, dict):
                t = x.get("@type");
                if t: types.append(str(t))
                for v in x.values(): walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
        walk(blk)
    from collections import Counter
    rec = {"platform": plat, "url": u, "status": st, "final": fin, "bytes": len(b), "next_data": "__NEXT_DATA__" in b, "next_f": "self.__next_f" in b,
           "preloaded": "__PRELOADED_STATE__" in b, "jsonld_types": dict(Counter(types).most_common(8)),
           "aed_mentions": len(re.findall(r"AED", b)), "product_tiles": len(re.findall(r'class="[^"]*product-tile', b)),
           "data_pid": len(re.findall(r'data-pid="', b)), "title": (re.search(r"<title[^>]*>(.*?)</title>", b, re.S).group(1).strip()[:100] if re.search(r"<title[^>]*>(.*?)</title>", b, re.S) else "")}
    out.append(rec); print(json.dumps(rec, ensure_ascii=False), flush=True)
json.dump(out, open("../evidence/audit_probe.json", "w"), indent=1, ensure_ascii=False)
print("DONE")
