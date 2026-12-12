# Local Search Market Intelligence: Tay Ninh & Long An, Vietnam

> **Where should a regional print, signage and furniture business compete after its province doubled in size?**
> An end-to-end business analysis: from a manager's three questions to a ranked, rule-based answer, built only on public Google data and fully reproducible with one command.

![Python](https://img.shields.io/badge/python-3.11%2B-blue) ![Dependencies](https://img.shields.io/badge/dependencies-standard%20library%20only-brightgreen) ![Tests](https://img.shields.io/badge/acceptance%20tests-10-success) ![Snapshot](https://img.shields.io/badge/data%20snapshot-12%20Dec%202026-lightgrey)

---

## The problem

In 2025 Vietnam merged the provinces of Tay Ninh and Long An. For a small business in Tay Ninh selling **wood furniture, packaging, corporate gifts, printing and signage**, the market doubled overnight. Long An adds industrial zones and the corridor to Ho Chi Minh City, but management had **no data** on what buyers there search for, what they pay, or who already serves them. Budget decisions were being made from the questions that happened to arrive in the inbox.

The manager asked three questions:

| | Business question |
|---|---|
| **BQ1** | What do people search for, and when? |
| **BQ2** | What are the prices? |
| **BQ3** | Which businesses does Google return? |

The decision behind them is: **in which product × area should we compete first, and through which channel?**

## The answer

| Priority | Where | Why |
|---|---|---|
| **1 · Enter now** | **Wood furniture · Long An** | Largest demand (9 of the 16 most-searched keywords are furniture); 61 % of Google Maps results send buyers out of the province |
| **1 · Enter now** | **Signage · Long An** | 70 % of Maps results are out-of-province suppliers; one strong local player (≈ 39 reviews) |
| **1 · Enter now** | **Corporate gifts · Long An** | 81 % out-of-province; the highest-value clicks of the study (`in lịch tết` ≈ 55K VND/click) |
| 2 · Build presence | Packaging · both areas | 64–75 % gap, B2B demand led by `thùng carton` (#1 keyword) |
| 3 · Differentiate | Furniture, signage, gifts · Tay Ninh | Demand is high but already served locally |

**How:**
- **Google Maps profiles and district landing pages first, ads second.** Paid competition is almost absent: 1 ad across 28 result pages.
- **Time campaigns to the peaks:** furniture in Oct and Mar, signage in Nov–Dec, packaging Sep–Dec.

The full findings, price benchmarks and 90-day plan are in **[docs/05_findings_and_recommendations.md](docs/05_findings_and_recommendations.md)**.

## Approach

```mermaid
flowchart LR
    Q[Manager's 3 questions] --> BC[Business case<br/>stakeholders, scope,<br/>success criteria]
    BC --> RT[Requirements &<br/>traceability]
    RT --> C{Collect}
    C -->|browser protocol| KP[Keyword Planner<br/>53 keywords]
    C -->|browser protocol| GM[Google Maps<br/>1,293 results]
    C -->|browser protocol| GS[Google Search<br/>28 result pages]
    C -->|script| AC[Autocomplete<br/>541 phrases]
    C -->|script| GT[Google Trends<br/>5 years + related]
    C -->|manual, with URL| PR[Prices<br/>60 rows]
    KP & GM & GS & AC & GT & PR --> P[Process &<br/>classify]
    P --> M[Metrics<br/>demand · supply gap ·<br/>visibility · intent]
    M --> O[Opportunity matrix<br/>rule D-07]
    O --> D[Tableau dashboards<br/>+ 90-day plan]
```

| BA artefact | File |
|---|---|
| Business case: context, problem, stakeholders, scope, success criteria | [docs/01_business_case.md](docs/01_business_case.md) |
| Requirements and traceability (question → metric → source → output → dashboard) | [docs/02_requirements_traceability.md](docs/02_requirements_traceability.md) |
| Methodology, collection protocol, definitions, limitations | [docs/03_methodology.md](docs/03_methodology.md) |
| Data dictionary (raw → processed → dashboard) | [docs/04_data_dictionary.md](docs/04_data_dictionary.md) |
| Findings and recommendations, 90-day plan with KPIs | [docs/05_findings_and_recommendations.md](docs/05_findings_and_recommendations.md) |
| Decision log: analytical choices, alternatives, open decisions | [docs/06_decision_log.md](docs/06_decision_log.md) |
| Playbook to rerun the study for a new market (phase 2: Cambodian border) | [docs/07_replicate_for_a_new_market.md](docs/07_replicate_for_a_new_market.md) |

## Key metrics

| Metric | Definition | Answers |
|---|---|---|
| **Demand index** | Sum of Keyword Planner volume-band upper bounds per industry, with the top-of-page bid as commercial value | BQ1 |
| **Search intent** | Autocomplete phrases classified as price / where-to-buy / brand / product | BQ1 |
| **Seasonality** | 5-year mean Google Trends index per calendar month | BQ1 |
| **Supply gap** | Share of Google Maps results located outside the searched province | BQ3 → DQ |
| **Visibility score** | Σ(1/rank) ÷ queries × 100 per business (100 = #1 on every query) | BQ3 |
| **Opportunity priority** | Supply gap ≥ 60 % × demand ≥ median gives 4 tiers | DQ |

## Run it

Requires Python 3.11+ and nothing else (standard library only).

```bash
python run_pipeline.py              # rebuild every output from the raw snapshot (~1 s)
python -m unittest discover tests   # 10 acceptance checks
python run_pipeline.py --collect    # optional: re-collect Autocomplete and Trends first (~15 min, network)
```

Rebuilding from `data/raw/` reproduces every published file byte for byte.

## Repository layout

```
config/survey.toml        the study definition: areas, industries, seeds, rules, thresholds
pipeline/                 collect_* (network) · process_* · build_* steps, one responsibility each
run_pipeline.py           runs the steps in order
data/raw/                 captured snapshot (JSON from the browser protocol, price observations)
data/processed/           cleaned, one row per observation
tableau/                  dashboard-ready extracts with display column names
docs/                     business analysis artefacts (see table above)
tests/                    acceptance checks traced to the requirements
```

## Data ethics and confidentiality

- Only **public** information is used: Google results, published business listings and published prices. No personal data is collected.
- Browser sources were collected manually at human pace, not scraped (decision D-08).
- The client's internal data (customers, sales funnel, costs, margins) is used only in a private overlay. `data/internal/`, `tableau/internal/` and `report/internal/` are git-ignored, and a test checks that no public extract carries internal columns (decision D-06).

## Limitations

Keyword Planner returns volume bands and treats the merged province as one location. Maps and Search results are a one-day snapshot from one place. List prices are not transaction prices. Facebook and Zalo behaviour is out of scope for this phase. See [docs/03_methodology.md](docs/03_methodology.md#limitations) for the effect of each limitation and how it is mitigated.

## Next

- **Phase 2:** the Cambodian border market, using the same pipeline and the config-only playbook in `docs/07`.
- **Quarterly re-collection** to track whether the priority-1 supply gaps close.
- **Social-channel phase:** Facebook and Zalo demand signals.

---

*Business analysis and implementation by [@handao2303](https://github.com/handao2303). Code: MIT licence. Data snapshot: public sources, compiled for research; see each row's source URL.*
