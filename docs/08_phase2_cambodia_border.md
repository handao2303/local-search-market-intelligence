# 08 · Phase 2: the Cambodian border market opposite Tay Ninh

**Question from the manager:** run the same search survey for the Cambodian side of the border, pick the specific towns to target, rank their demand, and list what stands in the way.

**Short answer:**
- **Enter Bavet first** (score 95/100), then **Svay Rieng town** (61). Serve both through the Moc Bai – Bavet international gate.
- The Tbong Khmum towns (Memot, Trapeang Phlong, Suong) and Kampong Cham are a second wave.
- **Google Search is not where this demand lives.** Not one of the 105 "service + town" probes returned a genuine Autocomplete suggestion, in Khmer, English or Vietnamese. Keyword Planner puts every keyword at 10–100 searches a month per border province, and has no data at all for Khmer-script keywords. Sales have to be direct, through factories and shops, and run on Facebook, TikTok and Messenger/Telegram.
- **What people search most (ranked, section 2):** printing and banner printing lead with 120–1,200 searches a month across the three border provinces. General gifts, signage, furniture, packaging, uniforms and backdrops follow at 30–300 each. The corporate-gift items in the brief rank last: mugs 20–200, caps and notebooks 10–110, calendars 10–100, pens and menus 0–20. Caveat: the lead comes from Tbong Khmum (100–1K for printing and banner printing). In Svay Rieng, the province around Bavet, every product keyword sits in the same 10–100 band, so search cannot rank products where the company would enter first: lead there on landed-price advantage instead.
- **What to sell (prices, section 4):** Tay Ninh goods landed in Cambodia with an e-Form D undercut Cambodian asking prices on **9 of 13 products**.
  - Printing wins by +40% to +141%: banners, decals, flyers, business cards.
  - Made-to-measure furniture wins too: kitchen cabinets +144%, wardrobes +93%.
  - Cartons are only marginal (+19% to +36%).
  - Beds, sofa sets, finished signboards and paper bags lose: Cambodian sellers are already cheaper.
- **Product order for the border:** printing, then made-to-measure furniture, then cartons for SEZ factories. Signage only as printed parts, not finished boards. Corporate gifts are weakest.

Data snapshot: 12 Dec 2026. Tableau page **10. Cambodian Border** shows the town score, the local suppliers, the price gaps and the obstacles, built from [`markets/cambodia_border/tableau/`](../markets/cambodia_border/tableau/). Every number below is reproduced by `python run_pipeline.py --market cambodia_border` from the files in [`markets/cambodia_border/`](../markets/cambodia_border/).

## 1. Candidate towns

The seven towns sit on the Cambodian side of Tay Ninh's gates, plus one regional city for reference. Sources for every figure are in [`town_profiles.csv`](../markets/cambodia_border/data/raw/town_profiles.csv) and [`border_gates.csv`](../markets/cambodia_border/data/raw/border_gates.csv).

| Town | Province | Nearest gate (VN – KH) | Road from Tay Ninh city* | SEZs within 15 km | Population (unit, census) | Economic base |
|---|---|---|---|---:|---|---|
| Bavet | Svay Rieng | Moc Bai – Bavet, international, 4.5 km | 37 km · 38 min | 8 | 43,783 (municipality, 2019) | SEZ belt, mostly Chinese-invested; 41 of 71 SEZ projects approved in 2023 |
| Svay Rieng | Svay Rieng | Binh Hiep – Prey Vor, international | 50 km · 49 min | 2 | 41,424 (municipality, 2019) | Provincial capital |
| Chantrea | Svay Rieng | Moc Bai – Bavet | 62 km · 70 min | 4 | 45,439 (district, **1998**) | Rural, on the edge of the Bavet SEZ belt |
| Trapeang Phlong | Tbong Khmum | Xa Mat – Trapeang Phlong, international | 45 km · 43 min | 0 | 147,310 (Ponhea Kraek district, 2019) | Gate town; rubber plantation |
| Memot | Tbong Khmum | Ka Tum – Chan Mul, main | 77 km · 73 min | 1 | 152,082 (district, 2019) | Rubber, cassava; Thary SEZ under construction |
| Suong | Tbong Khmum | Tan Nam – Meun Chey, international since Dec 2025 | 91 km · 78 min | 0 | 35,054 (municipality, 2019) | Provincial capital; 25 factories in the province (2026) |
| Kampong Cham | Kampong Cham | Tan Nam – Meun Chey | 116 km · 96 min | 0 | 61,750 (municipality, 2019) | Regional city on the Mekong |

\* Road distance and drive time by car from the OSRM router on OpenStreetMap roads ([`road_distances.csv`](../markets/cambodia_border/data/raw/road_distances.csv)), excluding time at the border. SEZs are counted from the 16 zone locations in the three provinces published by Open Development Cambodia ([`sez_points.csv`](../markets/cambodia_border/data/raw/sez_points.csv)). Svay Rieng province reports 13 SEZs, 1,063 factories and more than 142,000 workers (Khmer Times, Oct 2025).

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

**Keyword Planner volume** (Google Ads, average monthly searches Dec 2025 – Nov 2026, all languages, 36 keywords; [`search_volume_kh.csv`](../markets/cambodia_border/data/processed/search_volume_kh.csv)). An account without ad spend sees ranges, so each total is the sum of the range bounds.

| Location | Google reach (users) | Searches/month, all 5 industries | Keywords with data |
|---|---:|---:|---:|
| Svay Rieng province | 103,000 | 290 – 2,910 | 30 of 36 |
| Tbong Khmum province | 70,000 | 420 – 4,260 | 30 of 36 |
| Kampong Cham province | 206,000 | 260 – 2,620 | 28 of 36 |
| Cambodia (country) | 6,150,000 | 8,490 – 84,900 | 30 of 36 |
| Tay Ninh, Vietnam (benchmark) | 3,390,000 | 1,560 – 15,600 | 30 of 36 |

- Almost every keyword sits in the lowest measured range, **10–100 a month**, in each border province. The one exception is *printing* and *banner printing* in Tbong Khmum (100–1K).
- **None of the six Khmer-script keywords has any data**, in any location, including Phnom Penh. Khmer speakers search these services by voice, in Latin script, or not on Google at all.
- The Vietnamese keywords (*nội thất*, *in ấn*, *bảng hiệu*, *bao bì*, *quà tặng*) do register 10–100 in Svay Rieng: Vietnamese speakers around Bavet are a small but reachable audience.
- Bavet and Chantrea cannot be targeted separately in Google Ads, which is one more reason not to plan the entry around search ads.

**Demand ranked by product.** A second Keyword Planner run on 13 Dec 2026 added the 24 product keywords the brief names: logo caps, pens, notebooks, mugs, calendars, menus, backdrops, decals, umbrellas, tote bags and lanyards, in English and Vietnamese ([`keyword_planner_kh_items.csv`](../markets/cambodia_border/data/raw/keyword_planner_kh_items.csv)). With the first 36 keywords, that is 60 keywords in 5 locations.
- [`rank_keywords.py`](../pipeline/border/rank_keywords.py) adds the three border provinces together and ranks every keyword ([`keyword_ranking_kh.csv`](../markets/cambodia_border/data/processed/keyword_ranking_kh.csv)).
- It then ranks every product by its best keyword ([`item_demand_kh.csv`](../markets/cambodia_border/data/processed/item_demand_kh.csv)). A product is not ranked by the sum of its keywords, so that products probed with more keyword variants do not rank higher for that reason alone.

![Products ranked by search demand in the border provinces](img/border-demand-light.svg)

| Rank | Product | Best keyword | Searches/month, 3 border provinces | All Cambodia (best keyword) |
|---:|---|---|---:|---:|
| 1 | Printing (general) | *printing* | 120 – 1,200 | 1K – 10K |
| 2 | Banner | *banner printing* | 120 – 1,200 | 100 – 1K |
| 3 | Corporate gifts (general) | *gift* | 30 – 300 | 1K – 10K |
| 4 | Signboard | *sign* | 30 – 300 | 1K – 10K |
| 5 | Furniture (general) | *furniture* | 30 – 300 | 1K – 10K |
| 6 | Packaging | *packaging* | 30 – 300 | 100 – 1K |
| 7 | Uniform / T-shirt | *uniform* | 30 – 300 | 100 – 1K |
| 8 | Backdrop | *backdrop* | 30 – 300 | 100 – 1K |
| 9–16 | Paper bag, billboard, sofa, bed, business card, carton box, kitchen cabinet, wardrobe | | 30 – 300 each | 100 – 10K |
| 17 | Sticker / decal | *sticker printing* | 20 – 210 | 10 – 100 |
| 19 | Mug | *in ly* (Vietnamese) | 20 – 200 | 10 – 100 |
| 20–21 | Logo cap, notebook | *custom caps*, *notebook printing* | 10 – 110 | 10 – 100 |
| 23 | Calendar | *in lịch* (Vietnamese) | 10 – 100 | 10 – 100 |
| 24–27 | Pen, menu, lanyard, umbrella | | 0 – 20 | 10 – 100 |

Reading the ranking:
- **Print services are what border buyers look for, not branded gift items.** *Banner printing* is the only product keyword that reaches 100–1K a month in a border province (Tbong Khmum).
- **The gift items in the brief are almost never searched near the border.** Logo caps, pens, notebooks, calendars and menus get 0–110 searches a month across all three provinces combined. They show some demand only for Cambodia as a whole (10–100 each), which is mostly Phnom Penh. Sell them as add-ons to print and uniform orders, not as a lead product.
- **Vietnamese keywords register near the border:** *in ly* (printed cups), *in lịch* (calendars), *in decal* and *backdrop sự kiện* each have 10–100 searches in Svay Rieng, the province that contains Bavet.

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

## 4. What it costs to compete (BQ2 for the border)

Cambodian asking prices were collected on 12 Dec 2026 from Khmer24 listings and shop price lists: 47 rows, each with a URL, in [`cambodia_prices.csv`](../markets/cambodia_border/data/raw/cambodia_prices.csv). All of them are in **Phnom Penh**. No seller in Bavet, Svay Rieng or Kampong Cham publishes prices online.

The same products were matched with the Phase 1 Tay Ninh and southern Vietnam prices, converted to USD and **landed at the Cambodian buyer**:

> landed = Vietnamese price × (1 + Cambodian duty) × (1 + 10% import VAT) × (1 + 10% border cost)

- **Duty** is 0% with an ATIGA e-Form D. Without one it is the MFN rate in [`tariffs.csv`](../markets/cambodia_border/data/raw/tariffs.csv).
- **The 10% border cost is an assumption** (truck, broker, e-Form D and fees). It is set in [`config.toml`](../markets/cambodia_border/config.toml) and should be replaced by a Moc Bai broker quote.
- **FX** is 26,180 VND/USD (Vietcombank, 6 Dec 2026).
- **Code:** [`build_price_competitiveness.py`](../pipeline/border/build_price_competitiveness.py). **Output:** [`price_competitiveness.csv`](../markets/cambodia_border/data/processed/price_competitiveness.csv).

![Price gap between Cambodian asking prices and landed Tay Ninh prices](img/border-prices-light.svg)

| Product | Unit | Cambodia ask (USD) | Tay Ninh landed, e-Form D | Gap with Form D | Gap without | Verdict |
|---|---|---:|---:|---:|---:|---|
| Kitchen cabinet | per linear m | 150 – 600 | 154 | +144% | +81% | Competitive |
| Hiflex banner print | per m² | 1.3 – 6.5 | 1.62 | +141% | +125% | Competitive |
| Logo mug | per piece | 5.0 | 2.08 | +140% | n/a | Competitive |
| A5 flyer | per piece | 0.06 – 0.16 | 0.05 | +114% | +100% | Competitive |
| Indoor decal / sticker print | per m² | 4.8 – 15 | 4.85 | +104% | +91% | Competitive |
| Wardrobe | per piece | 155 – 450 | 157 | +93% | +43% | Competitive |
| Business cards | per box of 100 | 2 – 8 | 3.58 | +40% | +30% | Competitive |
| Carton, ~40×30 cm | per piece | 0.47 | 0.35 | +36% | +27% | Competitive |
| Carton, ~30×20 cm | per piece | 0.22 | 0.18 | +19% | +11% | Marginal |
| Bed 1.8 m | per piece | 120 – 289 | 258 | −21% | −41% | Not competitive |
| Finished signboard (basic) | per m² | 15 | 19.4 | −23% | −33% | Not competitive |
| Printed kraft paper bag | per piece | 0.13 – 0.20 | 0.26 | −37% | −41% | Not competitive |
| Wooden sofa set | per set | 320 – 380 | 751 | −53% | −65% | Not competitive |

"Competitive" means the Cambodian mid price is at least 20% above the landed Tay Ninh price. "Marginal" means within −5% to +20%.

Reading the table:
- **Printing is the clearest win.** Phnom Penh print shops charge two to three times the Tay Ninh price for banners, decals and flyers, even after VAT and border cost. Print is light, ships flat and is re-ordered often, which suits a cross-border run.
- **Made-to-measure furniture beats ready-made furniture.**
  - Kitchen cabinets and wardrobes win by a wide margin.
  - Beds and sofa sets lose. Phnom Penh shops already sell *Vietnamese rubberwood* sofa sets for USD 330, so Vietnamese furniture is already in the market through importers.
  - Without e-Form D the 35% MFN duty halves the furniture margin, so Form D is not optional.
- **Cartons are tight.** Hyundai Packaging's Phnom Penh stock cartons are only 11–36% above landed Tay Ninh prices. Win on printed, short-run cartons, not plain stock boxes. Do not sell paper bags.
- **Finished signboards lose** to Phnom Penh's USD 15/m² "production" rate. Sell printed faces and decals to local sign installers instead (which also avoids the 14% withholding on installation, O3).

Limits of this comparison:
- Cambodian prices are Phnom Penh asking prices. Border towns are usually cheaper, so the gaps are an upper bound.
- Specifications are matched by name and size, not checked for material and finish. Several furniture listings do not state the wood.
- Four Cambodian rows come from deleted ads read in a search-engine copy, and three from search snippets only. Each is flagged in the `note` column.
- No Cambodian price was found for ACP signboards with raised letters, 3D letters, menus, 5-ply cartons, logo caps, pens, notebooks or calendars. A second search on 13 Dec 2026 found no Khmer24 listing for these items. The one Phnom Penh promotional-gift printer with an online catalogue (PRINTLOGOKH) lists mugs, pens, notebooks and calendars at USD 0.00, which means price on request (obstacle O13). Southern Vietnam prices for these items are in Phase 1 ([`price_reference_local.csv`](../tableau/price_reference_local.csv)): logo caps VND 15–55K, event pens 12–25K, logo notebooks 45–85K per piece.

## 5. Town ranking

Score = 100 × Σ weight × factor. Each factor is scaled 0–1 across the seven towns. The weights live in [`config.toml`](../markets/cambodia_border/config.toml) and the code is in [`score_towns.py`](../pipeline/border/score_towns.py).

| Factor | Weight | Measure | Why this measure |
|---|---:|---|---|
| Market size | 25% | log of distinct Google Maps listings within 10 km | Census units are not comparable: a rural district of 150k people versus a municipality of 40k. A count over the same radius is. |
| Industrial buyers | 25% | Special economic zones within 15 km, counted from zone coordinates | Factories buy cartons, labels, signage and uniforms in volume |
| Access | 20% | Drive minutes from Tay Ninh city (OSRM, road network) | Delivery cost and same-day service |
| Supply gap | 15% | Mean share of Maps cards that are not a local, relevant supplier | Room for a new entrant |
| Search signal | 15% | Province Google Trends index, English keywords | The only measurable search demand |

![Border towns ranked by entry attractiveness](img/border-towns-light.svg)

**Sensitivity.** With equal weights:
- every town keeps the same rank (Bavet, Svay Rieng, Chantrea, Trapeang Phlong, Memot, Suong, Kampong Cham).

Switching access from straight-line km to road minutes, and the SEZ count from a desk figure to counted zone locations, moved Trapeang Phlong (43 min by road) ahead of Memot (73 min).

The recommendation does not depend on the exact weights.

| Wave | Towns | Why |
|---|---|---|
| **1 – Enter now** | **Bavet** | It wins on every factor except supply gap: SEZ buyers, 4.5 km from Moc Bai, the largest commercial base, and the only searched province. Vietnamese sellers already prove that cross-border trade works. |
| **2 – Extend** | **Svay Rieng town**, Chantrea | They are reached on the same route and fall under the same province search signal. Svay Rieng already has print shops, so lead with furniture and signage. Chantrea is small but almost unserved. |
| **3 – Test later** | Trapeang Phlong, Memot | Large rural populations and an open field, but no search signal and no industrial base. Test with one distributor through the Xa Mat or Ka Tum gate. |
| **Monitor** | Suong, Kampong Cham | Too far for this offer (78–96 min by road). Kampong Cham is already well supplied. |

## 6. Obstacles

Full list, with evidence, mitigation and a source URL per row: [`obstacles.csv`](../markets/cambodia_border/data/raw/obstacles.csv).

| # | Obstacle | Impact | Mitigation |
|---|---|---|---|
| O1 | Almost nobody searches Google for these services by town name (section 2) | High | Do not budget for Google Ads. Prospect directly and run Khmer Facebook and TikTok content. |
| O2 | Buyers live on Facebook (14.0m ad reach), TikTok (11.3m adults) and Messenger (8.9m) | High | Khmer Facebook page with Messenger/Telegram ordering. Use a Google Business Profile for map discovery only. |
| O3 | Installation in Cambodia is Cambodian-source income: without a local entity the buyer withholds 14% | High | Sell goods delivered to the border, with the buyer as importer. For installation, partner with a licensed Cambodian installer or register. |
| O4 | A representative office cannot invoice. A branch needs a Cambodian address and tax registration within 15 days. | Medium | Start with export sales. Register only when recurring revenue justifies it. |
| O5 | 10% VAT and an annual patent tax once registered | Medium | Quote in USD, VAT-inclusive for registered buyers |
| O6 | Every B2B shipment needs a customs declaration and an ATIGA e-Form D (sent through the ASEAN Single Window) to get 0% duty. Without it, Cambodia's MFN duty is 7% on printed matter and packaging, 15% on signs and garments and **35% on wooden furniture** ([`tariffs.csv`](../markets/cambodia_border/data/raw/tariffs.csv)). | Medium | Use a Moc Bai customs broker and issue e-Form D on every shipment. |
| O7 | The border-resident duty-free allowance (VND 2m per person) does not cover B2B trade | Low | Formal export only |
| O8 | Materials and contracts must be in Khmer. SEZ factories are about 80% Chinese/Hong Kong invested. | Medium | Khmer-speaking sales rep in Bavet; Khmer/Chinese price list |
| O9 | 83% of money is held in USD, and payments run on KHQR/Bakong | Low | Quote in USD. Accept KHQR through the VietQR–KHQR cross-border link (live since Dec 2023). |
| O10 | Chinese-owned packaging plants already operate inside the Bavet SEZs | Medium | Compete on short runs, speed and Vietnamese-made furniture and signage, not on carton volume |
| O11 | Bavet's casino economy is shrinking after the 2025–26 anti-scam crackdown (licences revoked, online gambling banned from Oct 2026) | Medium | Target factories, SEZ tenants and retail, not casinos and hotels |
| O12 | *(Tailwind)* The Thai–Cambodian border closure moved imports to Vietnam. Vietnam–Cambodia trade reached USD 10.4bn in Jan–Nov 2025 (+12.7%). | Positive | Position the client as the reliable Vietnamese supplier for goods previously bought from Thailand |
| O13 | Corporate gift items (logo caps, pens, notebooks, calendars) and menus have no public price in Cambodia, and almost nobody near the border searches for them (section 2) | Low | Quote them on request from a Khmer/English price sheet. Lead with printing, banners and decals, which people do search for. |

## 7. First 90 days (Bavet)

1. **Weeks 1–2: confirm the rules.**
   - Confirm with a Moc Bai customs broker that the 0% ATIGA rates in `tariffs.csv` still apply under AHTN 2022, and set up e-Form D issuance.
   - Confirm the export-only invoicing model and the withholding exposure with a Cambodian tax adviser.
2. **Weeks 2–4: build the presence.**
   - Khmer/English Facebook page and Telegram channel.
   - Google Business Profile at a Bavet pick-up point.
   - USD price list in Khmer and Chinese for the products that win on price in section 4: banners, decals, flyers, business cards, kitchen cabinets, wardrobes and printed cartons.
3. **Weeks 4–12: sell directly.**
   - Visit the purchasing offices of 20 Bavet SEZ factories (cartons, labels, safety signage, uniforms).
   - Visit 30 retail shops (signboards, furniture).
   - **KPIs:** 20 qualified leads, 5 quotes accepted, first repeat order by day 90.
4. **Decision gate at day 90.** Continue to wave 2 if at least 3 paying Bavet customers place repeat orders. Register a Cambodian entity only if installation revenue makes the 14% withholding costly.

## 8. Method notes and limitations

- **Maps data.** Collected in a logged-in browser session on 12 Dec 2026 (list view, `hl=en`), scrolled to the end of each list. The raw cards are in [`google_maps_raw.json`](../markets/cambodia_border/data/raw/google_maps_raw.json).
  - Phone numbers were not collected.
  - Relevance relies on Google's own business category, so a few misfiled shops remain, for example a market stall listed as a "Furniture store".
- **Town centres** come from OpenStreetMap. The Xa Mat gate uses Trapeang Phlong village as its location.
- **Distances** are road distances from the OSRM demo router. They exclude waiting time at the border, which is the same for every town crossing at Moc Bai but not for towns on other gates.
- **Census units differ**, which is why population is shown for context only and not scored. Chantrea's only available figure is from 1998.
- **The industry factor is a count of zones, not of tenants.** No source gives factories per zone. Some Open Development Cambodia points sit at the commune rather than the zone itself, and three Svay Rieng zones are approved but not yet built. Tbong Khmum has 25 factories at province level, so its towns may be under-scored here.
- **Tariffs** come from the ATIGA schedule in AHTN 2012 nomenclature (0% since 2018). The AHTN 2022 schedule and today's MFN rates could not be downloaded; the MFN rates shown are Cambodia's 2013 submission.
- **Keyword Planner** shows ranges only, so search totals are bands, not point estimates.
- **Google Trends** is a relative index. Province values are not comparable with Phase 1's Vietnamese provinces.
- **Facebook, TikTok and Telegram demand is not measured.** That is the natural next phase, given O1–O2.
