# 05 · Findings and recommendations

*Snapshot of 12 Dec 2026. All figures can be recomputed from `data/raw/` with `python run_pipeline.py`. Internal client figures (customers, sales funnel, costs) are deliberately left out of this public version.*

## Answer in one paragraph

Search demand in the merged Tay Ninh province is led by **furniture**: 9 of the 16 keywords searched 100–1K times a month are furniture terms. Paid competition on Google is almost absent: 1 ad on 28 result pages. In **Long An**, buyers who search locally for corporate gifts, signage and furniture are mostly shown suppliers from outside the province: 81%, 70% and 61% of Google Maps results. Long An is therefore the place to enter first, through Google Maps profiles and Google Search, before buying ads. In Tay Ninh the same products are already served locally, so the client must compete on differentiation there, not on presence.

---

## BQ1 · What do people search?

**1. Furniture carries the demand.**
- 16 keywords reach 100–1K searches/month in the new province. 9 of them are furniture: `nội thất long an`, `tủ bếp`, `nội thất tây ninh`, `đồ gỗ`, `nội thất`, `tủ quần áo`, `thiết kế nội thất`, `thi công nội thất`, `giường gỗ`.
- `thùng carton` (B2B packaging) is the single most searched term.
- `nội thất long an` ranks #3 with **low** advertiser competition.

**2. Specific print jobs are small searches with the highest click value.**
- `in lịch tết` (calendar printing) costs ~55.5K VND per top-of-page click.
- `in sổ tay` (notebooks) ~50K, `in hộp giấy` (paper boxes) ~44.6K, `in túi giấy` (paper bags) ~34.3K, `in card visit` ~31K.
- Each gets only 10–100 searches a month. These are buyers with a defined job: suited to small, tightly targeted campaigns and dedicated landing pages.

**3. Local buyers search with a place name, down to district level.** Autocomplete returns 147 local phrases such as:
- `in ấn tây ninh`
- `bảng hiệu tân an`
- `in ấn bến lức`
- `in ấn đức hòa`

Pages and Google Business Profiles therefore need district names (Tân An, Bến Lức, Đức Hòa, Trảng Bàng, Hòa Thành, Gò Dầu), not only the province.

**4. Timing:**
- Furniture peaks in **October** and **March**.
- Signage peaks in **November–December** (pre-Tết shop openings) and in **March**.
- Packaging rises from **September to December**.
- Long An searches "bao bì" (packaging) relatively more than Tay Ninh does, which matches its industrial zones.

## BQ2 · What are the prices?

60 published price points, each with a source URL (`tableau/price_reference_local.csv`):

| Item | Local (Tay Ninh) | National reference |
|---|---|---|
| Hiflex signboard, finished | 250–350K VND/m² | 550–750K VND/m² (HCMC sellers targeting Bến Lức) |
| Aluminium signboard, raised letters | 1.0–3.5M VND/m² | 0.75–1.5M VND/m² (pages targeting Long An) |
| Stainless raised letters | 1.5–4.5M VND/m² | — |
| Business cards (C300, laminated) | 100K / 500 cards; 240K / 2,000 | 35K/box at 10 boxes (Hanoi) |
| Kitchen cabinet | — | 1.65M (MDF) to 9–11M (aluminium) per linear metre |
| Cap with printed logo | — | 15–35K/piece by quantity |

**No supplier based in Long An publishes prices online.** Prices there are given only by phone or chat. Publishing a clear price list is in itself a differentiator.

## BQ3 · Which businesses does Google return?

**5. Facebook pages, not websites, hold page 1.**
- A Facebook page appears on Google page 1 for every industry in both areas.
- Directories (yellowpages, trangvangvietnam) fill many of the other slots, a sign that few local businesses have strong websites.
- Across 28 result pages there is **1 ad**.

**6. A few names own Google Maps, with modest review counts.**

| Industry | Tay Ninh leader | Long An leader |
|---|---|---|
| Printing | In Thiên Minh (visibility 50, 35 reviews) | In Long An JSC (17): weak; 49% of results are off-topic |
| Corporate gifts | In Thiên Minh (44) | In Long An JSC (38, 6 reviews) |
| Packaging | Bao Bì Hào Hùng (50, 0 reviews) | Bao bì Gia Phát (50, 11 reviews) |
| Signage | Hoàng … signage (40); In Thiên Minh #2 (30) | Quảng Cáo 168 (50, 5.0★, 39 reviews) |
| Furniture | Gia Hân (33) ≈ Ngọc Hà (31): open race | Đồ Gỗ Hằng Thân (50, 14 reviews) |

Most leaders have **fewer than 40 reviews**, so a steady flow of genuine reviews is enough to compete with them.

**7. Long An is under-served locally.** Share of Google Maps results that are suppliers from outside the searched province:

| Industry | Tay Ninh | Long An |
|---|---|---|
| Corporate gifts | 12% | **81%** |
| Signage & advertising | 34% | **70%** |
| Wood furniture | 21% | **61%** |
| Packaging printing | **75%** | **64%** |
| General printing | 5% *(62% off-topic)* | 41% *(49% off-topic)* |

A high off-topic share in printing means local printers have not set the right Google Maps category, which is a quick fix for any competitor.

---

## DQ · Where to compete first: opportunity matrix

Rule (D-07): **supply gap ≥ 60 %** and **demand ≥ median industry demand** gives *Enter now*. The full output is in `tableau/opportunity_matrix.csv`.

| Priority | Industry × area | Demand (Σ upper bounds/month) | Supply gap |
|---|---|---|---|
| **1 · Enter now** | Wood furniture · Long An | 9,600 | 61% |
| **1 · Enter now** | Signage · Long An | 4,000 | 70% |
| **1 · Enter now** | Corporate gifts · Long An | 2,720 (top CPC) | 81% |
| 2 · Build presence | Packaging · Tay Ninh | 1,500 | 75% |
| 2 · Build presence | Packaging · Long An | 1,500 | 64% |
| 3 · Compete on differentiation | Furniture, Signage, Corporate gifts · Tay Ninh | high | 12–34% |
| 4 · Monitor | General printing · both | 1,600 | 5–41% |

## Recommendations: 90-day plan

| When | Action | KPI |
|---|---|---|
| Weeks 1–2 | Create or fix Google Business Profiles in Long An (Tân An, Bến Lức, Đức Hòa) with the correct Maps category for each industry | Profile in Maps top 3 for `<service> long an` |
| Weeks 1–2 | Track the 53 survey keywords in a rank tracker | Baseline positions recorded |
| Weeks 2–6 | Landing pages per district for furniture and signage; publish a price list | Organic clicks on target keywords |
| Month 1–2 | Small search campaigns on high-value, low-competition terms: `nội thất long an`, `quà tặng doanh nghiệp`, `in lịch tết`, `in sổ tay`, `làm bảng hiệu` | Cost per lead below the top-of-page bid benchmark |
| Months 1–3 | Ask every won customer for a Google review | +20 reviews per priority profile |
| Seasonal | Start campaigns ahead of peaks: Aug packaging; Sep furniture and Tết gifts and calendars; Oct signage; Feb furniture and signage | Leads per month vs Trends peak |
| Quarterly | Re-collect the snapshot with this pipeline and compare | Supply gap in priority-1 cells falls |

## What this study does not claim

- Volumes are Google's bands, not counts of people.
- Rankings are a one-day snapshot.
- List prices are not transaction prices.
- Facebook and Zalo behaviour, which matters in this market, is a separate phase.

See [03_methodology.md](03_methodology.md#limitations).
