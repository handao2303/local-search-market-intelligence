"""Phase 2, step B0 - Tableau-ready extracts for the border market (title-case columns).

Output: markets/cambodia_border/tableau/
  border_town_scorecard.csv  one row per town
  border_town_factors.csv    one row per (town, factor): points for a stacked bar
  border_supply.csv          one row per (town, industry)
  border_obstacles.csv       one row per obstacle, with source
  border_trends.csv          Google Trends index for the border provinces and Phnom Penh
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
        "Population Year": r["population_year"], "Admin Unit": r["admin_unit"], "SEZ Count": r["sez_count"],
        "Maps Listings within Radius": r["maps_listings_in_radius"],
        "Km from Tay Ninh City": r["km_from_tay_ninh_hub"], "Nearest Gate": r["nearest_gate"],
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


if __name__ == "__main__":
    main()
