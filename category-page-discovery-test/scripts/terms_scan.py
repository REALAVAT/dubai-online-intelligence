"""Terms-of-use keyword scan for the audited retailers (one GET per terms page). Records sentences that mention automated access / scraping / commercial reuse."""
import re, json
from common_cpd import get, ROOT
from bs4 import BeautifulSoup
T = [("Centrepoint", "https://www.centrepointstores.com/ae/en/static/termsandconditions"), ("Faces", "https://www.faces.ae/en/Terms-and-Conditions.html"),
     ("ACE", "https://www.aceuae.com/en/pages/terms-conditions"), ("Danubehome", "https://www.danubehome.com/ae/en/terms-and-conditions"),
     ("Sun & Sand Sports", "https://en-ae.sssports.com/policy-terms-and-conditions.html"), ("Lulu", "https://gcc.luluhypermarket.com/en-ae/termsAndConditions")]
KW = re.compile(r"scrap|robot|spider|crawl|automat|data min|harvest|extract|bot\b|commercial (?:use|purpose)|reproduc|framing|deep.?link", re.I)
out = []
for name, u in T:
    st, b, fin, ct = get(u, "terms", "terms_scan")
    txt = ""
    if b:
        s = BeautifulSoup(b, "html.parser")
        for x in s(["script", "style", "noscript"]): x.decompose()
        txt = re.sub(r"\s+", " ", s.get_text(" "))
    sents = [x.strip()[:400] for x in re.split(r"(?<=[.;])\s+", txt) if KW.search(x)]
    rec = {"retailer": name, "url": u, "status": st, "text_chars": len(txt), "terms_text_found": len(txt) > 3000, "matching_sentences": sents[:12]}
    out.append(rec); print(json.dumps({k: rec[k] for k in ("retailer", "status", "text_chars")}, ensure_ascii=False), len(sents))
json.dump(out, open(ROOT / "evidence/terms_scan.json", "w"), indent=1, ensure_ascii=False)
print("DONE")
