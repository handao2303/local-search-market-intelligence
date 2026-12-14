# 04 · Data dictionary

Data flows through three layers:

- **raw**: what was captured, never edited by hand after capture.
- **processed**: cleaned, one row per observation.
- **tableau**: small extracts, one per dashboard need, with display-ready column names.

All CSV files are UTF-8 with a byte-order mark, so Vietnamese text opens correctly in Excel and Tableau.

## Layer 1 · `data/raw/`

| File | Grain | Notes |
|---|---|---|
| `keyword_planner_raw.json` | Keyword × location (`TN`, `VN`) | Rows as shown in Keyword Planner: keyword, volume band, 3-month change, YoY change, competition, ad impression share, bid low, bid high |
| `google_maps_raw.json` | Query × result card | `query, rank, sponsored, name, rating, reviews, category, address, lat, lng` |
| `google_serp_raw.json` | Query × page-1 result | `q, type (organic / local / ad), pos, title, domain` |
| `price_observations.csv` | Published price | Same columns as `price_reference_local.csv` below; `scope` as collected |

## Layer 2 · `data/processed/` (key fields)

| File | Field | Meaning |
|---|---|---|
| `keyword_planner_volume.csv` | `range_low`, `range_high` | Numeric bounds of the volume band (for example 100–1K → 100, 1000) |
| | `top_of_page_bid_high_vnd` | Upper estimate of the cost of a top-of-page click; a proxy for commercial value |
| | `demand_rank_tay_ninh` | Rank in the merged province (decision D-01) |
| | `local_modifier` | `Y` if the keyword itself contains an area name |
| `google_maps_results.csv` | `located_province` | Province of the business from its coordinates (D-03) |
| | `in_search_area` | `Y` if `located_province` = the area named in the query |
| | `relevant` | `Y` if the Maps category or name matches the industry (rules in config) |
| `google_maps_visibility.csv` | `visibility_score` | Σ(1/rank) ÷ industry queries × 100 (D-04). Only in-area, relevant, non-sponsored results count |
| | `queries_appeared` / `industry_queries` | Coverage: on how many of the industry's queries the business appears |
| `google_serp_results.csv` | `domain_type` | Business website / Google Business Profile / Social / Directory / Marketplace / News / Info |
| `google_trends_monthly.csv` | `interest_index` | Google Trends 0–100, relative to the peak of the 5 benchmark keywords in that geography; monthly mean of weekly values |
| `google_trends_related_queries.csv` | `list` | `Top`, `Rising` or `no data` (too few searches to measure) |
| | `relevant` | `N` for spam or off-topic matches |
| `price_reference_local.csv` | `scope` | `Local` (supplier in Tay Ninh), `National reference (HCMC/HN)`, `Client-owned site (excluded from benchmark)` (D-05) |
| | `price_from_vnd`, `price_to_vnd` | Published range; equal when a single price is published |

## Layer 3 · `tableau/`

| File | Grain | Columns | Used by dashboard |
|---|---|---|---|
| `demand_ranking.csv` | Keyword | Demand Rank, Keyword, Category, Monthly Searches (Tay Ninh, Vietnam), Upper Bound, Competition, CPC Low/High (VND), YoY, 3-Month Change | 1. Search Demand · 6. Demand Ranking |
| `local_search_phrases.csv` | Autocomplete phrase | Category, Seed, Suggestion, Area, **Intent**, Autocomplete Rank | 5. Google Search |
| `seasonality_5y.csv` | Region × keyword × calendar month | Avg Interest (5y) | 2. Trends · 6. Timing |
| `trends_monthly_5y.csv` | Region × keyword × month | Interest | 2. Trends |
| `trends_related_queries.csv` | Seed × region × list × rank | Query, Value | 2. Trends |
| `maps_top_businesses.csv` | Industry × area × top-5 business | Visibility Score, coverage, ranks, Rating, Reviews, coordinates | 4. Google Maps |
| `maps_result_quality.csv` | Industry × area × result type | Results, Share (sums to 1 per industry × area) | 4. Google Maps |
| `serp_top_sites.csv` | Industry × area × top-6 domain | Type, Queries Appeared, Organic Top-3, Local Pack, Ads | 5. Google Search |
| `serp_result_types.csv` | Area × domain type | Organic Results (and ads count) | 5. Google Search |
| `price_reference_local.csv` | Published price | See processed layer | 3. Competitors & Prices · 7. Local Prices |
| `opportunity_matrix.csv` | Industry × area | Market Search Volume (Σ upper bounds), Max CPC, HCMC-Binh Duong Share, Local Supply Gap (not a local supplier in the right trade; D-11), **Priority** | 9. Where to Play |

## Glossary

| Term | Meaning |
|---|---|
| Old Tay Ninh / old Long An | The two provinces before the 2025 merger into the new Tay Ninh province; still how buyers name them |
| Supply gap | Share of non-sponsored Maps results that are outside the searched province |
| Local pack | The Maps block of 3 businesses inside a Google Search results page |
| CPC / top-of-page bid | What advertisers typically pay per click to appear above organic results |
