# Search & Demand Pulse · Tay Ninh, Long An and the Cambodian border · December 2026

*Public edition. It follows the page plan of a quarterly "Pulse" market report: foreword with key findings, chapter dividers that state a conclusion, then evidence. Internal company figures (customers, funnel, costs, margins) are not in this edition.*

**Data cut-off:** 12–13 Dec 2026.
**Sources:** Google Ads Keyword Planner, Google Trends, Google Autocomplete, Google Maps, Google Search page 1, published price lists, Khmer24, ASEAN ATIGA tariff schedule, OpenStreetMap / OSRM, Open Development Cambodia.
**Reproduce:** `python run_pipeline.py` rebuilds every number from the raw snapshot.

---

## Foreword: seven things to know

1. **Furniture carries search demand in Tay Ninh and Long An.** 16 keywords reach 100–1K searches a month in the merged province; 9 are furniture. Google gives bands, not counts, so there is no single most searched term.
2. **Gift and print items are small searches with the highest click value.** *in lịch tết* (~55.5K VND per click), *in sổ tay* (~50K) and *in hộp giấy* (~44.6K) get 10–100 searches a month. *in nón* (caps) gets 10–100; *in viết* (pens) only 0–10.
3. **Paid competition is almost empty.** There is 1 ad across 28 Google result pages and 14 sponsored pins from 5 businesses in 1,293 Maps results. Facebook pages appear on page 1 for every industry.
4. **Long An buyers are sent to Ho Chi Minh City suppliers.** In Long An, 64% of organic Maps results for corporate gifts and packaging, 55% for signage and 46% for furniture are suppliers from Ho Chi Minh City or Binh Duong.
5. **Only one Long An supplier publishes prices** (a Tân An sign shop, 2023 list: alu letters 1.7M, inox letters 4.5M, light box 2.6M VND/m²). Tay Ninh has local prices for signboards, business cards, decals and furniture. Gift items, banners and backdrops are priced only by HCMC and Hanoi sellers.
6. **Across the border, demand is real but not on Google.** Bavet ranks first of seven towns (95/100), Svay Rieng second (61). Each keyword gets 0–100 searches a month per border province. Printing and banners lead; caps, pens, notebooks and menus are almost never searched.
7. **Tay Ninh is cheaper once landed in Cambodia** on 7 of 11 products (printing +40% to +141%, made-to-measure furniture +93% to +144%), if every shipment carries an ATIGA e-Form D.

## Contents

| Chapter | Headline |
|---|---|
| 1 · Demand | Furniture leads; specific print jobs pay the most per click |
| 2 · Timing | Furniture peaks in October and March; signage before Tết |
| 3 · Who Google shows | Facebook pages hold page 1; a few names own Google Maps |
| 4 · Local supply gaps | Long An is under-served locally |
| 5 · Prices | Every item in the brief, with a source |
| 6 · The Cambodian border | Enter Bavet; sell printing and made-to-measure furniture |
| 7 · Recommendations | 90 days, two markets |
| Method and limits | |

---

## 1 · Demand

> **9 of 16** high-demand keywords are furniture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../docs/img/demand-dark.svg">
  <img alt="Keywords ranked by monthly searches in the merged Tay Ninh province" src="../docs/img/demand-light.svg" width="100%">
</picture>

- **100–1K searches a month:** *thùng carton* (not made by the client), *in ấn*, *nội thất long an*, *tủ bếp*, *nội thất tây ninh*, *đồ gỗ*, *nội thất*, *tủ quần áo*, *quà tặng doanh nghiệp*, *làm bảng hiệu*, *bảng hiệu*, *thiết kế nội thất*, *thi công nội thất*, *giường gỗ*, *backdrop*, *in áo đồng phục*.
- **Items named in the brief:**

  | Group | Keywords |
  |---|---|
  | Gifts | *quà tặng doanh nghiệp* 100–1K; *in sổ tay*, *in lịch tết*, *in nón*, *in bút*, *in ly* 10–100; *in mũ*, *in viết* 0–10 |
  | Print and signage | *backdrop* 100–1K; *in banner*, *in bạt hiflex*, *in decal*, *bảng quảng cáo*, *in menu*, *in bao bì* 10–100 |

- **Local buyers add a place name.** The study found 147 Autocomplete phrases such as *in ấn tây ninh*, *bảng hiệu tân an*, *in ấn bến lức* and *in ấn đức hòa*.
- *Tableau: 1 · Search demand, 5 · Google Search, 6 · Demand ranking & timing.*

## 2 · Timing

> **October** is the peak month for furniture searches

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../docs/img/seasonality-dark.svg">
  <img alt="Five-year monthly seasonality per industry" src="../docs/img/seasonality-light.svg" width="100%">
</picture>

| Start campaigns in | For |
|---|---|
| August | Packaging (industrial zones, Tết orders) |
| September | Furniture (October peak); calendars and Tết gifts |
| October | Signage (November–December opening season) |
| February | Furniture and signage (March peak) |

## 3 · Who Google shows

> **1 ad** across 28 Google result pages

| Industry | Tay Ninh leader on Maps | Long An leader on Maps |
|---|---|---|
| Printing | In Thiên Minh | In Long An JSC (weak; 49% of results off-topic) |
| Corporate gifts | In Thiên Minh | In Long An JSC |
| Packaging | Bao Bì Hào Hùng | Bao bì Gia Phát |
| Signage | Hoàng … signage; In Thiên Minh #2 | Quảng Cáo 168 (5.0★, 39 reviews) |
| Furniture | Gia Hân ≈ Ngọc Hà (open race) | Đồ Gỗ Hằng Thân |

- **Google Search page 1:** a Facebook page appears for every industry. Directories fill many of the other slots.
- **Reviews:** most Maps leaders have fewer than 40, which is a low bar to beat.
- *Tableau: 3 · Competitors, 4 · Google Maps, 5 · Google Search.*

## 4 · Local supply gaps

> **64%** of organic Google Maps results for corporate gifts in Long An are suppliers from Ho Chi Minh City or Binh Duong

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../docs/img/supply-gap-dark.svg">
  <img alt="Share of Maps results that are Ho Chi Minh City or Binh Duong suppliers, by industry and area" src="../docs/img/supply-gap-light.svg" width="100%">
</picture>

## 5 · Prices

Every item in the brief has a price with a source URL. The full table is in [docs/05 · BQ2](../docs/05_findings_and_recommendations.md#bq2--what-are-the-prices).

| Item | Price |
|---|---|
| Cap with logo | 15–35K VND |
| Pen with logo | 12–25K VND |
| Notebook with logo | 45–85K VND |
| Menu | 90–350K VND |
| Hiflex banner print | 25–45K VND/m² |
| Backdrop | 100–120K VND/m² |
| Hiflex signboard, Tay Ninh | 250–350K VND/m² |
| Aluminium signboard with raised letters, Tay Ninh | 1.0–3.5M VND/m² |
| Printed paper box C250, 20×10×5 cm (HCMC, delivers to Tay Ninh) | 2,300–3,800 VND |
| Printed paper bag | 2,900–6,200 VND |
| Backdrop 3×4 m with frame and installation (HCMC) | 2.4–3.0M VND |
| Long An signs: alu letters · inox letters · light box (Tân An, 2023) | 1.7M · 4.5M · 2.6M VND/m² |
| Wardrobe | 5.5M VND |
| Wooden sofa set, Tay Ninh | 7.5–25M VND |
| Kitchen cabinet | 1.65–11M VND per linear metre |

*Tableau: 7 · Local prices.*

## 6 · The Cambodian border

> Enter **Bavet** first: 95/100, a 38-minute drive from Tay Ninh city, 8 special economic zones within 15 km

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../docs/img/border-towns-dark.svg">
  <img alt="Border towns ranked: Bavet 95, Svay Rieng 61, Chantrea 52" src="../docs/img/border-towns-light.svg" width="100%">
</picture>

**What people search, ranked.** The figures are monthly searches across Svay Rieng, Tbong Khmum and Kampong Cham provinces.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../docs/img/border-demand-dark.svg">
  <img alt="Products ranked by search demand near the border" src="../docs/img/border-demand-light.svg" width="100%">
</picture>

- Printing and banner printing lead with 120–1,200 a month, but that lead comes from Tbong Khmum. In Svay Rieng (Bavet) every product keyword is 10–100, so lead there on price, not search volume.
- Gifts, signage, furniture, packaging, uniforms and backdrops follow at 30–300.
- Caps, notebooks and calendars get 10–110; pens and menus 0–20.
- Khmer-script keywords return no data anywhere. Buyers are on Facebook, TikTok and Telegram.

**Prices.** Tay Ninh goods, landed with an e-Form D, undercut Phnom Penh asking prices on 7 of 11 products.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../docs/img/border-prices-dark.svg">
  <img alt="Price gap of Cambodian asking prices over landed Tay Ninh prices" src="../docs/img/border-prices-light.svg" width="100%">
</picture>

**Obstacles.** The full list has 13 obstacles, each with a source, in [obstacles.csv](../markets/cambodia_border/data/raw/obstacles.csv). The main ones:
- the buyer withholds 14% on installation work done without a Cambodian entity;
- every B2B shipment needs customs clearance and an e-Form D (without it, furniture pays 35% duty);
- sales material must be in Khmer and Chinese;
- Bavet's casino economy is shrinking;
- gift items are priced on request only.

*Tableau: 10 · Cambodian border. Full analysis: [docs/08](../docs/08_phase2_cambodia_border.md).*

## 7 · Recommendations

| Market | First 90 days | KPI |
|---|---|---|
| Long An | Google Business Profiles in Tân An, Bến Lức and Đức Hòa with the right Maps category; district landing pages; a published price list | Maps top 3 for *<service> long an* |
| Tay Ninh | Small search campaigns on high-value, low-competition terms: *nội thất long an*, *quà tặng doanh nghiệp*, *in lịch tết*, *in sổ tay*, *làm bảng hiệu* | Cost per lead below the top-of-page bid |
| Both | Ask every won customer for a Google review; start campaigns one month before each peak | +20 reviews per priority profile |
| Bavet | Moc Bai broker and e-Form D; Khmer/English Facebook page and Telegram; USD price list for banners, decals, flyers, business cards, kitchen cabinets, wardrobes; visit 20 SEZ factories and 30 shops | 20 qualified leads, 5 accepted quotes, first repeat order by day 90 |

## Method and limits

- **Keyword Planner** shows ranges, not counts, because the account has no ad spend. Since 2025 it also treats Tay Ninh and Long An as one location.
- **Maps and Search** are a one-day snapshot.
- **Prices** are list prices.
- **Not measured yet:** Facebook, TikTok and Zalo behaviour.
- **Border landed price:** the 10% border cost is an assumption awaiting a broker quote.

Details are in [docs/03](../docs/03_methodology.md#limitations). The check of each request in the brief against the evidence is in [docs/09](../docs/09_brief_checklist.md).
