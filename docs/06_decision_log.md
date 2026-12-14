# 06 · Decision log

The analytical decisions that shape the numbers, written down so that reviewers can challenge them and later phases reuse them on purpose rather than by accident.

| ID | Date | Decision | Alternatives considered | Rationale |
|---|---|---|---|---|
| D-01 | 2026-12-12 | Rank keyword demand by the **upper bound** of Keyword Planner's range, tie-break on the high top-of-page bid | Midpoint of range; lower bound | Bands are logarithmic, so midpoints overstate precision. The upper bound preserves rank order, and the bid adds commercial value inside a band. |
| D-02 | 2026-12-12 | Keep **old province names** (Tay Ninh, Long An) as the analysis areas, even though they merged in 2025 | Use the new merged province only | Buyers still type the old names, and Trends still reports VN-37 / VN-41. The client's question is specifically about expanding into former Long An. |
| D-03 | 2026-12-12 | Assign Maps results to a province by **coordinates**, not by the address text | Parse the address | Addresses mix old and new administrative names after the merger. Coordinates are consistent. Sensitivity tested (±2 km changes shares by ≤ 0.9 pt). |
| D-04 | 2026-12-12 | Score Maps visibility as Σ(1/rank) ÷ queries × 100 | Count of appearances; average rank | Counting ignores position, and averaging ignores coverage. 1/rank mirrors how click-through falls with position and gives an intuitive 0–100 scale. |
| D-05 | 2026-12-12 | Prices published on **client-owned websites** are tagged separately and excluded from the competitor benchmark | Treat as local competitor prices | They were first collected as "local" prices. Benchmarking the client against itself would bias the comparison. Correction applied in `build_price_reference.py`, driven by `config [client].owned_domains`. |
| D-06 | 2026-12-12 | **Client internal data stays out of the public repository.** An internal overlay is supported through git-ignored folders | Anonymise and publish; keep the whole project private | The market analysis is built only on public sources and is safe to publish. Customer counts, funnel, costs and margins are confidential. The pipeline reads them only if present, and writes the results to `tableau/internal/`. |
| D-07 | 2026-12-12 | Opportunity priority = rule on **supply gap ≥ 60 %** × **demand ≥ median**, giving 4 tiers | Weighted score; judgement-based ranking | A two-threshold rule is transparent, explainable in one sentence and reproducible. The median adapts to any market. 60 % means a clear majority of local searchers is sent out of the province. Both thresholds are in the config. |
| D-08 | 2026-12-12 | Collect Maps, Search and Keyword Planner in a **logged-in manual browser session**; automate Autocomplete and Trends only | Scrape everything; buy a SERP API | Scraping Maps and Search breaks Google's terms and triggers CAPTCHAs. ~60 manual queries take under 2 hours, and the raw JSON keeps them reproducible. |
| D-09 | 2026-12-12 | Publish dashboards from **CSV extracts with presentation-ready column names** | Connect Tableau to the processed tables | Each dashboard needs a small, stable shape. Renaming in one place (`build_tableau_extracts.py`) keeps labels consistent across sheets. |
| D-10 | 2026-12-14 | **Cartons are out of scope**: kept in the market data, left out of client-facing demand, price comparisons and border recommendations | Keep cartons as a packaging line | The client does not make cartons. `thùng carton` was the only packaging keyword in the top band, so without it packaging demand falls to at most 500 searches a month and the border comparison becomes 7 of 11 products. |
| D-11 | 2026-12-14 | Add a **local supply gap** (share of Maps results that are not a local supplier in the right trade) next to the HCMC/Binh Duong share | Replace the D-07 gap | The HCMC share misses gaps filled by off-topic local shops (Tay Ninh corporate gifts: 76% gap, 7% HCMC). D-07's priority rule is unchanged; the new column explains the home-market ranking. |

## Open decisions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| O-01 | Host the Tableau data as published data sources (or a Google Sheet) so the dashboards refresh without manual upload? | BA + director | Before sharing the dashboards widely |
| O-02 | Re-collection cadence: quarterly, or before each seasonal campaign (Aug, Sep, Oct, Feb)? | Marketing lead | Q1 2027 |
| O-03 | Scope of phase 2 (Cambodian border market): same five industries, or add cross-border logistics and Khmer-language queries? | Director | Phase 2 kickoff |
