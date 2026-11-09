# Omnea Outgrows Vertice; Exit Odds Stay Even

*Competitive analysis of Omnea (omnea.co) versus Vertice (vertice.one). Data as of 9 November 2026. All probabilities are analyst estimates from a reproducible model, saved as `research_notes/Omnea vs Vertice competitive analysis/odds_model_omnea_vs_vertice.py`.*

## Executive brief

**Bottom line:** Which company is more likely to succeed depends on how success is defined. If success means **winning the category**, that is, becoming the more valuable independent procurement platform of the two by about 2030, Omnea is the better bet, at **about 58% versus 42%** on our composite head-to-head. It is growing roughly three times as fast (company-claimed >3x a year, three years running, against Vertice's silence since January 2025 and its fall to #47 on Sifted's 2026 list), and it has a fresher US growth-fund syndicate, larger US enterprise logos and a valuation bar of roughly half Vertice's. If success means **a five-year exit**, the two are tied at **about 26% each** for a successful exit by November 2031. If success means **a large exit in absolute dollars**, Vertice keeps the edge, at **11% versus 7%** for an exit of $500M or more, because it starts larger, with an estimated $40–80M ARR, 1,000+ customers and an owned pricing dataset that a buyer can value. Both companies are more likely to be **still private in 2031** (46–49%) than to have exited, and both face better-funded platforms: Zip, Coupa and Ramp.

| 5-year outcome (to Nov 2031): base case, with low–high in brackets | **Vertice** | **Omnea** |
|---|---|---|
| Successful exit (IPO, strategic sale, PE buyout, or sale at ≥ ~½ of last mark) | **26%** (16–38) | **26%** (16–39) |
| Exit at or above own last valuation (Vertice ~$500M reported; Omnea ~$250M estimated) | **11%** (5–24) | **12%** (5–25) |
| Exit at ≥ $500M (common yardstick) | **11%** (5–24) | **7%** (3–16) |
| Shutdown or fire sale | **15%** (32–8) | **13%** (31–6) |
| Still private at 5 years | **46%** | **49%** |
| Head-to-head: more likely to lead the pair by ~2030 | **42%** | **58%** |

**Key takeaways**

1. **Omnea leads on momentum, Vertice on scale.** Omnea claims revenue tripled in the 12 months to June 2026, its "third consecutive year of more than 3x growth" ([GlobeNewswire](https://www.globenewswire.com/news-release/2026/07/28/3334207/0/en/omnea-triples-revenue-in-twelve-months-as-enterprises-choose-agentic-operating-system-for-procurement.html)). Vertice is about twice Omnea's headcount and claims 1,000+ customers, but it has disclosed no growth figure since January 2025.
2. **They now compete head-to-head.** The overlap is intake-to-procure orchestration and SaaS renewals at tech and fintech companies. Vertice runs a "Vertice vs Omnea" attack page. Omnea countered Vertice's data moat by licensing **Tropic's** price benchmarks in June 2026, and is hiring country GMs for DACH, France and the Nordics, which is Vertice's home turf.
3. **The business models differ at the root.** Vertice sells *outcomes*: negotiation as a service, a contractual savings guarantee, owned benchmarks and the Ana negotiation agent. Omnea sells *software*: an "agentic operating system" for the whole supplier lifecycle, without negotiators and without payments.
4. **The scorecard favours Omnea 7.1 to 6.4.** Vertice wins only when scale, founders and analyst recognition are weighted heavily, where it scores 6.8 to 6.6.
5. **The valuation hurdles diverge sharply.** At the 2026 private-SaaS median of 4x, Vertice's ~$500M mark needs about **$125M ARR**. Omnea's estimated ~$250M needs about **$62M**. Omnea could grow into its mark within about a year; Vertice needs two to three.
6. **A merger between them is unlikely (~5%).** An Omnea–Tropic combination, or Vertice buying Tropic, is the more natural deal. Coupa, ServiceNow, SAP, Workday and Ramp are the plausible acquirers of either company.
7. **Watch these next:** an Omnea Series C (price and timing); either company's FY2025 Companies House accounts; a Vertice Series D or debt raise; and whether Omnea's European GMs win deals against Vertice.

### Data-quality caveats

| Caveat | Handling |
|---|---|
| Direct fetches of omnea.co, vertice.one, Yahoo Finance and Companies House failed. Findings come from **search-result snippets** of the cited pages. | Spot-check figures before external use. Verbatim quotes are snippet text. |
| **Neither company discloses ARR or revenue.** | ARR ranges are **analyst estimates**: Omnea $25–60M and Vertice $40–80M combined with Vendr, both for late 2026. |
| **Omnea's valuation is undisclosed.** Dealroom estimates ~$200M (range $100–250M) and PremierAlts ~$298M. Vertice's ~$500M comes from unnamed sources cited by TechCrunch. | Omnea's hurdle is modelled at a $250M midpoint. Both marks are labeled as estimated or reported. |
| **Companies House accounts were not read.** Omnea files small-company accounts with no P&L. Its FY2025 accounts and Vertice Group's (due 31 Dec 2026) were not accessed. | Pomanda's figures from Omnea's Dec 2024 accounts are the only registry-derived data used. |
| Growth multiples are company-reported and unaudited. Aggregator data conflicts (e.g., Tracxn shows $138M raised for Omnea; Prospeo shows $365K revenue). | Outliers are discarded. Labels used: **[D]** disclosed or claimed, **[E]** estimate, **[R]** registry. |

## Same city, same age, opposite trajectories

Both companies are London procurement-software start-ups incorporated within two months of each other. They have taken very different routes. Vertice (Vertice Technology Ltd, incorporated 30 November 2021) began by buying SaaS on customers' behalf and grew through acquisition, absorbing Vendr in June 2026. Omnea (Omnea Limited, Companies House 13869078, incorporated 24 January 2022) began as an AI-native intake tool and has grown organically, adding headcount at roughly 8x in about 20 months ([Companies House](https://find-and-update.company-information.service.gov.uk/company/13869078); [Procurement Magazine](https://procurementmag.com/news/omena)).

| | **Omnea** | **Vertice** |
|---|---|---|
| **Founded / entity** | Inc. 24 Jan 2022 [R]; Tracxn says 2021 | Inc. 30 Nov 2021; operating from Jan 2022 ([TechCrunch](https://techcrunch.com/2025/01/21/vertice-raises-50m-for-its-ai-powered-saas-spend-platform/)) |
| **Founders and prior exits** | Ben Freeman (CEO) and Ben Allen (CTO), both early senior executives at Tessian, which Proofpoint acquired in 2023. First-time founders; no founder exits ([Procurement Magazine](https://procurementmag.com/news/omnea-series-b-funding)) | Brothers Eldar and Roy Tuvey. Two founder exits: ScanSafe to Cisco (2009, ~$200M) and Wandera to Jamf (2021, ~$400M) ([UKTN](https://uktechnews.co.uk/2022/05/20/serial-founders-raise-26m-series-a-for-new-b2b-saas-purchasing-platform/); [TechRound](https://techround.co.uk/saas-66/8-vertice/)) |
| **HQ and offices** | London, plus New York (opened Jan 2026). Hiring GMs for DACH, France, the Nordics and Israel (Oct 2026) ([Omnea](https://www.omnea.co/resource/arie-barendrecht-appointed-as-us-gm); [Point Nine jobs](https://jobs.pointnine.com/companies/omnea/jobs/97526900-gm-vp-sales-dach)) | London, plus New York, Brno, Sydney and Johannesburg, with Vendr's US team since Jun 2026 ([TechCrunch](https://techcrunch.com/2025/01/21/vertice-raises-50m-for-its-ai-powered-saas-spend-platform/)) |
| **Employees** | 25 in the Dec 2024 accounts [R via Pomanda]; "150+" Jan 2026 [D]; +64% in H1 2026 [D]; 170–215 on aggregators [E]. **About 190–250 now [E]** ([Pomanda](https://pomanda.com/company/13869078/omnea-limited); [PitchBook](https://pitchbook.com/profiles/company/498502-54)) | "400+" [D]; 477 (LeadIQ, May 2026) [E]; 500 (Tracxn) [E]. Includes about 200 from Vendr ([Vertice About](https://www.vertice.one/about)) |
| **Total raised and rounds** | **~$75M**: seed ~$5M (Point Nine, First Round); Series A $20M, Oct 2024 (Accel); Series B $50M, 17 Sep 2025 ([Omnea Series A](https://www.omnea.co/press-release/series-a-announcement); [PR Newswire](https://www.prnewswire.com/news-releases/omnea-raises-50m-to-make-procurement-every-cfos-competitive-advantage-302559153.html)) | **~$101M**: Series A $26M, May 2022; Series B $25M, Jan 2024; Series C $50M, Jan 2025 ([Yahoo Finance](https://finance.yahoo.com/news/vertice-raises-50-million-series-084000144.html)) |
| **Investors** | Insight Partners and Khosla Ventures (co-led B), Accel, Point Nine, First Round, Prosus, Entrepreneur First | Lakestar (led C), Bessemer and 83North (A, B, C), Perpetual Growth, CF Private Equity |
| **Months since last round** | ~14. Cash was £15.9M at Dec 2024 [R via Pomanda], before the $50M B | ~22. Vendr acquisition terms undisclosed; no 2026 round or debt found |
| **Last valuation** | **Undisclosed.** ~$200M (Dealroom, range $100–250M) and $298M (PremierAlts) [E] ([Dealroom](https://dealroom.co/companies/omnea/); [PremierAlts](https://www.premieralts.com/companies/omnea/valuation)) | **~$500M reported** (TechCrunch's unnamed sources, Jan 2025; the company called it an up-round) |
| **Revenue and ARR descriptors (dated)** | ~8x in the year to Oct 2024; **5x** to Sep 2025; ">3x" in CY2025; **3x in the 12 months to Jun 2026** [D]. "10x'd ARR to double-digit millions in 18 months" (undated job post) [D]. **Analyst estimate: $25–60M ARR** ([Wellfound](https://wellfound.com/jobs/4824265-founding-account-executive)) | 7x in 2023 to "double-digit millions" ARR (Jan 2024) [D]; **13x revenue in the two years to Jan 2025** [D]; 689% two-year CAGR. **No figure since.** Similarweb band $15–25M [E]. **Analyst estimate: $40–80M ARR including Vendr** ([TechCrunch 2024](https://techcrunch.com/2024/01/17/vertice-raises-25m-for-ai-based-tools-to-help-companies-tackle-software-spend/)) |
| **Growth rankings** | Startups 100 2026: **#1**. Sifted UK&I 2026: **#8** (single, garbled PDF). Tech Nation Future Fifty ([Startups.co.uk](https://startups.co.uk/news/omnea-wins-startups-100/); [Sifted PDF](https://www.datocms-assets.com/60124/1774006698-sifted-100-uk-ireland-2026.pdf)) | Sifted UK&I 2025: **#1**. Sifted UK&I 2026: **#47**, which Vertice attributes to its larger base ([Sifted](https://sifted.eu/articles/spend-platform-vertice-tops-sifteds-second-uk-and-ireland-leaderboard); [Vertice blog](https://www.vertice.one/blog/vertice-named-in-sifted-100-uk-ireland-2026)) |
| **Customers** | Count undisclosed. Spotify, PayPal, Adyen, Wise, Monzo, Albertsons, MongoDB, Adecco, Just Eat, Riot Games, T. Rowe Price, Unity, Entrust. ">99% retention" (recruiting post) [D] | **"Over 1,000"** including Vendr [D]. ARM, Brex, Duolingo, Twilio, Santander, ASML, Euronext, Capita ([Tech.eu](https://tech.eu/2026/06/01/vertice-acquires-vendr-to-build-ai-powered-procurement-intelligence-platform/)) |
| **G2** | **4.7–4.8 from 60–72 reviews.** Leader in Procurement Orchestration; #1 for Results in SRM (Spring 2026) ([G2](https://www.g2.com/products/omnea-omnea/reviews)) | **4.6 from ~259–278 reviews.** #1 in G2's Procurement Orchestration category ranking, with Omnea #3 ([G2](https://www.g2.com/categories/procurement)) |
| **Analyst recognition** | Named in IDC MarketScape 2026 (placement not public). Added to Spend Matters SolutionMap, Intake & Orchestration (Fall 2025). Gartner Peer Insights 5.0 (7 ratings) ([IDC](https://my.idc.com/getdoc.jsp?containerId=US54663526); [Hackett/Spend Matters](https://www.thehackettgroup.com/spend-matters-releases-fall-2025-solutionmap-rankings/)) | **Leader**, IDC MarketScape AI-Enabled Spend Orchestration 2026. Forrester SVM Landscape Q1 2026. Gartner Peer Insights 4.4 (5 ratings) ([PR Newswire](https://www.prnewswire.com/news-releases/vertice-named-a-leader-in-idc-marketscape-worldwide-ai-enabled-spend-orchestration-2026-vendor-assessment-302836810.html)) |
| **Latest news** | Agentic Operating System launch (28 Sep 2026). European GM hiring (20 Oct). No news found for 15 Oct–9 Nov ([Omnea](https://www.omnea.co/press-release/omnea-launches-the-agentic-operating-system-for-procurement)) | **Procure-to-Pay launch** (21–22 Oct 2026). **EcoVadis partnership**, as EcoVadis's first "AI procurement orchestration partner" (27 Oct) ([CPOstrategy](https://cpostrategy.media/blog/2026/10/21/vertice-announces-launch-of-p2p/); [ESG Today](https://www.esgtoday.com/ecovadis-vertice-partner-to-integrate-esg-ratings-into-procurement-process/)) |

The table tells three stories. The first is **capital efficiency**: if both companies sit somewhere in the $25–80M ARR band, Omnea got there with about 25% less capital, an inference that rests on undisclosed ARR. The second is **leadership**. Omnea's bench is a tight Tessian alumni group, with CFO/COO Sabrina Castiglione and CCO Abs Sapru (Tessian's employee #2), reinforced by US GM Arie Barendrecht (founder of WiredScore) and a "CPO in Residence", Michael van Keulen, hired in August 2026 for practitioner credibility ([GlobeNewswire](https://www.globenewswire.com/news-release/2026/08/04/3338077/0/en/michael-van-keulen-joins-omnea-as-cpo-in-residence.html)). Vertice's leadership centres on two founders who have already sold twice to strategic buyers, the strongest single predictor of an M&A exit in either profile. The third is **culture and transparency**. No layoffs, lawsuits or departures were found at either company; Omnea's Glassdoor data could not be retrieved, while Vertice's reviews describe a "revolving door" in sales ([Glassdoor](https://www.glassdoor.co.uk/Reviews/Vertice-people-Reviews-EI_IE7573167.0,7_KH8,14.htm)).

## Vertice sells outcomes, Omnea sells the operating system

### Capability matrix: heavy overlap, different centres of gravity

| Capability | Omnea | Vertice | Edge |
|---|---|---|---|
| Intake (forms, conversational, Slack/Teams) | Yes, with auto-routing and approvals in chat ([Omnea integrations](https://www.omnea.co/products/integrations-library)) | Yes: dynamic and conversational intake, Slack/Teams | Even |
| No-code workflow and approvals | Yes; G2 reviewers praise how easy configuration is ([G2](https://www.g2.com/products/omnea-omnea/reviews)) | Yes, drag-and-drop builder | Omnea (UX) |
| Sourcing / RFx | Omnea Sourcing; above-market quotes can trigger sourcing events | RFI/RFP/RFQ; supplier discovery across 32k vendors | Even |
| Supplier onboarding, portal, SRM | **Core strength.** Series B funds went to AI SRM; G2 #1 for Results in SRM | Vendor-management module; less emphasis on SRM | **Omnea** |
| Third-party risk (TPRM) | Embedded in onboarding with AI tiering. Vertice itself calls Omnea a strong TPRM "point solution" ([Vertice blog](https://www.vertice.one/blog/best-vendor-management-software)) | Native, continuously refreshed scores, now with **EcoVadis ESG ratings** | Even |
| Contracting / CLM | Contracting module; Document Review Agent checks clauses against the legal playbook; Ironclad and Coupa CLM integrations ([Omnea](https://www.omnea.co/products/contracting)) | Contract repository, AI extraction, Ironclad integration | Omnea |
| Renewals | Renewal agents; usage, sentiment and price intelligence before renewal | Renewal intake with usage, benchmarks, alternatives, and expert or Ana negotiation | **Vertice** |
| Price benchmarking | **Partner-sourced** from Tropic ("100,000+ live negotiations"), Jun 2026 | **Owned**: $75B+ spend coverage, 32k vendors, 250k contracts, 2M+ price points ([PR Newswire](https://www.prnewswire.com/news-releases/vertice-acquires-vendr-to-create-the-worlds-largest-procurement-intelligence-dataset-and-lead-autonomous-ai-negotiation-302786407.html)) | **Vertice** |
| Negotiation execution | Agents prepare context; humans or Tropic analysts negotiate | Expert buyers plus **Ana**: 4,000+ negotiations, 18% average savings [D] ([Procurement Magazine](https://procurementmag.com/news/vertice-launches-ana-ai-negotiation-agent-for-software)) | **Vertice** |
| Savings guarantee | None | "20%+" contractually guaranteed [D] | **Vertice** |
| PO, P2P, invoices, payments | PO automation syncing to Coupa, NetSuite, SAP and Dynamics. **No invoice or payment processing** ([Pivot](https://www.pivotapp.ai/blog/top-5-omnea-alternatives-to-consider-in-2026)) | **P2P launched Oct 2026**: invoices, matching, spend controls, payments | **Vertice** (new) |
| SaaS usage and cloud cost | Usage feeds renewals only | Usage analytics, shadow IT, cloud cost optimisation | **Vertice** |
| AI agents | aOS agent roster, Context Engine, configurable auto-approve or auto-reject with an audit log | "60+ agents / 70+ tasks", plus Ana | Even |
| Open AI access (MCP) | **MCP server** (Apr 2026) for Claude, ChatGPT, Copilot, Cohere and Cursor ([Omnea](https://www.omnea.co/resource/omnea-launches-industry-first-mcp)) | None found | **Omnea** |
| Analyst-style critiques | "Functional depth outside intake and onboarding still developing"; reporting and integrations are weak spots in G2 reviews | Self-reported savings metrics are unaudited | — |

### Business model, buyer, pricing and go-to-market

The deepest difference is what each company is paid for.

**Vertice: a software-plus-service hybrid.** Its product runs from intake to pay. Expert buyers negotiate for the customer, and a **contractual savings guarantee** sits on top ("money back if we don't meet it"). Since the Vendr deal it has also owned the largest negotiated-price dataset in the category, which feeds **Ana**, its autonomous negotiation agent. The pitch is to a **CFO who wants measurable dollars back**: 20%+ savings, 7x ROI and a 90-day payback (company claims). Its stated best fit is "$500K+ SaaS spend". About 84% of its G2 reviewers are mid-market ([G2](https://www.g2.com/compare/productiv-vs-vertice)).

**Omnea: software-first orchestration.** It is now branded the **Agentic Operating System (aOS)**: one governed system of record for intake, sourcing, contracting, TPRM and supplier management. Third-party AI models act inside the customer's own policies ([Omnea](https://www.omnea.co/press-release/omnea-launches-the-agentic-operating-system-for-procurement)). It sells to **CPOs and procurement operations teams** in enterprises with a formal procurement function. Its published outcomes are about efficiency and compliance, not dollars saved: Reach plc cut maverick spend from **30% to 5%** ([Omnea: Reach](https://www.omnea.co/customer-stories/reach)), and VEED saved **1,695 hours** in under a year ([Omnea: VEED](https://www.omnea.co/customer-stories/veed)).

**Pricing.** Neither company publishes prices. The only hard Omnea price point is an **AWS Marketplace listing at $400,000 ACV** for a platform contract ([AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-bgbilkupbr67u)). That is enterprise-sized and well above typical SaaS-management deals. Vertice prices by quote, with the guarantee bundled in. One irony: the Vendr marketplace, now owned by Vertice, lists Omnea's "Enterprise License" and "Intelligent Intake" products ([Vendr](https://www.vendr.com/marketplace/omnea)). Vertice's dataset may therefore hold price points on its rival's own deals. That is an inference, since no figures surfaced.

**Go-to-market.** Omnea says it grows mainly through cold outreach and referrals ([Next Play](https://nextplayso.substack.com/p/should-you-join-omnea)). A podcast summary claims it wins **86% of competitive deals**, which is unverified ([Raising Europe](https://raisingeurope.substack.com/p/he-raised-75m-to-fix-procurement-58f)). In 2026 it is building out sales in two places: **New York**, where the team grew 250% in H1 2026 alongside US logo wins at PayPal, T. Rowe Price, Riot Games and Unity, and **continental Europe**, where country-GM roles are open for DACH, France, the Nordics and Israel. Vertice's go-to-market is more promotional. It runs G2 review campaigns, comparison pages against every rival, and a sales culture that is heavy on BDRs. Since June 2026 it has also had Vendr's US customer base.

### What each says about the other

Vertice attacks Omnea directly; Omnea does not name Vertice. Vertice's comparison page says Omnea is "focused on structuring procurement through intake and approval governance", has "a strong presence in the UK, with a smaller international footprint", and "does not offer a savings guarantee or offer direct involvement in vendor negotiations". Its summary line: "Where Omnea helps you manage how procurement runs, Vertice is built to manage both the process and the results" ([Vertice vs Omnea](https://www.vertice.one/comparison/vertice-vs-omnea)). The earlier scrape of that page's table also credits Omnea with **"no benchmarking"** and calls it **"UK-domestic"**. Both claims are now **stale**: Omnea added Tropic benchmarks in June 2026, and its New York team and US logos contradict the "UK-domestic" label.

Omnea's competitive content aims up and sideways, at **Zip** and **Coupa**. Its "Zip Alternatives" post cites G2 Fall 2026 scores in which Omnea beats Zip on ease of use (93% vs 90%), risk assessment (96% vs 72%) and time to ROI (2 vs 8 months) ([Omnea blog](https://www.omnea.co/blog/zip-alternatives)), and its "Coupa Alternatives" list leaves Vertice out ([Omnea blog](https://www.omnea.co/blog/coupa-alternatives)).

Omnea's real answer to Vertice is the **Tropic partnership** (2 June 2026). When a quote arrives, Tropic's benchmarks are checked against it. Prices above the 75th percentile are routed for review or turned into a sourcing event, and Tropic analysts handle complex cases ([GlobeNewswire](https://www.globenewswire.com/news-release/2026/06/02/3305260/0/en/omnea-tropic-partner-to-bring-ai-powered-price-intelligence-to-every-saas-purchase.html)). The alliance is "enemy of my enemy": it pairs the main orchestration challenger with Vertice's last scaled SaaS-buying rival. It neutralises Vertice's "no benchmarks" attack line without building a dataset. Tropic manages over $23B of spend, against Vertice's claimed $75B+ coverage ([Tropic](https://www.tropicapp.io/newsroom/tropic-grows-bookings-79-yoy-saves-customers-33m-in-h1-2026-and-deepens-its-reach-inside-claude-and-chatgpt)).

**Where they collide, and where they don't.** They fight **head-to-head** for mid-to-large tech, fintech and digital-native companies in the UK and Europe, and increasingly the US. These buyers run an intake-to-procure evaluation in which SaaS renewals are a big share of spend. Omnea's early logos (Wise, Monzo, Spotify) are exactly Vertice's ICP, and its new European GMs take that fight into Vertice's continental markets.

They **do not** meet in two places. The first is **Vertice's mid-market finance teams** that have no procurement staff and want a managed negotiation service or cloud-cost savings. The second is **Omnea's large non-tech enterprises** (Albertsons, T. Rowe Price, Adecco), where the deal turns on supplier onboarding, TPRM and ERP governance, and where Omnea competes with Zip, Coupa, ORO and ServiceNow rather than with Vertice. Vertice's October P2P launch widens the gap on downstream finance. Omnea deliberately orchestrates into the ERP instead.

## Scorecard and odds model: a tie on exits, with Omnea ahead on trajectory

### A weighted scorecard puts Omnea at 7.1 versus 6.4

Each factor is scored from 1 to 10 by the analyst; 10 is best. Weights sum to 100. The weighted score is the sum of weight × score, divided by 100.

| Factor | Weight | Omnea | Vertice | Evidence behind the scores |
|---|---|---|---|---|
| Growth rate (recent, dated) | 15 | **9** | 5 | Omnea: >3x a year for three years and Sifted 2026 #8. Vertice: no disclosure since Jan 2025 and Sifted 2026 #47; its 2026 growth is mostly from Vendr |
| Scale / ARR estimate | 12 | 5 | **7** | Est. $25–60M vs $40–80M ARR; ~200 vs ~450 staff; customer count undisclosed vs 1,000+ |
| Capital raised and runway | 10 | **7** | 6 | $75M with the last round 14 months ago vs $101M, 22 months ago, plus an acquisition to digest |
| Valuation-to-ARR hurdle | 10 | **8** | 4 | ~$250M estimated vs ~$500M reported (see the hurdle check below) |
| Investor quality | 8 | **9** | 7 | Insight, Khosla, Accel and Prosus vs Lakestar, Bessemer and 83North. Both strong; Omnea's syndicate is better able to lead US growth rounds |
| Founder track record | 8 | 6 | **9** | First-time founders from the Tessian exit vs two founder exits to strategic buyers |
| Product breadth / differentiation | 12 | 7 | **8** | aOS, SRM, MCP vs a full suite plus P2P, an owned dataset, negotiation and Ana. Vertice's services may dilute margins |
| Market position / analyst recognition | 8 | 6 | **8** | G2 Leader and #3; IDC placement unknown vs IDC Leader, G2 #1 and Forrester |
| Customer quality | 9 | **8** | 7 | PayPal, Adyen, T. Rowe and Albertsons vs ARM, ASML, Twilio and Santander, with an 84% mid-market G2 skew |
| Exposure to Zip/Ramp/Coupa (10 = least) | 8 | **5** | 4 | Omnea sits in Zip's core but is less exposed to Ramp. Vertice faces Ramp's free benchmarks and briefings ([PR Newswire](https://www.prnewswire.com/news-releases/ramp-launches-fleet-of-ai-agents-across-its-procurement-platform-302756657.html)) and Tropic's free hub |
| **Weighted score** | **100** | **7.09** | **6.42** | |

The result depends on the weights, and the direction of that dependence is informative:

| Weight set | Omnea | Vertice |
|---|---|---|
| Equal weights | 7.00 | 6.50 |
| "Momentum" (growth and hurdle weights doubled) | 7.39 | 6.06 |
| "Durability" (scale, founders and analysts doubled; growth halved) | 6.62 | **6.84** |

An investor who prizes current scale, founder pedigree and analyst validation picks Vertice. One who prizes trajectory and entry price picks Omnea.

### The probability model: same method, same prior, company-specific multipliers

The method is unchanged from the October 2026 Vertice model. It starts from **ten-year analyst priors** for a generic Series B/C SaaS company (IPO 4.5%, good M&A 20%, PE 7.5%, below-preference M&A 20%, shutdown 20%) and converts them to five years by assuming 33% of IPOs and 60% of other events happen by year 5. It then splits the result into seven buckets whose thresholds are relative to each company's *own* last valuation V: **A** IPO; **B** strategic sale ≥ V; **C1** sale at ½V–V; **C2** preference-protected sale below ½V; **D** PE buyout; **E** still private; **F** shutdown or fire sale. Finally it multiplies each bucket by the adjustment factors and **renormalises to 100%**.

The generic prior is A 1.5%, B 6.0%, C1 6.0%, C2 6.0%, D 4.5%, E 58.0% and F 18.0%, so a **generic successful exit (A + B + C1 + D) is 18%**. The priors are synthesised from Carta's cohort data and are not a published table. For example, Carta's 2018 cohort had 15 IPOs and 143 acquisitions among 4,369 start-ups ([Carta](https://carta.com/data/linkedin-2018-startup-cohort-outcomes-2025/)).

**Vertice: the October model plus two update factors.** Factors 1–8 are carried over unchanged. On their own they reproduce the October result of 26.7% success and 11.3% at or above $500M. Two new factors capture the new evidence. The first is **Sifted's 2026 UK&I list**, published in March 2026 but absent from the October model, on which Vertice fell from **#1 to #47**; its 2023–25 two-year CAGR therefore ran far below 2025's 689%, which partly offsets the growth factor. The second is **the P2P launch and the EcoVadis partnership**, which broaden the suite and strengthen enterprise and ESG credibility but also push Vertice further into Coupa's and Ramp's accounts-payable territory, so the uplift is small. The Omnea–Tropic alliance is **not** added as a separate factor. Factor 5 already priced in free benchmark tiers and rivals' price data.

| # | Vertice factor | A | B | C1/C2 | D | E | F |
|---|---|---|---|---|---|---|---|
| 1–8 | October 2026 model (founders, growth, Vendr, capital, competition, multiples, Europe, M&A) | 0.30 | 1.43 | 2.23 | 1.32 | 0.85 | 0.85 |
| 9 | Sifted 2026 #47: growth deceleration signal | 0.85 | 0.9 | | | | 1.1 |
| 10 | P2P launch + EcoVadis partnership (Oct 2026) | | 1.05 | 1.05 | | | 0.95 |
| | **Combined (base)** | **0.257** | **1.352** | **2.342** | **1.32** | **0.85** | **0.888** |

**Omnea: the same framework scored on its own evidence.**

| # | Omnea factor and evidence | A | B | C1/C2 | D | E | F |
|---|---|---|---|---|---|---|---|
| 1 | Founders were senior operators at the Tessian exit but are first-time founders | | 1.1 | 1.1 | | | 0.9 |
| 2 | **Growth**: >3x a year for three years, 3x to Jun 2026, Sifted 2026 #8 (self-reported) | 1.8 | 1.5 | | | | 0.6 |
| 3 | Enterprise orchestration position (US logos, aOS, SRM/TPRM) but **no owned data**; depends on Tropic | | 1.2 | 1.1 | | | 1.0 |
| 4 | Capital: ~$75M; B round 14 months old; Insight and Khosla able to lead a C; heavy hiring burn | 0.85 | | | | | 1.0 |
| 5 | Pressure from Zip, Coupa–Tonkean and ORO; less from Ramp | 0.6 | 0.8 | | | | 1.2 |
| 6 | 2026 multiple compression, milder for a 3x-growth AI-native company | 0.7 | 0.85 | 1.2 | 1.2 | | |
| 7 | UK/Europe exit environment, partly offset by the US build-out | 0.8 | 0.9 | | | | |
| 8 | Active category M&A (17+ deals since Jan 2025) | | 1.2 | 1.3 | 1.1 | 0.85 | |
| 9 | Hyper-scaling execution risk: ~8x staff in ~20 months; US plus four European GM launches | | 0.95 | | | | 1.1 |
| | **Combined (base)** | **0.514** | **1.381** | **1.888** | **1.32** | **0.85** | **0.713** |

**Results.** Each raw figure is the generic prior × the combined multiplier. Raw totals are 107.85 for Vertice and 99.79 for Omnea; each column is renormalised to 100.

| Outcome by Nov 2031 | Generic | Vertice raw | **Vertice base** (low / high) | Omnea raw | **Omnea base** (low / high) |
|---|---|---|---|---|---|
| A. IPO | 1.5% | 0.38 | **0.4%** (0.1 / 1.3) | 0.76 | **0.8%** (0.2 / 2.3) |
| B. Strategic sale ≥ last mark | 6.0% | 8.11 | **7.5%** (2.3 / 20.3) | 8.29 | **8.3%** (2.0 / 20.3) |
| C1. Sale at ½–1x last mark | 6.0% | 14.05 | **13.0%** (9.2 / 11.8) | 11.33 | **11.3%** (8.3 / 10.8) |
| C2. Preference-protected sale | 6.0% | 14.05 | **13.0%** (9.2 / 11.8) | 11.33 | **11.3%** (8.3 / 10.8) |
| D. PE buyout | 4.5% | 5.94 | **5.5%** (4.8 / 5.0) | 5.94 | **6.0%** (5.2 / 5.2) |
| E. Still private | 58.0% | 49.31 | **45.7%** (42.2 / 42.4) | 49.31 | **49.4%** (45.4 / 44.4) |
| F. Shutdown / fire sale | 18.0% | 15.99 | **14.8%** (32.2 / 7.5) | 12.83 | **12.9%** (30.8 / 6.1) |
| **Successful exit (A + B + C1 + D)** | 18% | | **26%** (16 / 38) | | **26%** (16 / 39) |
| **At or above own last mark (A + B + ½D)** | 10% | | **11%** (5 / 24) | | **12%** (5 / 25) |
| **≥ $500M exit (common yardstick)** | — | | **11%** (5 / 24) | | **7%** (3 / 16) |
| Any liquidity event | 42% | | 54% | | 51% |

For Vertice, the ≥$500M line equals A + B + ½D, since its mark is ~$500M. For Omnea it is A + 0.6×B + 0.25×D. That assumes 60% of its ≥$250M strategic sales and 25% of its PE buyouts clear $500M by 2031; varying the assumption gives 5–10%.

The update leaves Vertice's base case essentially where it was: **26% success (October: 27%)** and **11% at or above $500M (unchanged)**. Fire-sale risk edges up from 14.4% to 14.8%, and the low case falls from 18% to 16%.

Omnea lands on the **same 26% successful-exit probability** by a different route. Growth is its biggest positive, lowering fire-sale risk to 13% and doubling the IPO tail; a weaker founder history and the lack of an owned data asset mean it gains less than Vertice from strategic M&A. Both low cases show the same failure mode. Fire sales (31–32%) outnumber successful exits (16%) once growth stalls and Zip, Coupa and Ramp squeeze, because neither company has the capital to outlast those platforms.

### Valuation hurdle: Omnea can grow into its mark in about a year; Vertice needs two to three

Both ARR inputs are **analyst estimates**. Omnea's **$25–60M** compounds the "double-digit millions" recruiting claim at ~3x a year and is cross-checked against roughly $150–250K revenue per employee at ~200 staff. Vertice's **$40–80M**, combined with Vendr, is the range used in the October model. The multiples are 2Q26 private-SaaS medians and control-deal benchmarks ([SEG](https://softwareequity.com/research/quarterly-saas-report)).

| Estimated ARR | 3.2x (public median) | 4.0x (private M&A median) | 6.2x (private avg.) | 8.5x (Coupa NTM) | 10x (Jaggaer/Coupa) |
|---|---|---|---|---|---|
| Omnea $25M | $80M | $100M | $155M | $212M | $250M |
| Omnea $40M / Vertice $40M | $128M | $160M | $248M | $340M | $400M |
| Omnea $60M / Vertice $60M | $192M | $240M | $372M | $510M | $600M |
| Vertice $80M | $256M | $320M | $496M | $680M | $800M |
| **ARR needed: Omnea ~$250M (est.)** | $78M | **$62M** | $40M | $29M | $25M |
| **ARR needed: Vertice ~$500M (reported)** | $156M | **$125M** | $81M | $59M | $50M |

On these numbers, both companies' marks look *rich* today at median multiples. Omnea's estimated mark implies about 6x the midpoint ARR estimate, and Vertice's about 8x. The time needed to close the gap is very different. From $40M, Omnea reaches the $62M it needs at 4x in **0.6 years at 2x growth** and 1.1 years at 1.5x. From $60M, Vertice needs **2.2 years at 40% growth** and 2.8 years at 30%.

That gap is the main reason Omnea's at-or-above-mark probability (12%) edges past Vertice's (11%), even though Omnea's chance of a $500M+ exit is lower. It also means Omnea can raise a Series C at a step-up in 2027, while Vertice's next round risks being flat.

### Head-to-head: Omnea is about a 58:42 favourite to lead the pair

The head-to-head figure is a composite of three reproducible measures, averaged with equal weight:

| Measure | Omnea share |
|---|---|
| Scorecard share, 7.09 / (7.09 + 6.42) | **52%** |
| Monte Carlo probability that Omnea's ARR exceeds Vertice's by end-2029 | **82%** |
| Relative likelihood of reaching a ≥$500M exit, 7.2 / (7.2 + 10.6) | **41%** |
| **Equal-weighted composite** | **58%** (Vertice 42%) |

The Monte Carlo runs 100,000 draws. Starting ARR is drawn uniformly from each company's estimated range. Omnea's 2027 growth is drawn from 1.6–2.6x and Vertice's from 1.2–1.6x, both decaying each year.

On a single illustrative path, Omnea at $40M with growth decelerating 2.0x → 1.6x → 1.4x draws level with Vertice at $60M growing ~30% during **2027**, and leads by **2028** ($128M vs $105M). The crossover probability is the most assumption-sensitive input. If Omnea's self-reported 3x growth proves overstated, the composite falls towards 50:50.

A wider caveat applies. "Leading the pair" is not the same as winning the category. Zip has raised $371M at a $2.2B valuation and has an estimated ~$190–280M ARR ([Business Wire](https://www.businesswire.com/news/home/20241021142811/en/Zip-Secures-$190-Million-in-Landmark-Series-D-Funding-Marking-the-Largest-Investment-in-Procurement-Technology-in-Over-Two-Decades)). Coupa has bought Tonkean ([Thoma Bravo](https://www.thomabravo.com/press-releases/coupa-acquires-tonkean-to-accelerate-agentic-intake-and-orchestration-for-global-trade)), and Ramp is valued at $60B ([PR Newswire](https://www.prnewswire.com/news-releases/ramp-reaches-60-billion-valuation-as-annualized-revenue-tops-2-billion-302909315.html)). Each of the three is individually more likely than either London company to own AI procurement orchestration in 2031.

## Strategy, acquirers and the scenarios that decide the race

### Strengths and weaknesses

| | Omnea | Vertice |
|---|---|---|
| **Strengths** | Fastest disclosed growth in the category. A tier-1 US growth syndicate. Large US enterprise logos (PayPal, T. Rowe Price, Albertsons). The best-rated UX on G2. SRM, TPRM and contracting depth. MCP and agent-native architecture. A low valuation bar. No negative signals found | An **owned** benchmark dataset roughly 3x Tropic's. Negotiation services and Ana tie revenue to dollars saved. 1,000+ customers. IDC Leader and G2 #1. Founders with two strategic exits. The broadest suite after P2P. A US base via Vendr |
| **Weaknesses** | No owned price data (it rents Tropic's). No negotiation or payments. Thin formal analyst validation (IDC placement unknown and unannounced). All growth figures unaudited. Hiring ~8x in ~20 months across five or more geographies at once | Growth undisclosed since Jan 2025 and the Sifted fall to #47. A ~$500M mark needs ~$125M ARR. 22 months since its last round, with a shrunken Vendr to integrate. Services may weigh on margins. Sales-team churn on Glassdoor. Its benchmark moat is being commoditised by free tiers |

### Strategic trajectories are converging from opposite ends

**Vertice: data, outcomes and consolidation.** It bought Vendr for its dataset and immediately reused that data in its P2P launch messaging ("$75B of spend data across 32,000 vendors") ([Procurement Magazine](https://procurementmag.com/news/vertice-launches-procure-to-pay-for-finance-and-procurement)). It has added EcoVadis ESG scoring to sourcing. The direction is a full intake-to-pay suite differentiated by price intelligence and autonomous negotiation, a "Coupa-lite with a data moat". The risk is that it fights Coupa, Zip and Ramp on breadth while its data edge erodes. Tropic's Intelligence Hub is free, and Ramp gives away renewal briefings.

**Omnea: software-first, US enterprise, AI agents.** It moved from intake (2024) to SRM (2025) to the aOS (September 2026). It opened data access to Claude, ChatGPT and Copilot via MCP, and it rents rather than builds the price layer. Its 2026 budget goes to sales: New York, plus country GMs for Europe. The direction is the "European Zip", a governed system of record for supplier decisions where agents do the work. The risk is that Zip, Coupa–Tonkean and the joint SAP–ORO offering make orchestration a commodity before Omnea reaches scale.

### Likely acquirers

| Rank | For Vertice | For Omnea |
|---|---|---|
| 1 | **Coupa (Thoma Bravo)**: buys data and negotiation to sit beside Tonkean intake; four AI deals in 12 months | **ServiceNow**: Gartner lists its S&PO product as Omnea's top alternative; it would add supplier-lifecycle orchestration to its workflow platform |
| 2 | **Ramp**: the deepest negotiated-price dataset plus enterprise services; $60B equity as currency | **Workday**: after Scout RFP and Evisort, intake and SRM are the next gap; ~$2.8B FCF |
| 3 | **Workday** or **ServiceNow**: SaaS spend plus IT asset management | **SAP**: Omnea already syncs with S/4HANA, but the ORO tie-up lowers the odds |
| 4 | **SAP**: modernises Ariba with pricing data | **Coupa**: two-way Coupa integration, but Tonkean overlaps |
| 5 | **PE buyout** (Thoma Bravo, Vista) at 4–6x | **Zip** or **Ramp**: either consolidating a challenger, or Ramp moving upmarket. Insight-style growth buyout as the PE route |

### Scenarios

**Vertice wins if** CFOs keep prioritising hard-dollar savings through a cost-cutting 2027, and Ana turns negotiation into a software-margin product. In that world a platform pays a strategic premium for the dataset. That is the 8–10x control-deal path Coupa and Jaggaer set, which would clear $500M on $60M of ARR.

**Omnea wins if** agents and free benchmark tiers commoditise price data and negotiation. Value then shifts to the system of record that governs supplier decisions. In that world Omnea's 3x growth continues into 2027, a Series C prices it at $750M–1B, and its European GMs take Vertice's tech and fintech accounts.

**Both lose if** Zip, Coupa, Ramp or SAP–ORO bundle orchestration "good enough" into platforms customers already own. The model's low cases (fire sale at 31–32%) describe that world.

### Key risks

| Company | Key risks |
|---|---|
| **Omnea** | Its partner dependency: if Tropic is acquired by a rival, Price Intelligence goes with it. Unaudited growth claims. Execution strain from simultaneous multi-country launches |
| **Vertice** | A flat or down Series D. Vendr attrition. Ramp moving into enterprise procurement |

### Leading indicators to watch (next 12–18 months)

| Indicator | Bullish for Omnea | Bullish for Vertice |
|---|---|---|
| Funding | Series C in 2027 at ≥$750M led by Insight or Khosla | Series D or growth debt at ≥$500M, with disclosed ARR |
| Companies House | FY2025 accounts showing turnover, if Omnea exceeds small-company thresholds | Vertice Group FY2025 accounts (due 31 Dec 2026) showing ≥ ~$30M turnover ([Companies House](https://find-and-update.company-information.service.gov.uk/company/13771845)) |
| Data layer | Tropic deal made exclusive, or Omnea acquires Tropic | Vertice buys Tropic, or licenses benchmarks to a suite |
| Analysts | IDC placement disclosed as Leader; Gartner MQ entry | Gartner MQ entry; independent audit of Ana's savings |
| Head-to-head | European GM wins at Vertice-type tech and fintech logos | P2P wins displacing Omnea's ERP-orchestration pitch |
| Reviews | G2 review count rising past ~150 while keeping 4.7+ | G2 ratings holding at 4.6 as P2P scales |
| Platforms | Zip and Coupa stall in the mid-market | Ramp stays SMB/mid-market in procurement |

### Merge, or one acquires the other?

A combination is strategically tidy. Omnea's workflow, SRM and agent layer would sit on Vertice's dataset, negotiation team and P2P, and together they would form the most complete European challenger to Zip. **It is still unlikely: about 5% by 2031 (analyst judgement).** The price gap is the first obstacle: Vertice's stock is marked at ~$500M against estimated ARR that may soon trail Omnea's, and Omnea's investors would not sell at a discount to their momentum. Currency is the second, since Omnea cannot fund the purchase of a company twice its size. The third is people: two founder teams with distinct visions and overlapping London talent pools make a merger of equals fragile.

The **more natural deals** both involve Tropic, a scaled data asset with no new capital since 2022 and a new CEO since August 2026 ([GlobeNewswire](https://www.globenewswire.com/news-release/2026/08/13/3344732/0/en/tropic-names-co-founder-justin-etkin-ceo.html)). Omnea absorbing Tropic would turn a rented data layer into an owned one; Vertice buying Tropic would complete its consolidation of SaaS buying and cut off Omnea's data supply. Whichever company moves on Tropic first changes this analysis more than any other single event.

## Conclusion

The two companies are betting on opposite sources of durable value. Vertice is betting that **price data and negotiated outcomes** are the scarce asset in procurement. Omnea is betting that **governed workflow, where agents act inside policy,** is scarce, and that price data can be rented. The 2026 evidence leans toward Omnea's thesis. Benchmarks are going free: Tropic's hub, Ramp's renewal briefings, and Omnea's own Tropic integration. Buyers meanwhile pay $400K-scale ACVs for systems of record.

Vertice still has the asset a strategic buyer can value most readily, and founders who know how to sell it. That is why the model ties the two on exit odds while favouring Omnea on trajectory.

The decisive variable is not product. It is **which company converts 2026 momentum into a 2027 priced round**. An Omnea Series C at a step-up, or a Vertice Series D that holds $500M, would each shift the head-to-head by more than any feature launch. Whoever secures the price-data layer, by owning Tropic or by making it irrelevant, will most likely be the London company still independent and growing in 2031.
