"""Centrepoint pagination edge test (no-param vs p=1, last page, past-the-end page) + terms page read.
Usage: centrepoint_pagination_terms.py DAY"""
import sys, re, json, base64, html as H
from common import get, day_dir
day = sys.argv[1]
def state_of(h):
    m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)<\/script>', h, re.S)
    return json.loads(base64.b64decode(json.loads(m.group(1))["props"]["initialState"]).decode("utf-8")) if m else None
def skus(h):
    s = state_of(h); d = s["algoliaProductReducer"]["data"] if s else {}
    return [x.get("sku") for x in d.get("hits", [])], d.get("page"), d.get("nbPages")
B = "https://www.centrepointstores.com/ae/en/c/beautyandpersonalcare"
res = {}
for name, url in [("noparam", B), ("last_p78", B + "?p=78"), ("past_end_p79", B + "?p=79")]:
    st, h, err = get(url, day, "centrepoint", save_as=f"pagination_{name}.html")
    s, pg, nb = skus(h) if st == 200 and "__NEXT_DATA__" in h else ([], None, None)
    res[name] = {"url": url, "status": st, "n": len(s), "page": pg, "nbPages": nb, "first5": s[:5]}
p1 = open(day_dir(day) / "raw/centrepoint/listing_beautyandpersonalcare_p1.html").read()
s1, _, _ = skus(p1)
res["noparam_equals_p1_order"] = res["noparam"]["first5"] == s1[:5]
st, h, err = get(B + "?p=78", day, "centrepoint") if False else (None, "", "")
# terms
st, h, err = get("https://www.centrepointstores.com/ae/en/static/termsandconditions", day, "centrepoint", save_as="terms.html")
s = state_of(h) if h else None
txt = json.dumps((s or {}).get("staticPageReducer", {}), ensure_ascii=False)
plain = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", txt)))
res["terms"] = {"status": st, "staticPageReducer_chars": len(txt)}
hits = {}
for kw in ["scrap", "robot", "crawl", "spider", "automated", "data mining", "commercial", "reproduce", "copy", "personal use", "non-commercial"]:
    hits[kw] = [plain[max(0, m.start() - 160): m.start() + 200] for m in re.finditer(kw, plain, re.I)][:2]
res["terms"]["keyword_hits"] = hits
(day_dir(day) / "centrepoint_pagination_terms.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
print(json.dumps(res, indent=1, ensure_ascii=False)[:6000])
