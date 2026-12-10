# Deal filtering methodology

Dubai Online, December 10, 2026. All times are Dubai time (UTC+4).

This document explains how every deal record passes through Stages A–E. The code is `scripts/pipeline.py`. The final settings are in `configs/FINAL_CONFIG.json`.

## Input data (real records only)

| Set | Records | Collected | How |
|---|---|---|---|
| DealOasis, morning set | 130 | 12:03–12:17 (aggregator study) | Raw CSV in `aggregator-research/REAL_AGGREGATOR_DATA/`. Read only, never modified. |
| DealOasis, same 130 re-read | 130 | 12:47–13:05 | `scripts/snapshot_dealoasis.py` → `data/dealoasis_snapshot_2026-12-10_pm.csv` |
| DealOasis, older deals | 200 | 13:08–13:28 | Sitemap positions 131–330, all posted Dec 8 → `data/dealoasis_older_deals_2026-12-10_pm.csv` |
| Centrepoint public listing | 252 rows, 86 with a reduced price | 12:48 | Same 3 listing pages as the feasibility test (beauty p1–p2, men's shoes p1). The collector was copied and its output redirected to `data/centrepoint/runs/2026-12-10_pm/`. |

That gives 582 records, of which 416 are deal records: 330 from DealOasis and 86 Centrepoint items showing a reduced price.

Access rules followed throughout:
- DealOasis robots.txt allows `/deal/`. One GET every 5 s, no retries.
- Centrepoint: plain GET of the same public pages as before, nothing new. No fresh Centrepoint pages were added.
- Retailer product pages: one GET each, 5 s apart. A domain that blocked or didn't respond earlier today was never requested again.
- Greedy, Pricena, Sasta, Fynds and D4D were **not** collected. They were reassessed from the evidence saved this morning only.

## Stage A: data quality filter

**Hard rejects** (record is not shortlisted):
- unreadable record
- missing or invalid product URL
- missing current price
- not a deal (no reduced price shown)
- duplicate: same retailer URL, or same retailer + title + price
- expired or unavailable at the retailer: page gone, redirected away, or out of stock
- price rose at the retailer since the source listed it
- this morning's retailer check found a different price, and there was no newer check
- price outside AED 30–5,000
- claimed discount below 20%
- AED saving below 25
- broken image URL
- grocery or consumable category

**Flags** (record stays, confidence goes down):
- brand unknown
- retailer blocks automated checks: Amazon, Noon, Sharaf DG, Virgin and Ounass are in the config's blocked list. Farfetch (403) and Namshi (no response) blocked during Round 4 and are recorded as unverified.
- claimed discount above 75% (treated as unreliable)
- price changed during the day
- retailer price now lower than the source showed (the aggregator price is stale)
- kids or baby item
- niche designer item above AED 1,000
- perfume with no size stated

Missing optional fields never reject a record. They only lower the Data Confidence score.

## Stage B: identity and variants

`scripts/identity.py` extracts the following, but only from the title, the URL, the source fields or the retailer page:
- brand
- model name
- model code or SKU (from the URL pattern of each retailer)
- colour, size, volume (ml), capacity (mAh/W/GB), generation
- category

Nothing is guessed.

Identity levels:
- **exact**: brand, a model code or SKU, and the attribute that defines the variant for that category (ml for perfume, a capacity or model code for electronics, a colour for sized goods).
- **exact model, size not specified**: the same, but for shoes and clothing where the deal doesn't say which sizes are in stock.
- **probable**: brand plus a descriptive model name.
- **uncertain**: everything else.

Different colours of the same item are grouped into a variant group. Only the best one is shortlisted. Different models, capacities, sizes or colours are never merged.

## Stage C: real price advantage

Evidence, in order of strength:
1. **Retailer page today.** Round 4 re-check, plus a final re-check of the shortlist.
2. **Same product at another retailer.** It must have the same brand, model tokens (ignoring colour and generic words), ml and capacity. A colour mismatch disqualifies it. The comparison also includes the Greedy /deals.md and Fynds /api/offers lists saved this morning, used as evidence only.
3. **Independent price history.** None is legitimately available today.
4. **Retailer's crossed-out "was" price.** A weaker, separate signal, always labelled *retailer-claimed*. It is capped at 40 of 100 points on the price-advantage component.

Result: only **2 of 416** deal records had a comparable price elsewhere. Both are the Puma Speedcat OG: AED 359 at Puma and AED 349 at Sun & Sand Sports, a probable match because the Puma listing doesn't name a colour. For every other record the price advantage is **unknown**, and the CSVs say so.

## Stage D: product and deal quality

Signals used:
- brand recognition tier. This is an explicit analyst list in `identity.py`, a judgement, not demand data.
- DealOasis community "Deal" votes, a real signal (DealOasis records only)
- AED saving
- whether the claimed % is credible
- price band

No ratings, reviews or demand figures were available or invented.

## Stage E: commercial potential

Signals used:
- price band suited to Instagram resale (AED 50–1,500 is best)
- how resellable the category is. Shoes, bags and watches score higher than sized clothing, which scores higher than balls.
- penalties for kids items, sized clothing and niche designer items over AED 1,000
- brand tier

**Profit is never calculated.** There is no acquisition, delivery or fee data. Every record says "resale/profit potential: UNVERIFIED".

## Classification (final settings)

- **TOP DEAL**: Deal Score ≥ 80 **and** Data Confidence ≥ 80 **and** a real comparable price exists. *No record qualified today.*
- **GOOD DEAL**: Deal Score ≥ 72 and Data Confidence ≥ 75.
- **REVIEW**: Deal Score ≥ 50 but not GOOD. These are potentially interesting but missing evidence. Many are on retailers that block automated checks.
- **REJECT**: any hard Stage A failure, or Deal Score < 50.

The shortlist is the GOOD records, minus repeat colours of the same item, minus anything that fails the final re-check.
