"""Verify a sample of aggregator records against the original retailer product page.
One plain GET per retailer page, 5 s apart, no retries, no browser evasion. A 403/429/challenge page is recorded as blocked.
Usage: verify_against_retailers.py IN.csv OUT.csv SAMPLE_N"""
import sys, csv, re, json, random
from collections import defaultdict
from common import get, jsonld, now, prices_from, BLOCK

IN, OUT, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
rows = [r for r in csv.DictReader(open(IN)) if r.get("retailer_product_url") and r.get("current_price")]
# stratify: round-robin across retailer domains so one store doesn't dominate
by = defaultdict(list)
for r in rows: by[r["retailer_domain"]].append(r)
random.seed(20261210)
for v in by.values(): random.shuffle(v)
sample = []
while len(sample) < N and any(by.values()):
    for d in sorted(by, key=lambda d: -len(by[d])):
        if by[d] and len(sample) < N: sample.append(by[d].pop())

F = ["platform","record_id","title","retailer","retailer_product_url","aggregator_current_price","aggregator_previous_price",
     "retailer_http_status","retailer_final_url","retailer_price_found","retailer_price_source","retailer_availability",
     "result","checked_at","notes"]
res = []
for r in sample:
    st, b, final = get(r["retailer_product_url"], "retailer_verify", "verify_" + r["platform"], timeout=25)
    o = {k: "" for k in F}
    o.update(platform=r["platform"], record_id=r["record_id"], title=r["title"][:120], retailer=r["retailer"],
             retailer_product_url=r["retailer_product_url"], aggregator_current_price=r["current_price"],
             aggregator_previous_price=r["previous_price"], retailer_http_status=st, retailer_final_url=final, checked_at=now())
    if st is None: o["result"] = "no_response"
    elif st in (401, 403, 429, 503) or (b and BLOCK.search(b[:20000]) and st != 200): o["result"] = "blocked"
    elif st == 404 or st == 410: o["result"] = "retailer_page_gone"
    elif st != 200: o["result"] = f"http_{st}"
    else:
        if BLOCK.search(b[:5000]) and not prices_from(b): o["result"] = "blocked"; o["notes"] = "challenge page with 200"
        else:
            ps = prices_from(b)
            if not ps: o["result"] = "no_machine_readable_price"
            else:
                agg = float(r["current_price"])
                vals = []
                for src, p, av in ps:
                    try: vals.append((float(p), src, av))
                    except: pass
                vals = [v for v in vals if v[0] > 0]
                if not vals: o["result"] = "no_machine_readable_price"
                else:
                    match = [v for v in vals if abs(v[0] - agg) <= max(0.5, agg * 0.005)]
                    v = match[0] if match else vals[0]
                    o.update(retailer_price_found=v[0], retailer_price_source=v[1], retailer_availability=str(v[2]).rsplit("/",1)[-1])
                    o["result"] = "price_match" if match else "price_mismatch"
                    if len(set(x[0] for x in vals)) > 1: o["notes"] = "multiple prices on page: " + ",".join(sorted(set(str(x[0]) for x in vals)))[:150]
    res.append(o)
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=F); w.writeheader(); w.writerows(res)
from collections import Counter
print(Counter(x["result"] for x in res))
