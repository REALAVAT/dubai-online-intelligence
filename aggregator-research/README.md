# Aggregator-first strategy: research and real-data test (10 December 2026)

Question: can existing UAE deal aggregators and price-comparison sites supply real, accurate daily deals through legitimate, repeatable access, so that Dubai Online doesn't have to scrape every retailer?

**Short answer: partly.** Only DealOasis can be collected legitimately today. It gave 130 real deals, and every price we could check on the retailer's own page matched (21/21). It produced a 10-item verified shortlist in about 16 minutes. But it is weak in beauty, perfume and electronics. The platforms that are strong there (Greedy.ae, Pricena, Sasta, Fynds, D4D Online) forbid automated or commercial use without written permission. www.d4d.com is an unrelated crypto site.

| File | What it is |
|---|---|
| [AGGREGATOR_RESEARCH.md](AGGREGATOR_RESEARCH.md) | Findings for all six platforms, with quoted terms and URLs |
| [AGGREGATOR_COMPARISON.csv](AGGREGATOR_COMPARISON.csv) | Side-by-side comparison |
| [REAL_AGGREGATOR_DATA/](REAL_AGGREGATOR_DATA/) | Real CSV exports: 130 DealOasis deals, the enriched version, the 30-record verification sample, the 15 workflow candidates and the 10-item shortlist |
| [DATA_VERIFICATION_REPORT.md](DATA_VERIFICATION_REPORT.md) | Retailer-page verification and field completeness |
| [DAILY_WORKFLOW_TEST.md](DAILY_WORKFLOW_TEST.md) | The daily workflow, run for real, with timings and manual effort |
| [RECOMMENDED_DATA_STRATEGY.md](RECOMMENDED_DATA_STRATEGY.md) | Recommendation, roles, access methods, risks, costs and the final answers |
| [scripts/](scripts/) | All scripts used (Python 3, requests, BeautifulSoup, Playwright for screenshots) |
| [evidence/](evidence/) | Access log of every request, analysis.json, workflow logs and screenshots. Saved raw pages are in the private repo only. |

Rules followed: no CAPTCHA, Cloudflare or checkpoint bypass; no proxies, stealth or identity switching; no retries of blocked URLs; no logins or forms; nobody contacted; no data exported from platforms whose terms forbid it.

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

