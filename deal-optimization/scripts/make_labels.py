"""Analyst review labels (Round 2-6 evaluation ground truth). Written by reading every deal record's title, brand, price and claimed
discount BEFORE comparing configurations; never derived from any score. Judgement criteria (same for every record):
  G - recognisable, in-demand product; meaningful AED saving; practical to source locally and explain in an Instagram Story
  M - weak for Dubai Online: obscure/private-label product, tiny AED saving, consumable/grocery/baby niche, bulky furniture,
      sized niche luxury (> ~AED 1,000 sized apparel/shoes from niche designers), or a large claimed % on an unremarkable item
  I - cannot judge from the available information (e.g. bundle contents unknown, price driven by gold weight)
Labels judge the OFFER AS LISTED. Whether the price is still correct is a separate verification question (VERIFICATION_RESULTS.csv).
Usage: make_labels.py  -> data/analyst_labels.csv"""
import csv, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
G, M, I = "G", "M", "I"
DO = {  # DealOasis records (uid -> label, reason)
 "DO-177b9db9": (G, "Puma Nitro trainer, AED 180 off"), "DO-53f6cef1": (M, "kids backpack, AED 50 saving"),
 "DO-c26d50be": (G, "Puma Speedcat (trending), AED 130 off"), "DO-32616669": (G, "Puma Speedcat OG, AED 160 off"),
 "DO-528b9855": (M, "sized designer dress, niche"), "DO-dfbf724c": (M, "sized designer dress, niche"), "DO-aa54d86c": (M, "niche luxury sandals > AED 3,000"),
 "DO-58cd15e7": (G, "Coach leather bag, recognisable, AED 1,020 off, no size issue"), "DO-a62fad42": (M, "sized designer dress"),
 "DO-584e3113": (M, "niche luxury dress ~AED 3,000"), "DO-f7178f7b": (M, "niche luxury mules"), "DO-8a65364f": (G, "Marc Jacobs Snapshot bag - popular model, AED 1,175 off"),
 "DO-0cece26a": (M, "luxury jeans > AED 3,000"), "DO-5f7b9e4d": (M, "niche luxury sandals"), "DO-39177198": (M, "obscure brand tote"),
 "DO-98bca3a1": (M, "niche luxury dress"), "DO-8c15ed83": (M, "niche luxury dress"), "DO-90e02a2a": (M, "niche luxury sandals"), "DO-a4e89902": (M, "sized designer dress"),
 "DO-c985e58f": (M, "baby niche, AED 91 off"), "DO-ae5fe672": (M, "bulky baby furniture, little-known brand"), "DO-6a40fd73": (M, "bulky baby furniture"),
 "DO-f734d18b": (M, "baby appliance outside priority categories"), "DO-bafa0e82": (M, "AED 10 cable"),
 "DO-3e948d6a": (M, "niche designer loafers"), "DO-87d30522": (M, "niche designer sneakers ~AED 945"), "DO-fc63ab91": (M, "luxury moccasins > AED 2,000, sized"),
 "DO-31592450": (M, "niche designer loafers"), "DO-3a5fe319": (G, "On Cloudrunner 3 - in-demand running brand, AED 219 off"),
 "DO-88d34a13": (M, "luxury sneaker AED 1,335, sized, high capital"), "DO-687100ee": (M, "niche luxury pumps"), "DO-9f9cd189": (M, "niche designer bag"),
 "DO-882b0d5b": (M, "niche luxury slippers"), "DO-5b90988b": (M, "luxury bag ~AED 5,000"), "DO-160b6f3b": (M, "luxury pumps ~AED 3,000"),
 "DO-c88b0411": (M, "niche designer bag"), "DO-e9c07a9f": (M, "niche designer clutch"), "DO-925f61d5": (M, "luxury pumps > AED 4,000"),
 "DO-4b9b2b42": (M, "bulky bedroom set"), "DO-59ec0928": (M, "kids sized apparel"), "DO-fde9fb51": (M, "kids sized apparel"), "DO-939777fb": (M, "kids sized apparel"),
 "DO-f43b09c1": (M, "bulky furniture"), "DO-cabb7aa9": (M, "AED 35 stool"), "DO-2add9e17": (M, "furniture, private label"), "DO-0fed5583": (M, "bulky furniture, private label"),
 "DO-21810cb4": (I, "gold jewellery - value depends on gold weight/price, not judged"), "DO-7508e297": (M, "fashion accessory, small saving"),
 "DO-dd1a97d2": (M, "table runner"), "DO-e528885c": (M, "sized top, small saving"), "DO-e4f59c36": (M, "clearance skirt, AED 59 sized apparel - low value"),
 "DO-e79b7f8e": (M, "candle"), "DO-8a2f7c18": (M, "single bowl"), "DO-3091a1c2": (M, "t-shirt, AED 50 saving"), "DO-2328c0be": (M, "sized cardigan"),
 "DO-82a805d1": (M, "kids tracksuit"), "DO-e2132390": (M, "cap, AED 30 saving"), "DO-14e71e6a": (M, "leggings, AED 64 saving"),
 "DO-b932bd15": (G, "adidas Germany 1994 retro jersey - World Cup 2026 demand, AED 164 off"), "DO-732c1bd1": (M, "kids football boots"),
 "DO-105b32cd": (M, "running t-shirt AED 225"), "DO-ec7e0491": (G, "Under Armour duffel, unsized, AED 80 off at AED 99"),
 "DO-ce05465d": (G, "Timberland mules, AED 230 off"), "DO-10c886e9": (G, "Puma Speedcat OG, AED 170 off"), "DO-7901b8c9": (G, "ASICS GT-1000 15 - popular running shoe, AED 191 off"),
 "DO-d4d4a80b": (G, "ASICS Gel-Quantum, AED 136 off"), "DO-f01f65f5": (G, "Timberland Chelsea boots, AED 200 off"), "DO-fd7e96ee": (M, "football (ball), low value"),
 "DO-57fe2586": (G, "ASICS Gel-Contend 10 budget runner, AED 126 off"), "DO-9d4950c4": (G, "ASICS Versablast 4 at AED 179, AED 191 off"),
 "DO-d9f8678f": (G, "Guess watch, unsized, AED 255 off"), "DO-22d65b7d": (M, "running shorts AED 279, AED 100 off"), "DO-0b76cffa": (M, "sweatshirt, AED 100 off"),
 "DO-b32bdff5": (G, "Nike Air Max family, AED 370 off"), "DO-f372ccf8": (M, "base layer top"), "DO-58443e44": (M, "little-known Nike model"),
 "DO-7b21be8b": (G, "Nike Shox Ride 2, 47% / AED 450 off"), "DO-e3f8c9eb": (G, "Nike Air Max, AED 300 off"), "DO-6102bc0a": (G, "Nike Air Max 95, AED 300 off"),
 "DO-3cf0ff33": (G, "Nike Shox TL (popular), AED 450 off"), "DO-58c612ba": (M, "niche signature basketball shoe"),
 "DO-4410190f": (G, "Air Jordan 4 Retro - high demand, AED 320 off"), "DO-dd82471c": (G, "Air Jordan 4 Retro - high demand, AED 300 off"),
 "DO-e99f055f": (M, "bulky metal shed"), "DO-06ba8fe8": (M, "obscure mini camera"), "DO-353bf762": (G, "GoPro action camera, AED 450 off"),
 "DO-dabe51da": (G, "GoPro Max2, AED 770 off"), "DO-cfa8a330": (M, "regional smart speaker, AED 70 off"), "DO-e0230a17": (M, "regional smart speaker, AED 70 off"),
 "DO-641e7e13": (M, "regional smart speaker, title incomplete"), "DO-ca83e63a": (M, "regional smart speaker"), "DO-2786c772": (M, "regional smart speaker"),
 "DO-d803b54c": (M, "regional smart speaker"), "DO-81a5b9d2": (M, "kids ride-on suitcase, 71% claimed"), "DO-70918c57": (M, "kids ride-on suitcase, 71% claimed"),
 "DO-d568ba58": (G, "Ultrahuman Ring AIR smart ring, AED 420 off"), "DO-9cd8b872": (M, "HDMI cable"), "DO-94a7b934": (M, "drying rack"),
 "DO-0b1f5f06": (G, "UGREEN 25,000 mAh 200 W power bank, AED 120 off"), "DO-15156519": (G, "Anker Soundcore 2 speaker at AED 112"),
 "DO-e9ee3a34": (M, "no-name nebuliser"), "DO-ae32e725": (G, "UGREEN 20,000 mAh 100 W power bank, AED 83 off"), "DO-6155dc82": (M, "power strip, AED 32 saving"),
 "DO-b6feff2d": (M, "no-name ring light"), "DO-8c45a2d1": (M, "bulky rowing machine ~AED 5,000"), "DO-ac0972d9": (G, "Philips Lumea IPL 8000, AED 650 off"),
 "DO-478c8669": (G, "Philips Pro 5000 head shaver, AED 99 off"), "DO-d0b8fef4": (G, "TP-Link Deco Wi-Fi 7 mesh 3-pack, AED 370 off"),
 "DO-9d7580ef": (M, "private-label coffee maker"), "DO-e29721d0": (M, "private-label air fryer"), "DO-411b5846": (M, "private-label vacuum"),
 "DO-28a36c3e": (M, "basic steam iron, AED 80 off"), "DO-093c4b59": (M, "private-label speaker"), "DO-ae4fee50": (M, "private-label speaker"),
 "DO-009aebf5": (M, "private-label speaker"), "DO-3340bfed": (M, "little-known perfume brand"), "DO-7fb439e0": (I, "bundle contents not stated"),
 "DO-1a46d712": (I, "bundle contents not stated"), "DO-c414c3d3": (G, "F1 Abu Dhabi tee in Grand Prix season, AED 100 off"), "DO-b6ecb7c3": (M, "kids sneakers, AED 50 off"),
 "DO-9df2034e": (G, "Puma Speedcat Ballet, AED 180 off"), "DO-efafe80f": (G, "PUMA x ROSE Speedcat collab, AED 140 off"), "DO-bce58de7": (M, "niche luxury sandals > AED 4,000"),
 "DO-d17dba94": (M, "baby consumable"), "DO-bcc99b4a": (M, "baby appliance outside priority categories"), "DO-423399b7": (M, "baby toy"),
 "DO-8d2523b1": (M, "baby wipes"), "DO-1b9d5c4b": (M, "wipe warmer"), "DO-1cf81bdb": (M, "grocery"), "DO-e9abbc48": (M, "grocery"),
}
CP_G = {"Calvin Klein Sheer Beauty": "CK EDT 100 ml at AED 99", "Elie Saab Le Parfum": "Elie Saab EDP 90 ml, AED 327 off", "Versace Eros Pour Femme": "Versace EDP 100 ml, AED 318 off",
        "Guess Men's 1981": "Guess EDT 100 ml at AED 75", "Paco Rabanne 1 Million": "1 Million EDT 200 ml, AED 434 off", "Guess Seductive": "Guess EDT 75 ml at AED 69",
        "My Burberry Black": "Burberry EDP 90 ml", "Burberry Women's Brit": "Burberry Brit EDP 100 ml, AED 183 off", "Hugo Boss No.1": "Boss No.1 EDT 100 ml at AED 129"}
EXTRA = {}  # older DealOasis deals are added below by the second labelling pass (OLDER dict)
OLDER = {}
try:
    from labels_older import OLDER
except ImportError:
    pass
out = []
for r in csv.DictReader(open(ROOT / "data/universe.csv")):
    if not r["title"] or not (r["previous_price_retailer_claimed"] or r["source"] == "dealoasis"): continue
    u = r["uid"]
    if u in DO: lab, why = DO[u]
    elif u in OLDER: lab, why = OLDER[u]
    elif r["source"] == "centrepoint":
        k = next((k for k in CP_G if k in r["title"]), None)
        if k: lab, why = G, CP_G[k]
        elif r["category"] == "Beauty & skincare": lab, why = M, "low-priced cosmetic, AED saving under ~30"
        else: lab, why = M, "mass-market men's shoe, modest brand appeal / sized"
    else: continue
    out.append({"uid": u, "label": lab, "reason": why, "title": r["title"][:90], "retailer": r["retailer"], "price": r["current_price"]})
with open(ROOT / "data/analyst_labels.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["uid","label","reason","title","retailer","price"]); w.writeheader(); w.writerows(out)
from collections import Counter
print(len(out), Counter(o["label"] for o in out))
missing = [r["uid"] for r in csv.DictReader(open(ROOT / "data/universe.csv")) if r["source_set"] == "dealoasis_older" and r["title"] and r["uid"] not in OLDER]
print("older deals still unlabelled:", len(missing))
