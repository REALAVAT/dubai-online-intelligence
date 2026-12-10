#!/usr/bin/env python3
"""Polite source probe for Dubai Online Intelligence Phase 1.
Fetches a small list of public URLs once each (2.5 s gap), saves headers + a
truncated body snippet to evidence/, and records simple, factual markers.
It does NOT solve CAPTCHAs, retry around blocks, rotate IPs or log in."""
import json, re, subprocess, sys, time, hashlib, os, datetime
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36"
EV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "evidence")
CHALLENGE = {
 "cloudflare_challenge": r"cf-chl|challenge-platform|Just a moment\.\.\.|cf_chl_opt",
 "akamai_denied": r"Access Denied.*?Reference #|errors\.edgesuite\.net",
 "perimeterx": r"px-captcha|_pxAppId|PerimeterX",
 "amazon_robot_check": r"Robot Check|api-services-support@amazon\.com|opfcaptcha|validateCaptcha",
 "captcha_generic": r"captcha",
 "datadome": r"datadome|captcha-delivery\.com",
 "incapsula": r"_Incapsula_Resource|Incapsula incident",
}
PLATFORM = {
 "next_data": r"__NEXT_DATA__", "nuxt": r"__NUXT__|window\.__NUXT", "shopify": r"cdn\.shopify\.com|Shopify\.theme",
 "magento": r"Magento|mage/cookies|requirejs-config", "sfcc": r"demandware|dwvar_|/on/demandware", "hybris": r"hybris|/_ui/responsive",
 "vtex": r"vtex", "algolia": r"algolia", "salesforce_commerce": r"Sites-.*-Site",
}
def probe(name, url, tag):
    safe = re.sub(r"[^a-z0-9]+", "_", (name + "_" + tag).lower()).strip("_")
    hdr = os.path.join(EV, safe + ".headers.txt"); body = os.path.join(EV, safe + ".body.tmp")
    cmd = ["curl", "-sS", "-L", "--max-redirs", "5", "--compressed", "-m", "25", "-A", UA,
           "-H", "Accept: text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
           "-H", "Accept-Language: en-AE,en;q=0.9", "-D", hdr, "-o", body,
           "-w", "%{http_code} %{url_effective} %{size_download} %{time_total}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.strip().split(" ")
    rec = {"source": name, "tag": tag, "url": url, "fetched_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
           "curl_exit": r.returncode, "curl_err": r.stderr.strip()[:200]}
    if len(out) >= 4:
        rec.update(http_status=int(out[0]), final_url=out[1], bytes=int(out[2]), seconds=float(out[3]))
    text = ""
    if os.path.exists(body):
        text = open(body, "rb").read().decode("utf-8", "replace"); os.remove(body)
    rec["sha256"] = hashlib.sha256(text.encode()).hexdigest()[:16]
    m = re.search(r"<title[^>]*>(.*?)</title>", text, re.S | re.I); rec["title"] = (m.group(1).strip()[:120] if m else None)
    rec["challenge_markers"] = [k for k, p in CHALLENGE.items() if re.search(p, text[:200000], re.I | re.S)]
    rec["platform_markers"] = [k for k, p in PLATFORM.items() if re.search(p, text, re.I)]
    ld = re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)<\/script>', text, re.S | re.I)
    types = []
    for blk in ld:
        types += re.findall(r'"@type"\s*:\s*"([A-Za-z]+)"', blk)
    rec["jsonld_blocks"] = len(ld); rec["jsonld_types"] = sorted(set(types))[:15]
    rec["price_mentions_aed"] = len(re.findall(r"AED\s?[0-9][0-9,\.]*|[0-9][0-9,\.]*\s?AED|د\.إ", text))
    rec["has_price_key"] = bool(re.search(r'"(price|salePrice|sale_price|offerPrice|priceAmount)"\s*:', text))
    rec["has_stock_key"] = bool(re.search(r'"(availability|inStock|in_stock|stock|isBuyable|is_buyable|quantity)"\s*:', text, re.I))
    rec["has_variant_key"] = bool(re.search(r'"(variants|variations|sizes|colorVariants|hasVariant)"\s*:', text, re.I))
    if tag == "robots":
        lines = [l for l in text.splitlines() if l.strip() and not l.startswith("#")]
        rec["robots_lines"] = len(lines)
        rec["robots_disallow_all_for_star"] = bool(re.search(r"User-agent:\s*\*\s*(?:\n[^\n]*)*?\nDisallow:\s*/\s*\n", text + "\n", re.I))
        rec["robots_sitemaps"] = re.findall(r"(?im)^sitemap:\s*(\S+)", text)[:6]
        rec["robots_ai_or_bot_blocks"] = sorted(set(re.findall(r"(?im)^user-agent:\s*(\S+)", text)))[:25]
        snippet = text[:60000]  # robots.txt kept (nearly) in full
    else:
        snippet = text[:3000]
    with open(os.path.join(EV, safe + ".snippet.txt"), "w") as f:
        f.write(f"# {url}\n# status={rec.get('http_status')} final={rec.get('final_url')} bytes={rec.get('bytes')}\n# truncated snippet; full body not stored\n")
        f.write(snippet)
    return rec
if __name__ == "__main__":
    targets = json.load(open(sys.argv[1])); outp = sys.argv[2]
    results = []
    for t in targets:
        try: results.append(probe(t["name"], t["url"], t["tag"]))
        except Exception as e: results.append({"source": t["name"], "tag": t["tag"], "url": t["url"], "error": str(e)})
        print(json.dumps(results[-1], ensure_ascii=False)[:600], flush=True)
        time.sleep(2.5)
    json.dump(results, open(outp, "w"), indent=1, ensure_ascii=False)
