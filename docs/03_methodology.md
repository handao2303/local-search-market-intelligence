# 03 · Methodology

## Why these sources

Buyers in this market go through three steps: they **search**, compare **who shows up**, and ask for a **price**. Each source covers one or more of these steps. No single source is complete, so each finding below is backed by at least two sources where possible.

| # | Source | What it measures | Coverage | Collected by |
|---|---|---|---|---|
| 1 | Google Ads Keyword Planner | Monthly search volume (range), competition, top-of-page bid | 53 keywords; Vietnam + new Tay Ninh province; Dec 2025–Nov 2026 | Browser, Keyword Planner "Get search volume", copied to `data/raw/keyword_planner_raw.json` |
| 2 | Google Autocomplete | Exact phrases people type | 36 seeds × (no place + 8 place names); 541 suggestions | `collect_autocomplete.py` |
| 3 | Google Trends: related queries | Top / rising queries per old province | 24 seeds × VN-37, VN-41; 12 months | `collect_trends_related.py` |
| 4 | Google Trends: interest over time | Seasonality; Tay Ninh vs Long An vs Vietnam | 5 benchmark keywords compared in one request; 5 years | `collect_trends_timeseries.py` |
| 5 | Google Maps (list view) | Which businesses are returned, rank, rating, reviews, location | 31 queries (service + area); 1,293 result cards | Browser, saved to `data/raw/google_maps_raw.json` |
| 6 | Google Search, page 1 | Websites, Facebook pages, directories, local pack, ads | 28 queries; 268 results | Browser, saved to `data/raw/google_serp_raw.json` |
| 7 | Published prices | List prices with a source URL | 60 rows: 15 local, 39 national reference, 6 client-owned | Manual, `data/raw/price_observations.csv` |

Sources 1, 5 and 6 are collected in a normal browser session. Keyword Planner needs a logged-in Google Ads account. Automated scraping of Maps and Search triggers CAPTCHAs and breaks Google's terms of service; a manual, logged session of about 60 queries does not. The JSON files in `data/raw/` are the exact records captured, so every later step can be rerun.

## Collection protocol (browser sources)

- **Queries:** `<service> <area>`, for example `làm bảng hiệu long an` ("signboard making Long An"). The service list per industry is in `config/survey.toml` (`services`). The area is the old province name buyers still use.
- **Settings:** interface language Vietnamese (`hl=vi`), country Vietnam (`gl=vn`), private window, searcher physically in Tay Ninh.
- **Maps:** every card in the list view, top to bottom, until the list ends. Record:
  - name and rank
  - whether the card is sponsored
  - rating and number of reviews
  - Google Maps category
  - address and coordinates
- **Search:** page 1 only. Record organic results (position, title, domain), the local pack and ads.
- **Keyword Planner:** "Get search volume" for all keywords and the two locations, last 12 months. Copy the table as it appears on screen.

## Key definitions and judgement calls

**Search volume ranges.** The account has no active spend, so Keyword Planner shows bands (10–100, 100–1K, 1K–10K…). Demand is ranked by the **upper bound**. Ties are broken by the high top-of-page bid, which is what advertisers pay for the click and so a proxy for commercial value. Totals per industry are sums of upper bounds. Read them as an *index of relative size*, not as a count of people.

**Province assignment (Maps).** Each business is placed in a province from its coordinates (`located()` in `process_maps.py`). Old Tay Ninh is taken as north of latitude ~10.985 and west of the Ho Chi Minh City / Binh Duong border. Old Long An is south of that line. Results east of the cut-offs count as Ho Chi Minh City / Binh Duong. A result is **in area** when the business lies in the province the query named.

**Relevance (Maps).** A result is **relevant** when its Google Maps category matches the industry, for example `quảng cáo` or `biển hiệu` for signage. For generic categories such as "Company office" or "Manufacturer", the business name must contain an industry word instead. Specialty-food gift shops are excluded from corporate gifts. All the rules are in `config/survey.toml`.

**Supply gap.** The supply gap is the share of non-sponsored Maps results that are **out of the searched province**. When Google cannot find enough relevant local businesses, it fills the list with suppliers from elsewhere, usually Ho Chi Minh City. A high gap means local buyers are being sent away.

**Visibility score (Maps).**

    visibility = Σ (1 / rank) over the industry's queries in that area
                 ÷ number of the industry's queries in that area × 100

A business ranked #1 on every query of its industry scores 100. One ranked #2 on half of them scores 25. The score rewards both coverage (appearing on many queries) and position.

**Search intent (Autocomplete).** Each local phrase is classified with keyword rules:
- **Price:** "giá", "rẻ", "bao nhiêu" (price, cheap, how much).
- **Where to buy / supplier:** "gần", "ở đâu", "xưởng", "cửa hàng", "công ty" (near, where, workshop, shop, company).
- **Brand / business name:** extra words beyond the seed and the place that are not generic product words.
- **Product / service:** everything else.

**Opportunity priority.** See [06_decision_log.md](06_decision_log.md), decision D-07.

## Limitations

| Limitation | Effect | Mitigation |
|---|---|---|
| Keyword Planner shows ranges and one merged location | Cannot size Long An separately; totals are approximate | Use Trends (VN-37 / VN-41) and Maps for the Tay Ninh / Long An split; present volumes as bands |
| Province-level Trends data is sparse | Many B2B print keywords return "no data" | Report this as a finding (low volume); use national Trends for seasonality shape |
| Maps and Search are a one-day snapshot from one location | Rankings move; a searcher in Long An may see slightly different results | Re-collect quarterly with the same protocol; compare snapshots |
| Coordinate-based province border is approximate | Businesses within ~2 km of the border may be misassigned | Sensitivity checked: shifting the line ±0.02° (~2 km) changes any supply-gap share by at most 0.9 percentage points |
| List prices ≠ transaction prices; only one Long An supplier publishes prices (signage) | Price benchmark is mainly Tay Ninh and national | Plan mystery-shopping calls (3–5 suppliers per item) |
| Facebook and Zalo not covered | Under-states the role of social channels, which appear on page 1 for every industry | Separate phase |
