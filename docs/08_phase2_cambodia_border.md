# 08 · Phase 2: the Cambodian border market opposite Tay Ninh

**Question from the manager:** run the same search survey for the Cambodian side of the border, pick the specific towns to target, rank their demand, and list what stands in the way.

**Short answer:**
- **Enter Bavet first** (score 95/100), then **Svay Rieng town** (55). Serve both through the Moc Bai – Bavet international gate.
- The Tbong Khmum towns (Memot, Trapeang Phlong, Suong) and Kampong Cham are a second wave.
- **Google Search is not where this demand lives.** Not one of the 105 "service + town" probes returned a genuine Autocomplete suggestion, in Khmer, English or Vietnamese. Sales have to be direct, through factories and shops, and run on Facebook, TikTok and Messenger/Telegram.
- **Product order for the border:** furniture, then printing, then packaging. Signage is an open field with no proven search demand. Corporate gifts are weakest.

Data snapshot: 12 Dec 2026. Tableau page **10. Cambodian Border** shows the town score, the local suppliers and the obstacles, built from [`markets/cambodia_border/tableau/`](../markets/cambodia_border/tableau/). Every number below is reproduced by `python run_pipeline.py --market cambodia_border` from the files in [`markets/cambodia_border/`](../markets/cambodia_border/).

## 1. Candidate towns

The seven towns sit on the Cambodian side of Tay Ninh's gates, plus one regional city for reference. Sources for every figure are in [`town_profiles.csv`](../markets/cambodia_border/data/raw/town_profiles.csv) and [`border_gates.csv`](../markets/cambodia_border/data/raw/border_gates.csv).

| Town | Province | Nearest gate (VN – KH) | km from Tay Ninh city* | Population (unit, census) | Economic base |
|---|---|---|---|---|---|
| Bavet | Svay Rieng | Moc Bai – Bavet, international, 4.5 km | 28 | 43,783 (municipality, 2019) | More than 10 SEZs, mostly Chinese-invested; 41 of 71 SEZ projects approved in 2023 |
| Svay Rieng | Svay Rieng | Binh Hiep – Prey Vor, international | 41 | 41,424 (municipality, 2019) | Provincial capital |
| Chantrea | Svay Rieng | Moc Bai – Bavet | 44 | 45,439 (district, **1998**) | Rural; no SEZ found |
| Trapeang Phlong | Tbong Khmum | Xa Mat – Trapeang Phlong, international | 43 | 147,310 (Ponhea Kraek district, 2019) | Gate town; rubber plantation |
| Memot | Tbong Khmum | Ka Tum – Chan Mul, main | 58 | 152,082 (district, 2019) | Rubber, cassava |
| Suong | Tbong Khmum | Tan Nam – Meun Chey, international since Dec 2025 | 82 | 35,054 (municipality, 2019) | Provincial capital; 25 factories in the province (2026) |
| Kampong Cham | Kampong Cham | Tan Nam – Meun Chey | 102 | 61,750 (municipality, 2019) | Regional city on the Mekong |

\* Straight-line distance, not road distance. The road distances could not be sourced and are an open item.

## 2. What people search (BQ1 for the border)

**Autocomplete.** The probes covered 5 services × 7 towns × 3 languages = 105 queries ([`autocomplete_town_probe.csv`](../markets/cambodia_border/data/processed/autocomplete_town_probe.csv)).
- **None** returned a suggestion that names both the service and the town.
- In Phase 1, the same method found 147 local phrases in Tay Ninh and Long An.
- What people do type with the town names is practical: *bavet border*, *bavet border checkpoint*, *postal code*, *weather*, *map*. Both the Khmer and English names of Bavet, Svay Rieng and Kampong Cham trigger *"… in Chinese"*. This matches the Chinese-invested SEZs.

**Google Trends by province** (past 12 months, [`trends_province_index.csv`](../markets/cambodia_border/data/processed/trends_province_index.csv)):

| Keyword | Svay Rieng | Tbong Khmum | Kampong Cham | Phnom Penh |
|---|---:|---:|---:|---:|
| furniture | 69 | 0 | 0 | 92 |
| printing | 49 | 0 | 0 | 92 |
| packaging | 36 | 0 | 0 | 100 |
| uniform | 20 | 0 | 44 | 56 |
| signage | 0 | 0 | 0 | 100 |
| Khmer: គ្រឿងសង្ហារឹម, បោះពុម្ព, ស្លាកសញ្ញា (furniture, printing, signage) | 0 | 0 | 0 | 100 |

Reading the table:
- Searches for these services in Khmer register **only in Phnom Penh**.
- English searches register in **Svay Rieng**, which contains Bavet and its SEZ workforce, but not in Tbong Khmum.
- A 0 means "too few searches to measure", not "no buyers". Demand here has to be estimated from the economy and from who already sells, not from search volume.

**Industry order for the border.** This combines the Svay Rieng search index with the existing supply in section 3:
1. **Wood furniture.** It has the strongest search signal (69). Six Vietnamese-named furniture shops already trade in Bavet (for example *Đồ gỗ nội thất Huế Trang*), which shows Cambodian buyers accept Vietnamese furniture.
2. **General printing.** Search signal 49. Local print and copy shops exist (Bavet 5, Svay Rieng 10). They are small copy shops, so there is room for quality digital and offset work.
3. **Packaging printing.** Search signal 36. SEZ factories are the buyers. Google Maps shows only 4 local packaging suppliers around Bavet (95% of cards are not local suppliers). Chinese plants inside the SEZs, such as Xin Chi Packaging, are the real competition.
4. **Signage.** No search signal. There are no local sign makers anywhere except Bavet (2) and Suong (1): an open field, but unproven.
5. **Corporate gifts.** The weakest signal of the five.

## 3. Who Google shows (BQ3 for the border)

The study ran 35 Google Maps searches: 5 industries × 7 towns, with the query *"<industry> near <town>, Cambodia"*, in English. This returned 1,482 result cards ([`maps_results.csv`](../markets/cambodia_border/data/processed/maps_results.csv)).

A result counts as **local supply** when both conditions hold:
- the business is within 10 km of the town centre;
- its Google Maps category, or its name for generic categories, fits the industry.

![Relevant local suppliers by town and industry](img/border-supply-light.svg)

- **Bavet** is the only town where Vietnamese-named businesses show up: 9 across industries, 6 of them in furniture. Vietnamese sellers already serve the town.
- **Packaging and signage are almost empty** everywhere. Google fills these lists with businesses that are far away or in other trades, up to 100% of the cards.
- **Kampong Cham** has the deepest local supply: 19 print shops and 12 furniture stores. It is a competitive regional city, not a gap.

## 4. Town ranking

Score = 100 × Σ weight × factor. Each factor is scaled 0–1 across the seven towns. The weights live in [`config.toml`](../markets/cambodia_border/config.toml) and the code is in [`score_towns.py`](../pipeline/border/score_towns.py).

| Factor | Weight | Measure | Why this measure |
|---|---:|---|---|
| Market size | 25% | log of distinct Google Maps listings within 10 km | Census units are not comparable: a rural district of 150k people versus a municipality of 40k. A count over the same radius is. |
| Industrial buyers | 25% | Number of special economic zones | Factories buy cartons, labels, signage and uniforms in volume |
| Access | 20% | Straight-line km from Tay Ninh city | Delivery cost and same-day service |
| Supply gap | 15% | Mean share of Maps cards that are not a local, relevant supplier | Room for a new entrant |
| Search signal | 15% | Province Google Trends index, English keywords | The only measurable search demand |

![Border towns ranked by entry attractiveness](img/border-towns-light.svg)

**Sensitivity.** With equal weights:
- the top three are unchanged: Bavet, Svay Rieng, Chantrea;
- Memot and Trapeang Phlong swap places 4 and 5;
- Suong and Kampong Cham stay last.

The recommendation does not depend on the exact weights.

| Wave | Towns | Why |
|---|---|---|
| **1 – Enter now** | **Bavet** | It wins on every factor except supply gap: SEZ buyers, 4.5 km from Moc Bai, the largest commercial base, and the only searched province. Vietnamese sellers already prove that cross-border trade works. |
| **2 – Extend** | **Svay Rieng town**, Chantrea | They are reached on the same route and fall under the same province search signal. Svay Rieng already has print shops, so lead with furniture and signage. Chantrea is small but almost unserved. |
| **3 – Test later** | Trapeang Phlong, Memot | Large rural populations and an open field, but no search signal and no industrial base. Test with one distributor through the Xa Mat or Ka Tum gate. |
| **Monitor** | Suong, Kampong Cham | Too far for this offer (82–102 km). Kampong Cham is already well supplied. |

## 5. Obstacles

Full list, with evidence, mitigation and a source URL per row: [`obstacles.csv`](../markets/cambodia_border/data/raw/obstacles.csv).

| # | Obstacle | Impact | Mitigation |
|---|---|---|---|
| O1 | Almost nobody searches Google for these services by town name (section 2) | High | Do not budget for Google Ads. Prospect directly and run Khmer Facebook and TikTok content. |
| O2 | Buyers live on Facebook (14.0m ad reach), TikTok (11.3m adults) and Messenger (8.9m) | High | Khmer Facebook page with Messenger/Telegram ordering. Use a Google Business Profile for map discovery only. |
| O3 | Installation in Cambodia is Cambodian-source income: without a local entity the buyer withholds 14% | High | Sell goods delivered to the border, with the buyer as importer. For installation, partner with a licensed Cambodian installer or register. |
| O4 | A representative office cannot invoice. A branch needs a Cambodian address and tax registration within 15 days. | Medium | Start with export sales. Register only when recurring revenue justifies it. |
| O5 | 10% VAT and an annual patent tax once registered | Medium | Quote in USD, VAT-inclusive for registered buyers |
| O6 | Every B2B shipment needs customs declarations and Form D for ATIGA preferential duty. Duty rates for HS 4911/4819/9403 are still to be confirmed. | Medium | Use a Moc Bai customs broker. Confirm the rates before the first quote. |
| O7 | The border-resident duty-free allowance (VND 2m per person) does not cover B2B trade | Low | Formal export only |
| O8 | Materials and contracts must be in Khmer. SEZ factories are about 80% Chinese/Hong Kong invested. | Medium | Khmer-speaking sales rep in Bavet; Khmer/Chinese price list |
| O9 | 83% of money is held in USD, and payments run on KHQR/Bakong | Low | Quote in USD. Accept KHQR through the VietQR–KHQR cross-border link (live since Dec 2023). |
| O10 | Chinese-owned packaging plants already operate inside the Bavet SEZs | Medium | Compete on short runs, speed and Vietnamese-made furniture and signage, not on carton volume |
| O11 | Bavet's casino economy is shrinking after the 2025–26 anti-scam crackdown (licences revoked, online gambling banned from Oct 2026) | Medium | Target factories, SEZ tenants and retail, not casinos and hotels |
| O12 | *(Tailwind)* The Thai–Cambodian border closure moved imports to Vietnam. Vietnam–Cambodia trade reached USD 10.4bn in Jan–Nov 2025 (+12.7%). | Positive | Position the client as the reliable Vietnamese supplier for goods previously bought from Thailand |

## 6. First 90 days (Bavet)

1. **Weeks 1–2: confirm the rules.**
   - Confirm ATIGA rates for HS 4911, 4819 and 9403 with a Moc Bai customs broker.
   - Confirm the export-only invoicing model and the withholding exposure with a Cambodian tax adviser.
2. **Weeks 2–4: build the presence.**
   - Khmer/English Facebook page and Telegram channel.
   - Google Business Profile at a Bavet pick-up point.
   - USD price list in Khmer and Chinese, covering the top 10 furniture and printing items.
3. **Weeks 4–12: sell directly.**
   - Visit the purchasing offices of 20 Bavet SEZ factories (cartons, labels, safety signage, uniforms).
   - Visit 30 retail shops (signboards, furniture).
   - **KPIs:** 20 qualified leads, 5 quotes accepted, first repeat order by day 90.
4. **Decision gate at day 90.** Continue to wave 2 if at least 3 paying Bavet customers place repeat orders. Register a Cambodian entity only if installation revenue makes the 14% withholding costly.

## 7. Method notes and limitations

- **Maps data.** Collected in a logged-in browser session on 12 Dec 2026 (list view, `hl=en`), scrolled to the end of each list. The raw cards are in [`google_maps_raw.json`](../markets/cambodia_border/data/raw/google_maps_raw.json).
  - Phone numbers were not collected.
  - Relevance relies on Google's own business category, so a few misfiled shops remain, for example a market stall listed as a "Furniture store".
- **Town centres** come from OpenStreetMap. The Xa Mat gate uses Trapeang Phlong village as its location.
- **Distances** are straight-line, not road distances.
- **Census units differ**, which is why population is shown for context only and not scored. Chantrea's only available figure is from 1998.
- **The industry factor is SEZ count only.** No source attributes factories to towns other than Bavet. Tbong Khmum has 25 factories at province level, so its towns may be under-scored here.
- **Google Trends** is a relative index. Province values are not comparable with Phase 1's Vietnamese provinces.
- **Facebook, TikTok and Telegram demand is not measured.** That is the natural next phase, given O1–O2.
