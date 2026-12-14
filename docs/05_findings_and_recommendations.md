# 05 · Findings and recommendations

*Snapshot of 12 Dec 2026. All figures can be recomputed from `data/raw/` with `python run_pipeline.py`. Internal client figures (customers, sales funnel, costs) are deliberately left out of this public version.*

## Answer in one paragraph

Search demand in the merged Tay Ninh province is led by **furniture**: 9 of the 16 keywords searched 100–1K times a month are furniture terms. Paid competition on Google is almost absent: 1 ad on 28 result pages. In **Long An**, buyers who search locally for corporate gifts, packaging, signage and furniture are shown many suppliers from Ho Chi Minh City or Binh Duong: 64%, 64%, 55% and 46% of organic Google Maps results. Long An is therefore the place to enter first, through Google Maps profiles and Google Search, before buying ads. In Tay Ninh the same products are already served locally, so the client must compete on differentiation there, not on presence.

---

## BQ1 · What do people search?

**1. Furniture carries the demand.**
- 16 keywords reach 100–1K searches/month in the new province. 9 of them are furniture: `nội thất long an`, `tủ bếp`, `nội thất tây ninh`, `đồ gỗ`, `nội thất`, `tủ quần áo`, `thiết kế nội thất`, `thi công nội thất`, `giường gỗ`.
- 16 keywords share the top band (100–1K a month), `thùng carton` (B2B packaging) among them. The client does not make cartons, so for the client packaging demand is at most 500 searches a month (5 keywords at 10–100). Google gives bands, not counts, so the order inside the band is not a ranking.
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

60 published price points, each with a source URL (`tableau/price_reference_local.csv`).

Every item named in the brief, with the local Tay Ninh price where one is published and the southern or national reference otherwise:

| Brief item | Item | Local (Tay Ninh) | Reference (HCMC / Hanoi / service pages targeting Long An) |
|---|---|---|---|
| Wood furniture | Wardrobe | 5.5M VND (classified, Tay Ninh city) | 2.1–3.4M VND/m² made to measure (MFC to acrylic) |
| Wood furniture | Wooden sofa set | 7.5–25M VND/set | — |
| Wood furniture | Dining table + 6 chairs | 6.5M VND/set | — |
| Wood furniture | Bed 1.6–1.8 m, engineered wood | — | 3.9–6.5M VND |
| Wood furniture | Kitchen cabinet | — | 1.65M (MDF) to 9–11M (honeycomb aluminium) per linear metre |
| Packaging printing | Carton box, 3-ply | — | 3,900–8,000 VND/box (30×20×20 to 40×30×30 cm) |
| Packaging printing | Carton box, 5-ply 60×40×40 cm | — | 27,500–29,500 VND/box |
| Packaging printing | Printed paper box 10×10×6 cm | — | 17,600 VND/box (100 pcs) |
| Packaging printing | Printed paper / kraft bag | — | 4,100–6,200 VND/bag (1,000 pcs) |
| Corporate gifts | Cap (nón) with printed logo | — | 15–35K VND/piece by quantity; embroidered 30–55K |
| Corporate gifts | Pen (viết) with logo | — | 12–25K VND/piece |
| Corporate gifts | Notebook (sổ) with logo | — | 45K (spiral) to 85K (hard cover) |
| Corporate gifts | Mug with logo | — | 35–55K VND/piece |
| General printing | Menu | — | 90–200K (plastic) to 350K (mounted on formex) per piece |
| General printing | Business cards (C300, laminated) | 100K / 140K / 240K per order | 35K/box at 10 boxes (Hanoi) |
| General printing | Decal labels / stickers | from 50K per order | PP decal 90–120K VND/m² |
| Signage | Hiflex banner print | — | 25–45K VND/m² |
| Signage | Backdrop, hiflex on frame | — | 100–120K VND/m² |
| Signage | Hiflex signboard, finished | 250–350K VND/m² | 550–750K VND/m² (HCMC sellers targeting Bến Lức) |
| Signage | Aluminium signboard, raised letters | 1.0–3.5M VND/m² | 0.75–1.5M VND/m² (pages targeting Long An) |
| Signage | Stainless raised letters | 1.5–4.5M VND/m² | — |
| Signage | Light box | — | 0.55–1.8M VND/m² |

The client's own catalogue prices are kept in the file, labelled "Client-owned site", and excluded from the benchmark.

**Only one Long An supplier found online publishes prices** (Tài Quảng Cáo in Tân An, signage only). The rest give prices only by phone or chat. Publishing a clear price list is in itself a differentiator.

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

**7. Long An is under-served locally.** Where the organic Google Maps results sit (sponsored pins excluded). "Other half" is a Tay Ninh supplier in a Long An search, or the reverse: the same province since the July 2025 merger, but 100+ km away, so it is not counted as a gap.

| Search area · industry | Local, right trade | Local, off-topic | Other half of new province | **HCMC / Binh Duong** |
|---|---|---|---|---|
| Long An · Corporate gifts | 7% | 12% | 17% | **64%** |
| Long An · Packaging printing | 35% | 2% | 0% | **64%** |
| Long An · Signage & advertising | 28% | 1% | 16% | **55%** |
| Long An · Wood furniture | 38% | 0% | 16% | **46%** |
| Long An · General printing | 10% | 49% | 25% | 15% |
| Tay Ninh · Corporate gifts | 24% | **65%** | 4% | 7% |
| Tay Ninh · General printing | 32% | 63% | 3% | 3% |
| Tay Ninh · Packaging printing | 24% | 0% | 22% | **54%** |
| Tay Ninh · Signage & advertising | 60% | 4% | 26% | 10% |
| Tay Ninh · Wood furniture | 74% | 5% | 17% | 4% |

A high off-topic share in printing means local printers have not set the right Google Maps category, which is a quick fix for any competitor.

---

## DQ · Where to compete first: opportunity matrix

Rule (D-07): **supply gap ≥ 60 %** (share of organic Maps results from HCMC or Binh Duong) and **demand ≥ median industry demand** gives *Enter now*. Demand is the same for both areas of an industry, because Google Ads cannot split the merged province. The full output is in `tableau/opportunity_matrix.csv`.

| Priority | Industry × area | Demand (Σ upper bounds/month) | Supply gap |
|---|---|---|---|
| **1 · Enter now** | Corporate gifts · Long An | 2,720 (top CPC) | 64% |
| 2 · Build presence | Packaging · Long An | 1,500 | 64% |
| 3 · Compete on differentiation | Signage · Long An | 4,000 | 55% (just below the line) |
| 3 · Compete on differentiation | Wood furniture · Long An | 9,600 | 46% (just below the line) |
| 3 · Compete on differentiation | Furniture, Signage, Corporate gifts · Tay Ninh | high | 4–10% |
| 4 · Monitor | Packaging · Tay Ninh | 1,500 | 54% |
| 4 · Monitor | General printing · both | 1,600 | 3–15% |

Furniture and signage in Long An carry the largest demand and miss the 60% line by a few points. In practice they are the next markets to open after gifts; the client's internal edition puts them first because of its own revenue mix.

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
