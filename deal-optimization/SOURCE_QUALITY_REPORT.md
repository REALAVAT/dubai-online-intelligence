# Source quality report

Date: December 10, 2026, Dubai time.

DealOasis and Centrepoint were measured today. Greedy, Pricena, Sasta, Fynds and D4D Online were **not collected again**. They are reassessed from the evidence saved this morning (`aggregator-research/`) and from how that evidence matched today's records.

## Measured sources

| Measure | DealOasis, morning set (posted Dec 10) | DealOasis, older set (posted Dec 8) | Centrepoint public listing |
|---|---|---|---|
| Deal records | 130 | 200 | 86 (of 252 listing rows) |
| Retailers covered | 19 | 19 (24 across both sets) | 1 |
| Brand known (our extraction) | 122 (94%) | 172 (86%) | 86 (100%, a source field) |
| Exact identity | 74 (57%) | 69 (35%) | 86 (100%: SKU, colour, ml from source) |
| Retailer price matched today | 76 | 133 | 80 of 80 checked |
| Price changed at the retailer | 2 | 10 (stale) | 2 rose during the day (Burberry, Prada) |
| Out of stock | 1 | 0 | 0 |
| On domains that block checks, or unreadable | 48 blocked | 40 blocked, 15 Carrefour unreadable, 1 403, 1 no response | 0 |
| GOOD deals (final config) | 7 | 18 | 8 |
| Shortlisted | 7 | 17 | 8 |
| Freshness | Re-read 45 min later: 0 price or vote changes. No new deals posted after 09:16 Dubai time. | Older set has 5× more stale prices than the morning set. | Listing is live. 2 price rises within the day. |
| Brand/model/variant fields in the source | Empty. Extracted from titles. | Same | Brand, SKU, colour and size are provided |
| Availability field | Always "InStock", so useless | Same | Real stock flag |
| Community signal | Votes (real) | Votes (real) | None |
| Category strength | Fashion, sneakers, home. Weak on beauty and electronics, which mostly point to blocked retailers. | Fashion-heavy (106/200) | Perfume, beauty and men's shoes, from the 3 pages permitted so far |

### DealOasis

DealOasis is still the best **discovery** source. It is broad (24 retailers), allowed by robots.txt for `/deal/`, and carries real community votes.

Its weaknesses:
- about 40% of its deals point to retailers that block verification
- it has no structured identity fields
- its availability field is meaningless
- its pages are never updated after posting, so older deals go stale

**Use it for discovery only, and always re-check the price at the retailer.**

### Centrepoint listing

Centrepoint is the best **data-quality** source:
- 100% exact identity
- 80 of 80 prices matched
- a real stock flag

It was collected only with the same plain-GET approach and the same 3 public pages used in the feasibility test, as already permitted. No new pages were added. It is a single retailer and has no comparison data.

## Reassessed from existing evidence only (no new collection)

| Source | What the saved evidence shows | Overlap with today's records | Verdict |
|---|---|---|---|
| Greedy.ae | Strongest perfume, beauty and electronics coverage. Its own 8–30-day median price history (independent, not list prices). One plain read of /deals.md gave 60 drops, but most were Sharaf DG and Amazon. Terms: no scraping or commercial use. Cloudflare on /deals in a browser. | 0 products matched by identity key | The **highest-value missing piece**: real price history and comparisons. Usable only with written permission (legal@greedy.ae). Analyst judgement. |
| Pricena | Its own two-week price-drop measure and a history graph. Broad GCC catalogue. Terms forbid commercial use without prior permission. | Not collected, so 0 | Second choice for price history, if permission is granted. |
| Sasta.ae | Phones and laptops with strong variant matching. Last price check was Dec 8 (2 days old). No history. Terms forbid automated or bulk collection, but permission is offered (anchal@sasta.ae). | 0 (Dubai Online's records have almost no phones or laptops) | Useful only for phone and laptop comparisons, with permission. |
| Fynds.ae | /api/offers feed was stale (refreshed Nov 26). No retailer URLs. Vercel 429 checkpoint. Terms forbid commercial scraping. | 0 | Low value. Do not pursue. |
| D4D Online (d4donline.com) | Flyer aggregator for hypermarkets (images or PDF offers). d4d.com itself is an unrelated crypto site. | None (flyers aren't product records) | Low value for this pipeline. |

## Summary (analyst judgement, based on the measurements above)

- **Discovery:** DealOasis, plus the permitted retailer listings (Centrepoint).
- **Verification:** the retailers' own product pages. This works for Nike, Sun & Sand Sports, Centrepoint, Brands For Less, Lulu, Level Shoes, Gap, Danube, Homes R Us, Puma, Azadea, ACE, Damas and Mumzworld. It fails for Amazon, Noon, Sharaf DG, Virgin, Ounass, Farfetch and Namshi, and Carrefour's price isn't machine-readable.
- **Comparison and history:** **no legitimate source today.** This is the single biggest gap.
