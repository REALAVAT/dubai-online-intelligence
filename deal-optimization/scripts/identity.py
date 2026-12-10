"""Stage B - product identity and variant extraction. Only values that appear in the source text, URL or retailer page are
extracted; nothing is guessed. Brand recognition tiers are an explicit analyst list (see SCORING_MODEL.md), not popularity data."""
import re, unicodedata

# brand -> tier. 1 = widely recognised consumer brand in the UAE; 2 = known mid-market / specialist brand; 3 = private label / little-known.
BRANDS = {
 # sportswear / fashion
 "nike":1,"jordan":1,"air jordan":1,"adidas":1,"puma":1,"asics":1,"under armour":1,"timberland":1,"on":1,"new balance":1,"skechers":2,
 "reebok":1,"converse":1,"vans":1,"the north face":1,"columbia":2,"crocs":2,"fila":2,"kappa":2,"lee cooper":2,"hush puppies":2,
 "u.s. polo assn":2,"us polo":2,"aldo":2,"take two":3,"guess":1,"calvin klein":1,"tommy hilfiger":1,"levi's":1,"gap":2,"h&m":2,"zara":1,
 "urban outfitters":2,"anthropologie":2,"coach":1,"marc jacobs":1,"michael kors":1,"balenciaga":1,"loewe":1,"zimmermann":2,"maje":2,
 "sandro":2,"elisabetta franchi":2,"rené caovilla":2,"rene caovilla":2,"ferragamo":1,"roger vivier":2,"manolo blahnik":2,"aquazzura":2,
 "amina muaddi":2,"cult gaia":2,"self-portrait":2,"vanina":3,"mengloria":3,"sturlini":3,"apl":2,"rue de verneuil":3,"damas":2,
 # beauty / perfume
 "paco rabanne":1,"rabanne":1,"hugo boss":1,"boss":1,"versace":1,"burberry":1,"prada":1,"elie saab":1,"dolce & gabbana":1,"dolce&gabbana":1,
 "giorgio armani":1,"armani":1,"dior":1,"chanel":1,"yves saint laurent":1,"ysl":1,"lancome":1,"lancôme":1,"gucci":1,"davidoff":1,
 "carolina herrera":1,"jean paul gaultier":1,"montblanc":1,"azzaro":1,"mont blanc":1,"lacoste":1,"tom ford":1,"bvlgari":1,"valentino":1,
 "maybelline":1,"maybelline new york":1,"l'oreal":1,"l'oréal":1,"loreal":1,"revlon":1,"nyx":1,"mac":1,"clinique":1,"estee lauder":1,
 "the ordinary":1,"cerave":1,"la roche-posay":1,"nivea":1,"neutrogena":1,"garnier":1,"olay":1,"bioderma":1,"vichy":1,"dove":1,
 "makeup revolution":2,"revolution":2,"essence":2,"deborah":2,"milani":2,"milani cosmetics":2,"catrice":2,"rimmel":2,"bourjois":2,
 "max factor":2,"wet n wild":2,"loreal paris":1,"mustela":2,"reef":2,"reef perfumes":2,"vybperfumes":3,"lattafa":2,"ajmal":2,"rasasi":2,
 "arabian oud":2,"swiss arabian":2,"afnan":2,"armaf":2,"elizabeth arden":2,"jimmy choo":1,"mancera":2,"montale":2,"shiseido":1,
 "goldfield & banks":2,"vilhelm parfumerie":2,"bath & body works":1,"victoria's secret":1,"the body shop":1,"kiko milano":2,"huda beauty":1,
 # electronics / appliances
 "apple":1,"samsung":1,"sony":1,"lg":1,"xiaomi":1,"huawei":1,"honor":2,"oppo":2,"realme":2,"google":1,"lenovo":1,"hp":1,"dell":1,"asus":1,
 "acer":1,"msi":1,"microsoft":1,"jbl":1,"bose":1,"beats":1,"anker":1,"soundcore":1,"ugreen":2,"belkin":2,"logitech":1,"gopro":1,"dji":1,
 "philips":1,"philips avent":1,"dyson":1,"braun":1,"panasonic":1,"tefal":1,"ninja":1,"kenwood":1,"black+decker":2,"black & decker":2,
 "tp-link":2,"netgear":2,"ultrahuman":2,"echelon":2,"yango":2,"porodo":3,"afra":3,"uni general":3,"ikon":3,"sniokco":3,"songmics":3,
 "baby brezza":2,"jikel":3,"little learners":3,"little rolla":3,"purelements":3,"al kabeer":3,"cadbury":2,"geepas":3,"nikai":3,
 "galaxy":1,"iphone":1,"airpods":1,"playstation":1,"nintendo":1,"xbox":1,"garmin":1,"amazfit":2,"redmi":1,"homes r us":3,"danube home":3,
 "marshall":1,"trands":3,"himalaya":2,"pantene":1,"kwality":3,"g.h.bass":2,"magnanni":3,"brunello cucinelli":2,"barrett":3,"malone souliers":3,
 "the attico":2,"ami paris":2,"rossignol":2,"philipp plein":2,"golden goose":2,"ugg":1,"jacquemus":2,"scotch & soda":2,"dkny":1,"cole haan":2,
 "cavalli class":2,"scuderia ferrari":2,"khizana":3,"ginger":3,"robert wood":3,"seventy five":3,"brave soul":3,"sasha":3,"united colors of benetton":2,
 "ray-ban":1,"dreame":2,"living accents":3,"bella b":3,"meguiars":2,"levin":3,"vallonia":3,"cosmoplast":3,"arboleaf":3,"nekteck":3,"medcursor":3,
 "vaseline":1,"cosmo":3,"arencia":3,"french avenue":2,"nutricook":2,"aztech":3,"koorui":3,"omakss":3,"ciyatt":3,"olsenmark":3,"cloudmonster":1,
 "mango":2,"reserved":3,"jack & jones":2,"call it spring":3,"le confort":3,"oaklan":3,"lbl":3,"duchini":3,"shoexpress":3,
}
# brand names that are only accepted as a title prefix (avoid matching ordinary words)
PREFIX_ONLY = {"ginger","reserved","cosmo","levin","sasha","barrett","on","boss","mac","apl","revolution","essence","galaxy","reef","ikon","honor","beats"}
ALIASES = {"air jordan":"jordan","rabanne":"paco rabanne","loreal paris":"l'oreal","l'oréal":"l'oreal","loreal":"l'oreal","maybelline new york":"maybelline",
           "milani cosmetics":"milani","us polo":"u.s. polo assn","rene caovilla":"rené caovilla","dolce&gabbana":"dolce & gabbana","revolution":"makeup revolution",
           "soundcore":"anker","lancôme":"lancome","yango yasmina":"yango","vybperfumes":"vybperfumes","cloudmonster":"on","ugreen":"ugreen"}
SINGLE_BRAND_RETAILERS = {"Puma":"puma","Nike":"nike","Gap":"gap","Reef Perfumes":"reef perfumes","Damas":"damas"}

COLORS = ["black","white","grey","gray","green","blue","red","pink","purple","orange","yellow","brown","beige","cream","navy","gold","silver",
          "oatmeal","walnut","oak","bionic gold","tour yellow","natural","multicolour","multicolor","ivory","khaki","olive","burgundy","tan","nude","clear"]

def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = s.replace("&", " and ").replace("™", "").replace("®", "")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9.+ ]+", " ", s)).strip()

def find_brand(title, retailer="", given=""):
    if given:
        g = given.strip().lower(); g = ALIASES.get(g, g)
        return g, "source_field"
    t = " " + (title or "").lower().replace("’", "'") + " "
    best = None
    for b in sorted(BRANDS, key=len, reverse=True):
        if b in PREFIX_ONLY:
            if t.strip().startswith(b + " "): best = b; break
            continue
        if re.search(r"(?<![a-z])(?<!for )" + re.escape(b) + r"(?![a-z])", t):
            best = b; break
    if best:
        return ALIASES.get(best, best), "title_dictionary"
    if retailer in SINGLE_BRAND_RETAILERS:
        return SINGLE_BRAND_RETAILERS[retailer], "single_brand_retailer"
    return "", "unknown"

def brand_tier(brand):
    if not brand: return None
    return BRANDS.get(brand, BRANDS.get(ALIASES.get(brand, brand)))

def url_code(url, domain):
    u = url or ""
    pats = {"ae.puma.com": r"/(\d{6})\.html", "en-ae.sssports.com": r"/([A-Z0-9]{4,}-?[A-Z0-9]*)\.html", "nike.ae": r"/([A-Z0-9]{6,}-?\d*)\.html",
            "centrepointstores.com": r"/p/(\d+)", "gap.ae": r"/(\d{6,})\.html", "azadea.com": r"/([A-Z0-9]+_\d+_\d+)\.html",
            "levelshoes.com": r"-([a-z0-9]{6})\.html", "danubehome.com": r"-(\d{9,})", "ounass.ae": r"-(\d{9})_", "amazon.ae": r"/dp/([A-Z0-9]{10})",
            "virginmegastore.ae": r"/p/(\d+)", "mumzworld.com": r"-(\d{6,}[-a-z0-9]*)$", "gcc.luluhypermarket.com": r"/p/(\d+)",
            "aceuae.com": r"/(\d{6,})$", "ae.reefperfumes.com": r"/(p\d+)", "noon.com": r"/([A-Z0-9]{15,})/p", "damasjewellery.com": r"-([a-z]{4,}-[a-z0-9-]+)/$",
            "homesrus.ae": r"/en/([a-z0-9]+)-"}
    p = pats.get(domain)
    if not p: return ""
    m = re.search(p, u.split("?")[0])
    return m.group(1) if m else ""

def attrs(title):
    t = title or ""; tl = t.lower()
    out = {}
    m = re.search(r"(\d+(?:\.\d+)?)\s?(ml|mL|ML)\b", t);           out["size_volume"] = (m.group(1) + " ml") if m else ""
    m = re.search(r"(\d{1,3}(?:,\d{3})+|\d{3,6})\s?mAh", t, re.I);  out["capacity"] = (m.group(1).replace(",", "") + " mAh") if m else ""
    if not out["capacity"]:
        m = re.search(r"\b(\d+(?:\.\d+)?)\s?(GB|TB|L|W)\b", t)
        out["capacity"] = (m.group(1) + " " + m.group(2)) if m else ""
    m = re.search(r"\((\d+ ?x ?\d+ ?x ?\d+ ?cm)\)|(\d+ ?x ?\d+ ?g)\b|(\d+(?:\.\d+)?\s?(?:cm|mm|inch|M)\b)|\b(Size \d+|Small|Medium|Large|XL)\b", t)
    out["size"] = next((g for g in m.groups() if g), "") if m else ""
    col = ""
    for c in sorted(COLORS, key=len, reverse=True):
        if re.search(r"(?<![a-z])" + re.escape(c) + r"(?![a-z])", tl): col = c; break
    out["color"] = col
    m = re.search(r"\b(\d+(?:st|nd|rd|th) gen(?:eration)?|gen ?\d+|series ?\d+|\d{3,4} series|v\d+|mk ?\d+|max ?\d)\b", tl)
    out["generation"] = m.group(1) if m else ""
    m = re.search(r"\b([A-Z]{1,5}-?\d{3,}[A-Z0-9]*(?:/\d+)?|[A-Z]{2}\d{3,}[A-Z]?\d*(?:/\d+)?)\b", t)
    out["model_code"] = m.group(1) if m else ""
    return out

def model_name(title, brand):
    t = title or ""
    if brand:
        t = re.sub(re.escape(brand), "", t, flags=re.I)
    t = re.sub(r"\b(men'?s|women'?s|unisex|kids'?|youth|for men|for women|men|women)\b", " ", t, flags=re.I)
    t = re.sub(r"\s+", " ", t).strip(" -|,")
    return t[:90]

# priority category mapping (extends aggregator-research/scripts/analyze.py PRI; order matters)
CAT_RULES = [
 ("Perfume & fragrances", r"\b(perfumes?|parfum|parfume|eau de|edp|edt|cologne|fragrance|oud|attar|bakhoor|body mist)\b"),
 ("Beauty & skincare", r"\b(serum|moisturi[sz]er|cleanser|cleansing|skincare|skin care|sunscreen|spf|toner|face mask|face cream|night cream|day cream|hand cream|eye cream|body cream|lotion|face wash|shampoo|conditioner|shower gel|deodorant|antiperspirant|hand wash|hair mask|hair treatment|micellar|radiance|mascara|lipstick|lip gloss|lip liner|eyeliner|brow|blush|foundation|concealer|primer|makeup|fixing spray|nail polish|highlighter|bronzer|eyeshadow|lash|hair removal|ipl|epilator|shaver|trimmer|hair dryer|straightener)\b"),
 ("Smartphones & accessories", r"\b(iphone|galaxy s|galaxy a|galaxy z|smartphone|power bank|charging cable|charger|phone case|screen protector|selfie|tripod|airpods|earbuds|airtag|magsafe)\b"),
 ("Laptops", r"\b(laptop|macbook|notebook pc|chromebook)\b"),
 ("Electronics", r"\b(headphones?|speaker|soundbar|tv|television|camera|smartwatch|smart ring|gopro|action camera|playstation|ps5|xbox|nintendo|tablet|ipad|monitor|mesh wi-?fi|router|keyboard|mouse|surge protector|power strip|ssd|hdmi|tv wall mount)\b"),
 ("Home appliances", r"\b(fridge|refrigerator|washer|washing machine|dryer|air fryer|microwave|oven|vacuum|dishwasher|blender|kettle|coffee maker|coffee machine|espresso|air conditioner|fan|steam iron|iron|cooker|bottle warmer|formula dispenser|wipe warmer)\b"),
 ("Home & living", r"\b(sofa|bed|bedroom set|crib|mattress|pillow|duvet|towel|curtain|rug|lamp|chair|stool|table|table runner|cabinet|drawers?|wardrobe|cookware|pan|pot|bowl|mug|storage|rack|shed|decor|candle|vase|shelf)\b"),
 ("Sportswear & lifestyle", r"\b(running|training|trainer|football|yoga|gym|dumbbell|bike|tennis|padel|sportswear|rowing machine|treadmill|tracksuit|jersey|leggings|dri-fit|base layer|duffel|backpack|basketball shoes|activity centre|jumperoo|ride-on|helmet|ski|swimsuit)\b"),
 ("Fashion", r"\b(dress|shirt|t-shirt|tee|jeans|trousers|pants|skirt|jacket|coat|hoodie|sweater|sweatshirt|sneakers?|shoes?|boots?|sandals?|heels|pumps|bag|tote|clutch|handbag|wallet|sunglasses|top|blazer|shorts|loafers|moccasins|slippers|mules|abaya|jumpsuit|cardigan|cap|watch|bracelet|necklace|ring|earrings|puffer)\b"),
]
GROCERY = r"\b(paratha|chocolate|cadbury|ice cream|rice|oil|milk|snack|biscuit|coffee beans|wipes|diapers?|nappies)\b"
def category(title, src_cat=""):
    t = (title or "").lower()
    if re.search(GROCERY, t): return "Other (grocery / consumables)"
    if re.search(r"\b(drawers?|stool|bedroom set|sofa|sofabed|shed|wardrobe|table runner|office table|coffee table|end table|console table|nightstand|dresser|sideboard|dining (?:set|chair)|armchair|recliner|bed|tv unit|tv cabinet|desk)\b", t): return "Home & living"
    if re.search(r"\b(bag|handbag|tote|clutch|crossbody|backpack|wallet)\b", t) and not re.search(r"\b(running|training|duffel|backpack)\b", t): return "Fashion"
    for name, pat in CAT_RULES:
        if re.search(pat, t): return name
    return {"Fashion":"Fashion","Electronics":"Electronics","Home & Garden":"Home & living","Sports":"Sportswear & lifestyle","Beauty":"Beauty & skincare"}.get(src_cat, "Other useful consumer products")
