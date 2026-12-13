"""Phase 2, step B0 - Tableau-ready extracts for the border market (title-case columns).

Output: markets/cambodia_border/tableau/
  border_town_scorecard.csv  one row per town (SEZ Count = zones within config sez_radius_km)
  border_town_factors.csv    one row per (town, factor): points for a stacked bar
  border_supply.csv          one row per (town, industry)
  border_obstacles.csv       one row per obstacle, with source
  border_trends.csv          Google Trends index for the border provinces and Phnom Penh
  border_prices.csv          one row per product: Cambodian price vs landed Tay Ninh price
  border_search_volume.csv   Keyword Planner volume band per (location, industry)
  border_item_demand.csv     products ranked by search demand in the three border provinces
  border_keyword_ranking.csv keywords ranked by search demand in the three border provinces
"""
from bcommon import CFG, MARKET, PROCESSED, RAW, read_csv, write_csv

OUT = MARKET / "tableau"
FACTORS = [("market_size", "Commercial size"), ("economic_engine", "Industrial zones"),
           ("access", "Access from Tay Ninh"), ("supply_gap", "Supply gap"), ("digital_signal", "Search signal")]
PROVINCES = {"KH-20": "Svay Rieng", "KH-25": "Tbong Khmum", "KH-3": "Kampong Cham", "KH-12": "Phnom Penh"}


def main() -> None:
    score = read_csv(PROCESSED / "town_scorecard.csv")
    rank = {r["town"]: int(r["rank"]) for r in score}
    w = CFG["score"]["weights"]
    write_csv(OUT / "border_town_scorecard.csv", [{
        "Rank": r["rank"], "Town": r["town"], "Province": r["province"], "Score": r["score"],
        "Rank (equal weights)": r["rank_equal_weights"], "Population": r["population"],
        "Population Year": r["population_year"], "Admin Unit": r["admin_unit"], "SEZ Count": r["sez_within_radius"],
        "Maps Listings within Radius": r["maps_listings_in_radius"],
        "Km from Tay Ninh City": r["km_from_tay_ninh_hub"], "Road Km from Tay Ninh City": r["road_km_from_hub"],
        "Drive Minutes from Tay Ninh City": r["drive_minutes_from_hub"], "Nearest Gate": r["nearest_gate"],
        "Km to Nearest Gate": r["km_to_nearest_gate"], "Relevant Local Suppliers": r["relevant_local_suppliers"],
        "Mean Supply Gap": r["mean_supply_gap"], "Province Trends Index": r["province_trends_index"],
        "Open Industries": r["open_industries"], "Economy Note": r["economy_note"],
    } for r in score])
    write_csv(OUT / "border_town_factors.csv", [{
        "Town": r["town"], "Rank": r["rank"], "Factor": label, "Factor Order": i + 1,
        "Points": r[f"{key}_contribution"], "Max Points": round(w[key] * 100, 1),
    } for r in score for i, (key, label) in enumerate(FACTORS)])
    write_csv(OUT / "border_supply.csv", [{
        "Town": r["town"], "Town Rank": rank[r["town"]], "Industry": r["industry"],
        "Local Suppliers": r["local_relevant_suppliers"],
        "Vietnamese-named Suppliers": r["vietnamese_named_suppliers"], "Supply Gap": r["supply_gap"],
        "Maps Cards": r["maps_cards"], "Top Local Supplier": r["top_local_supplier"],
        "Top Supplier Reviews": r["top_supplier_reviews"],
    } for r in read_csv(PROCESSED / "town_industry_supply.csv")])
    write_csv(OUT / "border_obstacles.csv", [{
        "ID": r["id"], "Order": i + 1, "Area": r["area"], "Obstacle": r["obstacle"], "Evidence": r["evidence"],
        "Impact": r["impact"], "Mitigation": r["mitigation"], "Source": r["source_url"], "Source Year": r["source_year"],
    } for i, r in enumerate(read_csv(RAW / "obstacles.csv"))])
    write_csv(OUT / "border_trends.csv", [{
        "Industry": r["industry"], "Keyword": r["keyword"], "Language": r["language"],
        "Province": PROVINCES[r["geo"]], "Interest Index": r["interest_index"],
    } for r in read_csv(PROCESSED / "trends_province_index.csv") if r["geo"] in PROVINCES])
    write_csv(OUT / "border_prices.csv", [{
        "Order": i + 1, "Industry": r["industry"], "Product": r["product"], "Unit": r["unit"], "HS Code": r["hs_code"],
        "Cambodia Price Low": r["kh_price_low"], "Cambodia Price High": r["kh_price_high"],
        "Cambodia Price Mid": r["kh_price_mid"], "Tay Ninh Price Mid USD": r["vn_price_mid"],
        "Landed with Form D": r["landed_with_form_d"], "Landed without Form D": r["landed_without_form_d"],
        "Price Gap %": r["price_gap_pct"], "Price Gap without Form D %": r["price_gap_without_form_d_pct"],
        "Verdict": r["verdict"], "MFN Duty %": r["mfn_duty_pct"],
    } for i, r in enumerate(read_csv(PROCESSED / "price_competitiveness.csv"))])
    write_csv(OUT / "border_search_volume.csv", [{
        "Location": r["location"], "Industry": r["industry"], "Searches Low": r["monthly_searches_low"],
        "Searches High": r["monthly_searches_high"],
        "Searches Mid": (int(r["monthly_searches_low"]) + int(r["monthly_searches_high"])) / 2,
        "Keywords with Data": r["keywords_with_data"], "Google Reach Users": r["reach_users"],
        "Per 10k Users Low": r["searches_per_10k_users_low"], "Per 10k Users High": r["searches_per_10k_users_high"],
    } for r in read_csv(PROCESSED / "search_volume_kh.csv")])
    write_csv(OUT / "border_item_demand.csv", [{
        "Rank": r["rank"], "Product": r["item"], "Industry": r["industry"], "Best Keyword": r["best_keyword"],
        "Border Searches Low": r["border_searches_low"], "Border Searches High": r["border_searches_high"],
        "Border Searches Mid": (int(r["border_searches_low"]) + int(r["border_searches_high"])) / 2,
        "Cambodia High": r["cambodia_high_best"], "Tay Ninh High": r["tay_ninh_high_best"], "Keywords": r["keywords"],
    } for r in read_csv(PROCESSED / "item_demand_kh.csv")])
    write_csv(OUT / "border_keyword_ranking.csv", [{
        "Rank": r["rank"], "Keyword": r["keyword"], "Language": r["language"], "Industry": r["industry"], "Product": r["item"],
        "Svay Rieng": r["svay_rieng"], "Tbong Khmum": r["tbong_khmum"], "Kampong Cham": r["kampong_cham"],
        "Border Searches Low": r["border_searches_low"], "Border Searches High": r["border_searches_high"],
        "Cambodia": r["cambodia"], "Tay Ninh": r["tay_ninh_benchmark"],
    } for r in read_csv(PROCESSED / "keyword_ranking_kh.csv")])


if __name__ == "__main__":
    main()
