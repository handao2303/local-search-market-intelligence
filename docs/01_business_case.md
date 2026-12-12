# 01 · Business case

## Context

The client is a regional small business in Tay Ninh province, Vietnam. It sells printing, packaging, corporate gifts, signage and wood furniture, and gets almost all of its customers from online channels (Facebook, Zalo, Google).

In mid-2025 the provinces of Tay Ninh and Long An were merged into a single, new Tay Ninh province. For the client this doubled the addressable area overnight. Long An sits between Tay Ninh and Ho Chi Minh City and has large industrial zones, but the client had no evidence about what buyers there look for, what they pay, or who already serves them.

## Problem statement

> Management is about to spend marketing budget in a market twice the size of the one it knows, **without data on demand, prices or competition**. Decisions were being made from the sales team's impressions and from the questions that happen to arrive in the inbox, which reflect the client's existing channels, not the market.

## Business questions (as asked by the manager)

| # | Question | Why it matters |
|---|---|---|
| BQ1 | **What do people search for?** Which products, in which words, how often, and when in the year? | Decides which products to promote, which words to use on pages and ads, and when to start campaigns |
| BQ2 | **What are the prices?** What do local and national competitors publish? | Decides whether quotes are competitive and where margin is at risk |
| BQ3 | **Which businesses does Google return?** Who wins Google Search and Google Maps for each product and area? | Decides who to benchmark against and how hard each market is to enter |

The underlying decision question, which the analysis must answer, is:

> **DQ: In which product × area should the client compete first, and through which channel?**

## Stakeholders

| Stakeholder | Interest | What they need from this study |
|---|---|---|
| Director (sponsor) | Where to invest next quarter | One-page answer and a ranked list of opportunities |
| Marketing lead | Campaign plan, keywords, calendar | Keyword list, seasonality, channel findings |
| Sales lead | Quoting | Local price benchmarks with sources |
| Business analyst (author) | Evidence that survives scrutiny | Reproducible method, documented assumptions |

## Scope

**In scope.** Five industries:
- wood furniture
- packaging printing
- corporate gifts (caps, pens, notebooks, uniforms)
- general printing (menus, cards, flyers)
- signage & advertising (signboards, banners, backdrops, decals)

The geography is the former Tay Ninh and the former Long An provinces. The study is a one-day snapshot of Google, collected on 12 Dec 2026, plus 5 years of Google Trends history.

**Out of scope (this phase):**
- Facebook and Zalo behaviour. The pages are not indexed publicly in a comparable way, so this is planned as a separate phase.
- Offline channels.
- The Cambodian border market (phase 2). The same pipeline is reused for it; see [07_replicate_for_a_new_market.md](07_replicate_for_a_new_market.md).

## Success criteria

1. Each business question is answered with a number and a named public source that a reader can check.
2. The decision question gets a **ranked, rule-based** answer, not an opinion.
3. Anyone can rerun the study from the raw snapshot with one command, and re-collect it for another market by editing one configuration file.
4. No confidential client data is published; internal comparisons stay in the client's private copy.

## Constraints and assumptions

- No paid tools: Google Ads Keyword Planner is used without active spend, so it returns **volume ranges**, not exact counts.
- Google Ads now targets the merged province only, so Keyword Planner cannot split old Tay Ninh from old Long An. Google Trends (geo VN-37 / VN-41) and Google Maps provide that split.
- Results are what Google showed on one day to a searcher located in Tay Ninh. Treat them as a snapshot, not a permanent ranking.
