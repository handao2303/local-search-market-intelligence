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
| AR-06 | Measure how many Maps results are local and relevant vs out-of-province (the **supply gap**) | BQ3, DQ |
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
| AR-06 | Share of results: local & relevant / local off-topic / out-of-province / sponsored | Google Maps | `process_maps` → `build_tableau_extracts` | `tableau/maps_result_quality.csv` | 4. Google Maps |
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
