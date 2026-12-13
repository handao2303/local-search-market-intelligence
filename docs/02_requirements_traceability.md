# 02 · Requirements and traceability

Every business question is traced through the analysis requirement, the metric, the source, the pipeline step and the output file down to the dashboard that answers it. If a number on a dashboard is challenged, this table shows where it came from.

## Analysis requirements

| ID | Requirement | Answers |
|---|---|---|
| AR-01 | Rank search demand per keyword in the merged province, with competition and cost per click | BQ1 |
| AR-02 | Capture the exact local phrases buyers type, including place names, and classify their intent | BQ1 |
| AR-03 | Show seasonality per industry over 5 years, and compare Tay Ninh, Long An and Vietnam | BQ1 |
| AR-04 | Collect published prices with a source URL for every row; separate local, national and client-owned prices | BQ2 |
| AR-05 | Identify the most visible businesses on Google Maps per industry × area, with a transparent score | BQ3 |
| AR-06 | Measure how many Maps results are local and relevant vs from Ho Chi Minh City / Binh Duong (the **supply gap**) | BQ3, DQ |
| AR-07 | Identify who occupies Google Search page 1 (own websites, Facebook, directories, ads) | BQ3 |
| AR-08 | Rank industry × area opportunities with a documented rule | DQ |
| NFR-01 | Reproducible: one command rebuilds every output from the raw snapshot | — |
| NFR-02 | Re-usable: a new market needs only a new configuration file and a new collection | — |
| NFR-03 | Confidential client data never enters the public repository | — |

## Traceability matrix

| Req. | Metric (definition in [04_data_dictionary.md](04_data_dictionary.md)) | Source | Pipeline step | Output | Dashboard |
|---|---|---|---|---|---|
| AR-01 | Avg. monthly searches (range), upper bound, competition, top-of-page bid | Google Ads Keyword Planner | `process_keyword_planner` | `tableau/demand_ranking.csv` | 6. Demand Ranking & Timing |
| AR-02 | Autocomplete phrase, place, intent (price / where to buy / brand / product) | Google Autocomplete | `collect_autocomplete` → `build_tableau_extracts` | `tableau/local_search_phrases.csv` | 5. Google Search |
| AR-03 | Interest index 0–100, average by calendar month over 5 years | Google Trends | `collect_trends_timeseries` → `build_tableau_extracts` | `tableau/seasonality_5y.csv`, `trends_monthly_5y.csv` | 2. Trends & Regions, 6. |
| AR-03 | Top and rising related queries | Google Trends | `collect_trends_related` | `tableau/trends_related_queries.csv` | 2. Trends & Regions |
| AR-04 | Price from / to (VND), unit, scope, source URL | Supplier websites, price pages, classified listings | `build_price_reference` | `tableau/price_reference_local.csv` | 7. Local Prices |
| AR-05 | Visibility score = Σ(1/rank) ÷ queries × 100 | Google Maps | `process_maps` → `build_tableau_extracts` | `tableau/maps_top_businesses.csv` | 4. Google Maps |
| AR-06 | Share of organic results: local & relevant / local off-topic / other half of the new province / HCMC & Binh Duong | Google Maps | `process_maps` → `build_tableau_extracts` | `tableau/maps_result_quality.csv` | 4. Google Maps |
| AR-07 | Queries appeared, organic top-3, local pack hits, ads per domain | Google Search | `process_serp` → `build_tableau_extracts` | `tableau/serp_top_sites.csv`, `serp_result_types.csv` | 5. Google Search |
| AR-08 | Demand (Σ upper bounds) × supply gap → priority 1–4 | AR-01 + AR-06 | `build_opportunity_matrix` | `tableau/opportunity_matrix.csv` | 9. Where to Play |
| NFR-01 | Rebuild time, byte-identical outputs | — | `run_pipeline.py` | — | — |
| NFR-02 | Config only | `config/survey.toml` | all | — | — |
| NFR-03 | Git-ignored `data/internal/`, `tableau/internal/`; automated check | — | `tests/` | — | — |

## Acceptance checks (automated in `tests/test_outputs.py`)

- Result-type shares per industry × area sum to 1 (± rounding).
- Visibility scores are between 0 and 100. The top business per group has rank 1.
- Every price row has a valid range and a source URL. Client-owned prices are never labelled "Local".
- Every industry × area pair in the opportunity matrix has exactly one priority, and the rule is reproduced independently in the test.
- No public output file has a column that refers to the client's internal data.

## Phase 2 · Cambodian border (docs/08)

| ID | Question / requirement | Source | Pipeline step | Output |
|---|---|---|---|---|
| P2-01 | Which border towns should the client target? Rank them. | Maps, Trends, `town_profiles.csv` | `border/score_towns` | `markets/cambodia_border/data/processed/town_scorecard.csv` |
| P2-02 | What do people search, and in which language? | Autocomplete (km/en/vi), Trends by province | `border/collect_search_signals` | `autocomplete_town_probe.csv`, `trends_province_index.csv` |
| P2-03 | Who already supplies each town, per industry? | Google Maps, 35 queries | `border/process_maps` | `town_industry_supply.csv`, `maps_results.csv` |
| P2-04 | What stands in the way of entry? | Desk research, one source URL per row | — (curated raw file) | `markets/cambodia_border/data/raw/obstacles.csv` |
| P2-05 | Can Tay Ninh goods compete on price once landed in Cambodia? | Khmer24 and shop price lists, phase-1 prices, ATIGA schedule | `border/build_price_competitiveness` | `price_competitiveness.csv` |
| P2-06 | How many people search for these services in each border province? | Google Ads Keyword Planner and reach | `border/process_search_volume` | `search_volume_kh.csv` |
| P2-07 | Which needs are highest? Rank keywords and products, including the items the brief names (caps, pens, notebooks, menus, calendars, backdrops, decals) | Keyword Planner, 60 keywords × 5 locations | `border/rank_keywords` | `keyword_ranking_kh.csv`, `item_demand_kh.csv` |

Acceptance checks for phase 2 are in `tests/test_border.py`:
- the score weights sum to 1;
- the score equals the sum of the factor contributions, and each contribution stays within its cap;
- supplier counts are reproduced independently from the card-level data;
- every town fact and every obstacle cites a source;
- every keyword is ranked once, its border band is recomputed from the raw file, and each product's demand equals its best keyword.
