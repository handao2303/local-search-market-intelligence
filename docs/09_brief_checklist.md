# 09 · Brief checklist: every question in the manager's brief, and where it is answered

The brief had two tasks. This page checks each request in them against the evidence in this repository and the Tableau report. It was re-checked on 13 Dec 2026, after the second Keyword Planner run, and then tested against the client's real orders (last section).

Status: ✅ answered with data · ⚠️ answered with a stated limit · ❌ not answered.

## Task 1 · Tay Ninh and Long An

> Survey searches for wood furniture, packaging printing, corporate gift printing (caps, pens, menus, notebooks), advertising signboards, banner printing, backdrops… in Tay Ninh and Long An. What keywords do people search, what do these items cost, and which businesses do the results return most?

| # | Request | Status | Answer in one line | Where |
|---|---|:---:|---|---|
| 1.1 | Cover every product group: furniture, packaging, gifts (caps, pens, menus, notebooks), signboards, banners, backdrops | ✅ | 53 Keyword Planner keywords across 5 industries, including *in nón*, *in bút*, *in menu*, *in sổ tay*, *in banner*, *backdrop*, *bảng quảng cáo*, *in bao bì*, *nội thất* | [`demand_ranking.csv`](../tableau/demand_ranking.csv), dashboard 1 and 6 |
| 1.2 | What keywords people search, ranked | ✅ | 16 keywords share the top band (100–1K/month), 9 of them furniture, with *thùng carton* (not made by the client), *in ấn* and *nội thất long an* among them; Google gives no order inside a band. Gift items are 10–100 (*in nón*, *in sổ tay*, *in lịch tết*) or 0–10 (*in viết*, *in mũ*) | [05 · BQ1](05_findings_and_recommendations.md#bq1--what-do-people-search), dashboard 6 |
| 1.3 | The exact phrases local buyers type | ✅ | 147 Autocomplete phrases with place names (*in ấn tây ninh*, *bảng hiệu tân an*, *in ấn bến lức*) | [`local_search_phrases.csv`](../tableau/local_search_phrases.csv), dashboard 5 |
| 1.4 | Separate Tay Ninh from Long An | ⚠️ | Keyword Planner treats the merged province as one location since 2025; Trends, Autocomplete, Maps and Search are split by old province | [03 · Limitations](03_methodology.md#limitations), dashboard 2 |
| 1.5 | Prices of each item | ✅ ⚠️ | 60 price points with a source URL, one row per item in the brief. Local Tay Ninh prices exist for signboards, business cards, decals and furniture; caps, pens, notebooks, menus, banners and backdrops are priced from HCMC/Hanoi sellers because no local supplier publishes them. Only one Long An supplier publishes prices (Tài Quảng Cáo, Tân An: signage) | [05 · BQ2](05_findings_and_recommendations.md#bq2--what-are-the-prices), dashboard 7 |
| 1.6 | Which businesses the results return most | ✅ | Google Maps leaders per industry × area (In Thiên Minh, Quảng Cáo 168, Đồ Gỗ Hằng Thân…), Google Search page-1 domains (Facebook pages on every page, 1 ad in 28 pages) | [05 · BQ3](05_findings_and_recommendations.md#bq3--which-businesses-does-google-return), dashboards 3, 4, 5 |
| 1.7 | What to do with it | ✅ | Opportunity rule, 90-day plan, seasonal campaign calendar | [05 · DQ and plan](05_findings_and_recommendations.md#dq--where-to-compete-first-opportunity-matrix) |

## Task 2 · Cambodia, the border area next to Tay Ninh

> Survey search demand for packaging printing, corporate gifts (search the individual items), banner printing, signboards, decals… in the Cambodian area next to the Tay Ninh border. Name the specific areas so the search area is not too large and the results are not wrong. Find what people search, which needs are highest (ranked), the keywords, the prices, and any difficulties or obstacles.

| # | Request | Status | Answer in one line | Where |
|---|---|:---:|---|---|
| 2.1 | Name specific areas, not "Cambodia" | ✅ | 7 towns at Tay Ninh's border gates (Bavet, Svay Rieng, Chantrea, Trapeang Phlong, Memot, Suong, Kampong Cham); Maps searched within 10 km of each; Keyword Planner at province level (Svay Rieng, Tbong Khmum, Kampong Cham), with Cambodia and Tay Ninh as benchmarks | [08 · §1](08_phase2_cambodia_border.md#1-candidate-towns) |
| 2.2 | Search the individual gift items | ✅ | 24 extra keywords on 13 Dec 2026: caps, pens, notebooks, mugs, calendars, menus, backdrops, decals, umbrellas, tote bags, lanyards, in English and Vietnamese | [`keyword_planner_kh_items.csv`](../markets/cambodia_border/data/raw/keyword_planner_kh_items.csv) |
| 2.3 | What people search, and the keywords | ✅ | 60 keywords × 5 locations; Autocomplete probes in Khmer, English and Vietnamese (0 of 105 town + service probes return a suggestion); Trends by province | [08 · §2](08_phase2_cambodia_border.md#2-what-people-search-bq1-for-the-border), [`keyword_ranking_kh.csv`](../markets/cambodia_border/data/processed/keyword_ranking_kh.csv) |
| 2.4 | Which needs are highest, ranked | ✅ | Products ranked: printing and banners first (120–1,200/month across the 3 provinces), then gifts in general, signage, furniture, packaging, uniforms, backdrops (30–300); caps, notebooks, calendars 10–110; pens and menus 0–20 (the lead comes from Tbong Khmum; around Bavet every keyword is 10–100). Towns ranked separately: Bavet 95, Svay Rieng 61 | [08 · §2 and §5](08_phase2_cambodia_border.md#5-town-ranking), [`item_demand_kh.csv`](../markets/cambodia_border/data/processed/item_demand_kh.csv), dashboard 10 |
| 2.5 | Prices | ✅ ⚠️ | 47 Cambodian prices with a URL, compared with Tay Ninh prices landed in Cambodia: Tay Ninh is cheaper on 7 of 11 products (cartons left out: the client does not make them). All public Cambodian prices are in Phnom Penh; caps, pens, notebooks, calendars and menus are quote-only (O13) | [08 · §4](08_phase2_cambodia_border.md#4-what-it-costs-to-compete-bq2-for-the-border), dashboard 10 |
| 2.6 | Difficulties and obstacles | ✅ | 13 obstacles, each with a source: tax withholding, customs and e-Form D, Khmer/Chinese language, casino decline, quote-only gift pricing… with a mitigation for each | [08 · §6](08_phase2_cambodia_border.md#6-obstacles), [`obstacles.csv`](../markets/cambodia_border/data/raw/obstacles.csv) |
| 2.7 | Avoid wrong results from too wide an area | ✅ | Results kept only within 10 km of each town and only if the Maps category fits the industry; Vietnamese-language and Phnom Penh results are reported separately | [08 · §3 and §8](08_phase2_cambodia_border.md#8-method-notes-and-limitations) |

## Known gaps (not hidden, and how to close them)

| Gap | Why | Next step |
|---|---|---|
| Facebook, TikTok and Zalo search behaviour is not measured | No public search-volume source; this is where both markets buy | Phase 3: page and group audit, Meta Ad Library, TikTok Creative Center |
| Cambodian prices for caps, pens, notebooks, calendars, menus | Quote-only in Cambodia | Request 3 quotes from Phnom Penh and Bavet printers |
| 10% border cost in the landed price is an assumption | No broker quote yet | Quote from a Moc Bai customs broker |
| Keyword Planner shows ranges, not exact volumes | The Ads account has no spend | A small test campaign unlocks exact volumes |

## Checked against the client's real orders

The survey was checked against the client's own order book (Oct–Dec 2026) with [`tools/validate_with_orders.py`](../tools/validate_with_orders.py). The orders and the result stay internal and git-ignored; only the method and the public keywords it added are in this repo. The check asks four questions: does the survey cover what the client sells, does the industry with the most searches also bring the most revenue, do the client's selling prices fall inside the survey price ranges, and does the client's customer geography match the supply gap the survey measured.

It found two product lines the client sells that the first keyword list missed: **stamps (khắc dấu)** and **printed plastic cups**. They were searched on 13 Dec 2026 for Vietnam and Tay Ninh: [`keyword_planner_addon_2026-12-13.csv`](../data/raw/keyword_planner_addon_2026-12-13.csv). Both are small search markets in Tay Ninh (10–100 searches a month per keyword, *ly nhựa* 100–1K), so the industry ranking does not change.
