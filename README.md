<div align="center">

# Local Search Market Intelligence
### Tay Ninh & Long An, Vietnam

**Where should a regional print, signage and furniture business compete after its province doubled in size?**

An end-to-end business analysis: from a manager's three questions to a ranked, rule-based answer.<br/>
Public Google data only · one command to reproduce · ready to rerun for a new market.

[![pipeline](https://github.com/handao2303/local-search-market-intelligence/actions/workflows/ci.yml/badge.svg)](https://github.com/handao2303/local-search-market-intelligence/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-standard%20library%20only-brightgreen)
![Snapshot](https://img.shields.io/badge/data%20snapshot-12%20Dec%202026-lightgrey)

[The problem](#the-problem) · [The answer](#the-answer) · [The evidence](#the-evidence) · [Checked against real orders](#checked-against-real-orders) · [Dashboards](#dashboards) · [Phase 2](#phase-2--the-cambodian-border) · [How it was done](#how-it-was-done) · [BA artefacts](#ba-artefacts) · [Run it](#run-it)

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/headline-dark.svg">
  <img alt="9 of the 16 most-searched keywords are furniture terms; 64% of Google Maps results for corporate gifts in Long An are Ho Chi Minh City or Binh Duong suppliers; 1 ad across 28 Google result pages; top cost per click 55.5K VND" src="docs/img/headline-light.svg" width="100%">
</picture>

## The problem

In 2025 Vietnam merged the provinces of **Tay Ninh** and **Long An**. For a small business in Tay Ninh selling wood furniture, packaging, corporate gifts, printing and signage, the home market **doubled overnight**. Long An brings industrial zones and the corridor to Ho Chi Minh City, but management had **no data** on what buyers there search for, what they pay, or who already serves them. Budget decisions were being made from the questions that happened to arrive in the inbox.

| | The manager's questions | What it decides |
|---|---|---|
| **BQ1** | What do people search for, and when? | Which products to push, which words to use, when to launch |
| **BQ2** | What are the prices? | Whether quotes are competitive |
| **BQ3** | Which businesses does Google return? | Who to benchmark against, how hard each market is |
| **DQ** | **In which product × area should we compete first, and through which channel?** | **Where the next quarter's budget goes** |

## The answer

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/opportunity-dark.svg">
  <img alt="Scatter of 10 industry-area cells: corporate gifts in Long An is the only cell in the Enter-now quadrant (at least 60% of Maps results from HCMC or Binh Duong and demand at least the median); packaging in Long An has the same gap but lower demand; furniture and signage in Long An sit just below the gap threshold at 46% and 55%" src="docs/img/opportunity-light.svg" width="100%">
</picture>

| Priority | Where | Why |
|---|---|---|
| 🟦 **1 · Enter now** | **Corporate gifts · Long An** | 64% of Maps results are HCMC or Binh Duong suppliers; the most valuable clicks of the study (`in lịch tết` ≈ 55.5K VND/click) |
| 🟧 2 · Build presence | Packaging · Long An | Same 64% gap, smaller demand. Its only top-band keyword is `thùng carton`, which the client does not make: without it, packaging has at most 500 searches a month |
| ⬜ 3 · Differentiate, close to the line | **Furniture · Long An**, **Signage · Long An** | The largest demand (9 of the 16 most-searched keywords are furniture), with 46% and 55% of Maps results from HCMC or Binh Duong; Tay Ninh suppliers already take another 16% |
| ⬜ 3 · Differentiate | Furniture, signage, gifts · Tay Ninh | High demand, but already served locally |

> **Why "HCMC or Binh Duong" and not "out of province".** Tay Ninh and Long An merged in July 2025, so a Tay Ninh supplier in a Long An search is now in the same province, though 100+ km away. The gap counts only suppliers from Ho Chi Minh City and Binh Duong. Search demand cannot be split between the two old provinces (Google Ads treats them as one location), so the two areas differ only on the Maps axis.
>
> The public rule above uses market data only. In the client's internal edition, furniture and signage in Long An move up to priority 1, because they bring most of the client's revenue and their keywords are cheap.

> **How:** Google Maps profiles and district landing pages first, ads second, because paid competition is almost absent (1 ad across 28 result pages). Time each campaign to its peak. The full findings, price benchmarks and **90-day plan with KPIs** are in [docs/05_findings_and_recommendations.md](docs/05_findings_and_recommendations.md).

## The evidence

### BQ1 · Demand is concentrated in furniture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/demand-dark.svg">
  <img alt="Bar chart: of the 16 keywords searched 100 to 1,000 times a month, 9 are furniture, 3 signage, 2 corporate gifts, 1 packaging, 1 general printing" src="docs/img/demand-light.svg" width="100%">
</picture>

Buyers also type the **district**, not only the province: `in ấn bến lức`, `bảng hiệu tân an`, `in ấn đức hòa`. Pages and Maps profiles must name the districts.

### BQ1 · Each industry has its own season

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/seasonality-dark.svg">
  <img alt="Small multiples of monthly search interest indexed to each industry's average: furniture peaks in October, signage in December, packaging and general printing in November" src="docs/img/seasonality-light.svg" width="100%">
</picture>

Campaign calendar: **Aug** packaging · **Sep** furniture and Tết gifts · **Oct** signage · **Feb** furniture and signage.

### BQ3 · Long An buyers are sent to Ho Chi Minh City suppliers

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/supply-gap-dark.svg">
  <img alt="Grouped bars: share of organic Google Maps results that are Ho Chi Minh City or Binh Duong suppliers. Long An: corporate gifts 64%, packaging 64%, signage 55%, furniture 46%, general printing 15%. Tay Ninh: 7%, 54%, 10%, 4%, 3%" src="docs/img/supply-gap-light.svg" width="100%">
</picture>

When Google cannot find enough relevant local businesses, it fills the list with Ho Chi Minh City suppliers. In Long An this happens for 4 of the 5 industries (46–64% of results). In Tay Ninh the gap is of a different kind: 65% of corporate-gift results are shops that do not make gifts. Most Maps leaders have **fewer than 40 reviews**, so the bar for entering is low.

### BQ2 · Prices

60 published price points, each with a source URL ([tableau/price_reference_local.csv](tableau/price_reference_local.csv)). Examples:
- Hiflex signboards cost 250–350K VND/m² locally, against 550–750K from Ho Chi Minh City sellers targeting Long An.
- Aluminium signboards with raised letters cost 1.0–3.5M VND/m².

**Only one Long An supplier found online publishes prices** (Tài Quảng Cáo, Tân An: signage), so a clear price list is still a differentiator.

## Checked against real orders

A survey is only useful if it describes the market the business actually sells into. So the findings were checked against the client's own order book (every order from Oct to Dec 2026, aggregated, no customer data) with [`tools/validate_with_orders.py`](tools/validate_with_orders.py). The figures stay internal; the method and its verdicts are public.

| Check | Verdict |
|---|---|
| The order export is complete | ✅ order count and closed revenue match the order system's own statistics page |
| Search demand points to revenue | ✅ consistent: furniture, the most searched industry, is also the client's largest revenue line |
| The survey's prices are real | ✅ 4 of 5 products the client sold (wardrobe, light box, raised-letter board, menu book) are priced inside the survey range; laminated menu sheets sit below it, a low-end product no competitor publishes |
| The Long An gap is real | ⏳ not testable yet: the client has never marketed in Long An, so its few Long An orders say nothing about local supply |
| The survey covers what the client sells | ⚠️ stamps and printed plastic cups were missing; 20 keywords were added on 13 Dec 2026 ([`keyword_planner_addon_2026-12-13.csv`](data/raw/keyword_planner_addon_2026-12-13.csv)) and do not change the ranking |
| Orders follow the search season | ⚠️ furniture orders peak one month after the October search peak; three months of orders are a signal, not proof |
| Searched but not yet sold | 💡 `quà tặng doanh nghiệp` is in the top search band, and corporate gifts are not yet a client product line: the largest cross-sell opportunity |

The full check is page 11 of the Tableau workbook and an internal report; both stay private ([details](docs/09_brief_checklist.md#checked-against-the-clients-real-orders)).

## Dashboards

The same data, published as a Tableau workbook (8 public pages for phase 1, plus page 10 for the Cambodian border) (snapshot 12 Dec 2026). Click any page for the full-size image.

| | |
|:---:|:---:|
| [<img src="docs/img/dashboards/0_executive_summary.png" alt="Executive summary" width="100%">](docs/img/dashboards/0_executive_summary.png)<br/>**0 · Executive summary** | [<img src="docs/img/dashboards/1_search_demand.png" alt="Search demand" width="100%">](docs/img/dashboards/1_search_demand.png)<br/>**1 · Search demand** — local vs national volume per keyword |
| [<img src="docs/img/dashboards/2_trends_regions.png" alt="Trends and regions" width="100%">](docs/img/dashboards/2_trends_regions.png)<br/>**2 · Trends & regions** — weekly seasonality, interest by old province | [<img src="docs/img/dashboards/3_competitors_prices.png" alt="Competitors and prices" width="100%">](docs/img/dashboards/3_competitors_prices.png)<br/>**3 · Competitors & prices** — top Maps businesses, public price list |
| [<img src="docs/img/dashboards/4_google_maps_who_shows_up.png" alt="Google Maps who shows up" width="100%">](docs/img/dashboards/4_google_maps_who_shows_up.png)<br/>**4 · Google Maps** — visibility score and local-supply gap | [<img src="docs/img/dashboards/5_google_search_phrases_who_ranks.png" alt="Google Search phrases and who ranks" width="100%">](docs/img/dashboards/5_google_search_phrases_who_ranks.png)<br/>**5 · Google Search** — who ranks on page 1, what locals type |
| [<img src="docs/img/dashboards/6_demand_ranking_timing.png" alt="Demand ranking and timing" width="100%">](docs/img/dashboards/6_demand_ranking_timing.png)<br/>**6 · Demand ranking & timing** — volume vs CPC, monthly peaks | [<img src="docs/img/dashboards/7_local_prices.png" alt="Local prices" width="100%">](docs/img/dashboards/7_local_prices.png)<br/>**7 · Local prices** — local suppliers first, national reference |
| [<img src="docs/img/dashboards/10_cambodian_border.png" alt="Cambodian border" width="100%">](docs/img/dashboards/10_cambodian_border.png)<br/>**10 · Cambodian border (phase 2)** — town score, local suppliers, entry obstacles, price gap vs landed Tay Ninh price | |

<sub>Three further pages use internal company data and are kept out of this public repository by design: 8 · our position vs the market, 9 · where to play with the customer overlay, and 11 · survey vs real orders (the check above). [`tools/make_public_workbook.py`](tools/make_public_workbook.py) builds a public copy of the workbook without them and refuses to write it if any internal marker remains.</sub>

## Phase 2 · The Cambodian border

The same method, applied to the seven Cambodian towns opposite Tay Ninh's border gates ([full analysis](docs/08_phase2_cambodia_border.md)).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/border-towns-dark.svg">
  <img alt="Bavet scores 95 of 100, Svay Rieng 61, Chantrea 52, Trapeang Phlong 44, Memot 43, Suong 36, Kampong Cham 29" src="docs/img/border-towns-light.svg" width="100%">
</picture>

- **Enter Bavet first, then Svay Rieng town.** Bavet has 8 SEZs within 15 km, is a 38-minute drive from Tay Ninh city and has the largest commercial base. Every town keeps its rank under equal weights.
- **Demand is invisible on Google.**
  - 0 of 105 "service + town" Autocomplete probes (Khmer, English, Vietnamese) returned a genuine suggestion.
  - Keyword Planner shows 10–100 searches a month per keyword in each border province.
  - Khmer-script keywords have no data anywhere.
  - Sell directly and through Facebook, TikTok and Telegram.
- **What is searched most:** printing and banner printing (120–1,200 searches a month across the three border provinces), then gifts, signage, furniture, packaging, uniforms and backdrops (30–300 each). The gift items in the brief rank last: mugs, logo caps, notebooks and calendars get 10–200; pens and menus 0–20. Caveat: the lead comes from Tbong Khmum (100–1K for printing and banner printing). In Svay Rieng, the province around Bavet, every product keyword sits in the same 10–100 band, so search cannot rank products where the company would enter first: lead there on landed-price advantage instead.
- **Tay Ninh can win on price for printing and made-to-measure furniture.**
  - Landed in Cambodia with an e-Form D (0% duty, 10% VAT, 10% border cost), Tay Ninh goods undercut Phnom Penh asking prices on 7 of 11 products (cartons left out: the client does not make them).
  - Wins: banners +141%, flyers +114%, kitchen cabinets +144%, wardrobes +93%.
  - Losses: beds, sofa sets, finished signboards and paper bags.
- **Main obstacles:**
  - 14% withholding tax on services performed in Cambodia without a local entity;
  - customs and e-Form D on every B2B shipment (without Form D, furniture pays 35% duty);
  - Khmer and Chinese language needs;
  - Bavet's casino economy shrinking after the 2025–26 crackdown.

  All 13 obstacles, each with a source, are in [obstacles.csv](markets/cambodia_border/data/raw/obstacles.csv).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/border-demand-dark.svg">
  <img alt="Products ranked by monthly searches in the three border provinces: printing and banner 120-1,200; gifts, signage, furniture, packaging, uniform, backdrop 30-300; mug 20-200; cap, notebook 10-110; calendar 10-100; pen, menu 0-20" src="docs/img/border-demand-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/border-prices-dark.svg">
  <img alt="Price gap of Cambodian asking prices over landed Tay Ninh prices: kitchen cabinet +144%, banner +141%, flyer +114%, wardrobe +93%; bed -21%, signboard -23%, paper bag -37%, sofa set -53%" src="docs/img/border-prices-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/border-supply-dark.svg">
  <img alt="Relevant local suppliers within 10 km: packaging and signage are almost empty in every town; Bavet is the only town with Vietnamese-named suppliers" src="docs/img/border-supply-light.svg" width="100%">
</picture>

## How it was done

```mermaid
flowchart LR
    Q[Manager's<br/>3 questions] --> BC[Business case<br/>& scope]
    BC --> RT[Requirements &<br/>traceability]
    RT --> C{Collect}
    C -->|browser protocol| KP[Keyword Planner<br/>73 keywords]
    C -->|browser protocol| GM[Google Maps<br/>1,293 results]
    C -->|browser protocol| GS[Google Search<br/>28 pages]
    C -->|script| AC[Autocomplete<br/>541 phrases]
    C -->|script| GT[Google Trends<br/>5 years]
    C -->|manual + URL| PR[Prices<br/>60 rows]
    KP & GM & GS & AC & GT & PR --> P[Process &<br/>classify]
    P --> M[Metrics]
    M --> O[Opportunity<br/>matrix]
    O --> D[Dashboards &<br/>90-day plan]
    D --> V[Check against the<br/>client's orders]
    V -.->|missing products| KP
```

| Metric | Definition | Answers |
|---|---|---|
| **Demand index** | Sum of Keyword Planner volume-band upper bounds per industry; top-of-page bid as commercial value | BQ1 |
| **Search intent** | Autocomplete phrases classified as price / where-to-buy / brand / product | BQ1 |
| **Seasonality** | 5-year mean Google Trends index per calendar month | BQ1 |
| **Supply gap** | Share of Google Maps results located outside the searched province | BQ3 → DQ |
| **Visibility score** | Σ(1/rank) ÷ queries × 100 per business (100 = #1 on every query) | BQ3 |
| **Opportunity priority** | Supply gap ≥ 60% and demand ≥ median → 4 tiers ([D-07](docs/06_decision_log.md)) | DQ |

## BA artefacts

| | Artefact | What's inside |
|---|---|---|
| 📋 | [Business case](docs/01_business_case.md) | Context, problem statement, stakeholders, scope, success criteria, constraints |
| 🔗 | [Requirements & traceability](docs/02_requirements_traceability.md) | Question → requirement → metric → source → pipeline step → output → dashboard |
| 🔬 | [Methodology](docs/03_methodology.md) | Sources, collection protocol, definitions, sensitivity check, limitations |
| 📖 | [Data dictionary](docs/04_data_dictionary.md) | Raw → processed → dashboard layers, field meanings, glossary |
| 🎯 | [Findings & recommendations](docs/05_findings_and_recommendations.md) | Answers to every question, opportunity matrix, 90-day plan with KPIs |
| ⚖️ | [Decision log](docs/06_decision_log.md) | 9 analytical decisions with alternatives and rationale; open decisions |
| 🔁 | [Replication playbook](docs/07_replicate_for_a_new_market.md) | Rerun the study for a new market |
| 🌏 | [Phase 2: Cambodian border](docs/08_phase2_cambodia_border.md) | Seven towns ranked by a weighted score, search volume, landed-price comparison, products ranked by search demand, 13 sourced obstacles, 90-day Bavet plan |
| ✅ | [Brief checklist](docs/09_brief_checklist.md) | Every request in the manager's brief, its answer, its evidence and the known gaps |
| 🧾 | [Check against real orders](docs/09_brief_checklist.md#checked-against-the-clients-real-orders) | How the survey was tested against the client's order book, and the keywords it added |
| 📰 | [Search & Demand Pulse, Dec 2026](report/search_demand_pulse_dec2026.md) | Both markets in one report, structured as a quarterly "Pulse" (foreword, key findings, chapter headlines) |

## Run it

Python 3.11+ and nothing else (standard library only).

```bash
python run_pipeline.py              # rebuild both markets' outputs and charts from the raw snapshots (~1 s)
python -m unittest discover tests   # 24 acceptance checks traced to the requirements
python run_pipeline.py --market cambodia_border   # one market only
python run_pipeline.py --collect    # optional: re-collect Autocomplete and Trends first (~20 min)
```

With the client's order export in `data/internal/orders/` (git-ignored), three more steps run the private overlay:

```bash
python tools/validate_with_orders.py        # survey vs orders: report/internal/validation_vs_orders.md + tableau/internal/validation_*.csv
python tools/add_validation_dashboard.py MAIN.twbx tableau/internal/Search_Behavior_Survey_with_orders.twbx   # adds page 11 to the main workbook
python report/internal/build_market_report.py   # internal market research PDF (vector charts), kept in report/internal/
```

On every push, CI rebuilds all outputs from the raw snapshots, fails if any published file changes, and runs the acceptance checks.

**Keeping the Tableau report healthy.** Every morning the `tableau-health` workflow downloads each public dashboard through the Tableau REST API ([`tools/check_tableau.py`](tools/check_tableau.py)). If any page no longer renders, for example because an uploaded CSV went missing, the workflow fails and GitHub e-mails the owner. It needs two repository secrets, `TABLEAU_PAT_NAME` and `TABLEAU_PAT_SECRET`, holding a Tableau Cloud personal access token.

To refresh the data in Tableau without breaking it:
1. Run `python run_pipeline.py`.
2. In the workbook editor, open each changed data source's page and choose **Edit Connection**. Upload the new CSV from `tableau/` or `markets/*/tableau/` and pick **Replace and Update**.
3. Publish in the same session. Uploaded files are lost if the editing session expires before publishing.
4. Re-apply any sort that the replace reset, then run `python tools/check_tableau.py` or trigger the workflow by hand.

<details>
<summary><b>Repository layout</b></summary>

```
config/survey.toml        the study definition: areas, industries, seeds, rules, thresholds
pipeline/                 collect_* (network) · process_* · build_* steps, one responsibility each
run_pipeline.py           runs the steps in order
data/raw/                 captured snapshot (browser-protocol JSON, price observations)
data/processed/           cleaned, one row per observation
tableau/                  dashboard-ready extracts with display column names
docs/                     business analysis artefacts · docs/img: charts generated from the data
tests/                    acceptance checks
tools/check_tableau.py    daily check that every published dashboard renders
tools/make_public_workbook.py     public copy of the workbook without the internal pages
tools/validate_with_orders.py     survey vs the client's orders (reads git-ignored data only)
tools/build_validation_workbook.py · tools/add_validation_dashboard.py   page 11, standalone or merged into the main workbook
```
</details>

<details>
<summary><b>Data ethics and confidentiality</b></summary>

- Only **public** information is used: Google results, published business listings and published prices. No personal data is collected.
- Browser sources were collected manually at human pace, not scraped ([D-08](docs/06_decision_log.md)).
- The client's internal data (customers, orders, sales funnel, costs, margins) stays in a private overlay. Orders are exported with aggregate fields only: no customer names, phone numbers or street addresses. `data/internal/`, `tableau/internal/` and `report/internal/` are git-ignored, and a test fails if any public extract carries internal columns ([D-06](docs/06_decision_log.md)).
</details>

<details>
<summary><b>Limitations</b></summary>

- Keyword Planner returns volume bands and treats the merged province as one location.
- Maps and Search are a one-day snapshot taken from one place.
- List prices are not transaction prices.
- Facebook and Zalo are out of scope for this phase.

Each limitation, its effect and its mitigation are in [docs/03_methodology.md](docs/03_methodology.md#limitations).
</details>

## Next

- [x] **Phase 2:** the Cambodian border market: towns ranked, obstacles listed ([docs/08](docs/08_phase2_cambodia_border.md))
- [x] Phase 2 follow-ups: road distances, ATIGA duty rates, SEZ locations, Keyword Planner volume, Cambodian prices
- [x] Survey checked against the client's real orders; missing products (stamps, printed cups) added to the keyword list
- [ ] Repeat the order check after 12 months of orders to confirm the seasonality
- [ ] Phase 2 next: broker quote for the border cost, Bavet field price check, Facebook/TikTok demand
- [ ] Quarterly re-collection to track whether the priority-1 supply gaps close
- [ ] Social-channel phase: Facebook and Zalo demand signals

---

<div align="center">
<sub>Business analysis and implementation by <a href="https://github.com/handao2303">@handao2303</a> · Code under MIT licence · Data: public sources, each price row cites its URL</sub>
</div>
