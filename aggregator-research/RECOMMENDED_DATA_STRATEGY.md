# Recommended data strategy (based on the 10 December 2026 test)

## Recommended setup

| Role | Platform | Access method | Status today |
|---|---|---|---|
| **Daily discovery (automated)** | DealOasis | Public deal pages from sitemap.xml, at most one run a day, 5 s between requests, honest user agent. robots.txt allows /deal/; terms are silent. | **Works today.** 130 deals collected and 21/21 readable checks matched. Get a written OK through its "Stores & partnerships" contact form to remove doubt. |
| **Price confirmation** | The retailer's own product page | One GET per shortlisted deal. If blocked, flag it for a manual check in Ahmad's own browser. No bypass. | Works for Azadea, Sun & Sand, Level Shoes, Nike, Puma, Danube Home, Mumzworld, Gap, Lulu, Centrepoint and others. **Blocked:** Amazon.ae, Noon, Sharaf DG, Virgin Megastore, Ounass. |
| **Beauty / perfume / electronics discovery and price-history validation** | **Greedy.ae** | **Only with written permission** (legal@greedy.ae). Ask for permission to use its deals and price history for commercial resale decisions, ideally through a feed or the .md pages at a stated rate. | **Not usable now.** Terms forbid scraping and commercial use. |
| Backup validation | Pricena | Only with prior written permission (contact form). | Not usable now. |
| Phones / laptops reference | Sasta.ae | Only with written permission (anchal@sasta.ae; its terms invite this). | Not usable now. |
| Not recommended | Fynds.ae (small, stale feed, prohibited), D4D Online (AI-read flyer prices, personal use only), www.d4d.com (unrelated crypto site) | – | – |

## Daily routine (once deployed; nothing is deployed now)

1. Each morning, collect new DealOasis deals since the last run (about 15–234 a day), using scripts/collect_dealoasis.py.
2. Dedupe, filter, rank, and re-check the top 15 at the retailer, using scripts/analyze.py and then scripts/daily_workflow.py.
3. Ahmad reviews the 10-item shortlist and manually opens any "NEEDS MANUAL CHECK" items. That takes about 20–30 minutes a day.
4. Beauty, perfume and electronics stay manual until a permission arrives.

## Costs

- **Money:** AED 0 extra. It runs on the existing VPS, with no subscriptions and no proxies.
- **Load on DealOasis:** about 120–240 page requests a day at 5 s spacing.
- **Permission requests:** free to ask. The answer and any fee are unknown.

## Risks

1. **DealOasis terms are silent, not a licence.** They could add a no-scraping clause or block us. Mitigation: ask for a written OK, and check its terms in each run.
2. **DealOasis may change format or volume.** It already looks like batch imports, all posted by "Community Member" at nearly the same time. Mitigation: the scripts log every request and parsing failures.
3. **The category gap:** without Greedy or another permitted beauty/perfume source, the priority categories stay mostly manual.
4. **Retailer blocks** stop automatic verification for the biggest electronics stores.
5. **"Was" prices are retailer claims,** so a big "discount" can still be an inflated list price. Only a permitted history source (Greedy or Pricena) fixes this.

## Next steps that need Ahmad's decision (nothing has been sent)

- Approve sending permission requests to Greedy.ae (legal@greedy.ae), and optionally Pricena, Sasta and DealOasis. The text would explain that Dubai Online is a small UAE reseller and ask whether it may use their deal and price-history data for internal buying decisions, and on what terms.
- Approve a repeat DealOasis collection on following days to measure repeatability.

## Final decision

The platforms are ranked by what was shown today, not by what they claim.

| Rank | Platform | Why |
|---|---|---|
| 1 | **DealOasis** | The only one we can collect today without breaking its terms. 130 real deals were collected. 21/21 readable retailer checks matched. Gives retailer URLs. Weak in beauty, perfume and electronics. |
| 2 | **Greedy.ae** | Best data seen: 30-day history, per-offer check times, strong beauty, perfume and electronics. **Terms forbid scraping and commercial use.** Usable only with written permission. |
| 3 | **Pricena** | Two-week price drops with history graphs and broad categories. **Commercial use forbidden without prior permission.** |
| 4 | **Sasta.ae** | Strong model matching for phones and laptops, but no discount feed and last checked 8 Dec when read on 10 Dec. **Forbidden without written permission**, which it invites by email. |
| 5 | **Fynds.ae** | Small (7 stores). The deal feed was 2 weeks stale. **Forbidden**, and plain requests hit a security checkpoint. |
| 6 | **D4D Online** | Flyer prices that it labels "AI-generated". **Personal use only.** (www.d4d.com itself is an unrelated crypto site.) |

1. **Best source for discovering daily UAE deals:** **DealOasis**, today, as the only one that can be used automatically and legitimately. It produced 130 deals today and the sitemap shows daily batches. Greedy's /deals page is the better deal list for beauty, perfume and electronics, but it needs written permission.
2. **Best for independent price-history validation:** **Greedy.ae.** Its drops are measured against its own recorded median from 8–30 days earlier, with a check time on each offer. Pricena is second (two-week drops and a history graph). **Neither can be used commercially without permission**, so today **no platform gives us legitimate independent price history.** DealOasis "was" prices are retailer claims.
3. **Broadest useful retailer coverage:** by their own claims, Greedy (39 stores, about 130,770 products), Sasta (38 stores, but about 1,578 products, mostly phones and laptops) and Pricena ("hundreds" of shops). Measured today: DealOasis gave 19 retailers in 130 deals. Greedy's single /deals page showed 10 stores.
4. **Enough Beauty, Perfume and Electronics coverage:** **Greedy** (fragrances 17,519, makeup 14,136, skincare 11,903 products, plus electronics). **Pricena** has broad categories. **Sasta** only for phones and laptops. **DealOasis does not**: 1 perfume, 1 personal-care and 19 electronics deals out of 130, and most of the electronics were at retailers that block automatic checks.
5. **Can be integrated automatically through legitimate methods:** only **DealOasis**, through its public deal pages and sitemap. robots.txt allows this, and its terms are silent rather than explicitly permitting it. **No platform offers an official API or feed.**
6. **Need permission, a partnership or paid access:** **Greedy** (legal@greedy.ae), **Sasta** (anchal@sasta.ae), **Fynds** (hello@fynds.ae), **Pricena** (contact form, "prior" permission) and **D4D Online** (written permission). **DealOasis** is optional but advisable, through its "Stores & partnerships" form. None advertises a paid data product, and prices for access are unknown.
7. **Can we build a useful daily deal-discovery workflow without scraping every retailer ourselves?** **Partly.** Yes for fashion, sportswear and home. Today one source plus automatic retailer re-checks gave a 10-deal verified shortlist in about 16 minutes, with no retailer browsing. **No, not yet, for beauty, perfume and electronics,** the categories Ahmad ranks first. That needs Greedy (or Pricena or Sasta) permission, or manual browsing.
8. **Cheapest practical way to operate it:** run the DealOasis collect → filter → verify scripts once a day on the existing VPS. That adds no cost: about 150 polite requests and about 16 minutes of runtime. Ask Greedy, and then Pricena and Sasta, for written permission, which costs nothing to ask. Until then, Ahmad checks the blocked-retailer and beauty/perfume items by hand in his own browser.
9. **Data limitations that remain:** no independent price history from a permitted source; "was" prices are the retailer's own claims; no brand, model or variant fields and no real stock or size data from DealOasis; 30% of sampled deals could not be verified automatically (Amazon, Noon, Sharaf DG, Virgin, Ounass block plain requests); the category mix depends on what DealOasis posts (fashion-heavy today); no cross-platform overlap was found (0/130), so aggregators cannot confirm each other's deals; repeatability is measured over one day only; and DealOasis's terms are silent, not a licence, so its terms could change.

**Success criterion: "Can Dubai Online automatically discover enough accurate, attractive UAE shopping deals every day without manually checking dozens of retailer websites?"**
**Answer: partly.** Today it worked for fashion, sportswear and home: 130 real deals, 10 verified shortlisted, about 20–30 minutes of human review. It does not yet work for beauty, perfume and electronics. The sources that cover those well forbid automated or commercial use, and the big electronics retailers block automatic verification. The deciding step is getting written permission from Greedy.ae.

