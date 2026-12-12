"""Phase 2, step S1 - Rank the candidate border towns with a transparent weighted score.

Inputs : raw/town_profiles.csv, raw/border_gates.csv, processed/maps_results.csv,
         processed/town_industry_supply.csv, processed/trends_province_index.csv
Output : data/processed/town_scorecard.csv

Five factors, each scaled 0-1 across the candidate towns (min-max), weighted by config:
  market_size     log(commercial density): distinct Google Maps listings of any kind within the
                  radius, across all five queries. Census units differ (rural district vs
                  municipality), so the same-radius Maps count is the comparable measure;
                  population is reported for context only.
  economic_engine number of special economic zones (industrial buyers of packaging, labels,
                  signage)
  access          straight-line km from the Tay Ninh hub (closer = higher)
  supply_gap      mean share of Maps cards that are not a local, relevant supplier, across the
                  five industries (higher = more room)
  digital_signal  mean Google Trends index of the province for the English keywords
score = 100 x sum(weight x factor). A sensitivity column re-ranks with equal weights.
"""
import math
from collections import defaultdict
from statistics import mean

from bcommon import CFG, INDUSTRIES, PROCESSED, RAW, SNAPSHOT, TOWNS, km, minmax, read_csv, write_csv

W = CFG["score"]["weights"]
FACTORS = ["market_size", "economic_engine", "access", "supply_gap", "digital_signal"]


def rank(scores: dict) -> dict:
    order = sorted(scores, key=lambda t: -scores[t])
    return {t: i + 1 for i, t in enumerate(order)}


def main() -> None:
    assert abs(sum(W.values()) - 1) < 1e-9, "score weights must sum to 1"
    prof = {r["town"]: r for r in read_csv(RAW / "town_profiles.csv")}
    gates = [g for g in read_csv(RAW / "border_gates.csv") if g["lat"]]
    supply = read_csv(PROCESSED / "town_industry_supply.csv")
    maps = read_csv(PROCESSED / "maps_results.csv")
    trends = read_csv(PROCESSED / "trends_province_index.csv")
    hub = CFG["survey"]["hub"]

    listings = defaultdict(set)
    for r in maps:
        if r["within_radius"] == "Y":
            listings[r["town"]].add(r["business"])
    suppliers = defaultdict(int)
    gaps = defaultdict(list)
    open_ind = defaultdict(list)
    for r in supply:
        n = int(r["local_relevant_suppliers"])
        suppliers[r["town"]] += n
        gaps[r["town"]].append(float(r["supply_gap"]))
        if n <= 1:
            open_ind[r["town"]].append(r["industry"])
    geo_idx = defaultdict(list)
    for r in trends:
        if r["language"] == "English":
            geo_idx[r["geo"]].append(float(r["interest_index"]))

    names = [t["name"] for t in TOWNS]
    pop = {t: int(prof[t]["population"]) for t in names}
    raw = {
        "density": {t: len(listings[t]) for t in names},
        "sez": {t: int(prof[t]["sez_count"]) for t in names},
        "gap": {t: mean(gaps[t]) for t in names},
        "hub_km": {t["name"]: km(hub["lat"], hub["lng"], t["lat"], t["lng"]) for t in TOWNS},
        "trends": {t["name"]: mean(geo_idx.get(t["trends_geo"], [0])) for t in TOWNS},
    }
    f = {
        "market_size": minmax({t: math.log(raw["density"][t]) for t in names}),
        "economic_engine": minmax(raw["sez"]),
        "access": minmax(raw["hub_km"], invert=True),
        "supply_gap": minmax(raw["gap"]),
        "digital_signal": minmax(raw["trends"]),
    }
    score = {t: 100 * sum(W[k] * f[k][t] for k in FACTORS) for t in names}
    equal = {t: 100 * mean(f[k][t] for k in FACTORS) for t in names}
    rk, rk_eq = rank(score), rank(equal)

    rows = []
    for t in TOWNS:
        n = t["name"]
        gate = min(gates, key=lambda g: km(t["lat"], t["lng"], float(g["lat"]), float(g["lng"])))
        rows.append({
            "rank": rk[n], "town": n, "province": t["province"], "score": round(score[n], 1),
            **{f"{k}_contribution": round(100 * W[k] * f[k][n], 1) for k in FACTORS},
            "population": pop[n], "population_year": prof[n]["population_year"],
            "admin_unit": prof[n]["admin_unit"], "sez_count": raw["sez"][n],
            "maps_listings_in_radius": raw["density"][n],
            "km_from_tay_ninh_hub": round(raw["hub_km"][n], 1),
            "nearest_gate": f"{gate['gate_vn']} - {gate['gate_kh']} ({gate['type']})",
            "km_to_nearest_gate": round(km(t["lat"], t["lng"], float(gate["lat"]), float(gate["lng"])), 1),
            "relevant_local_suppliers": suppliers[n],
            "mean_supply_gap": round(raw["gap"][n], 3),
            "province_trends_index": round(raw["trends"][n], 1),
            "open_industries": "; ".join(i for i in (x["name"] for x in INDUSTRIES) if i in open_ind[n]),
            "rank_equal_weights": rk_eq[n], "economy_note": prof[n]["economy_note"],
            "collected_date": SNAPSHOT,
        })
    rows.sort(key=lambda r: r["rank"])
    write_csv(PROCESSED / "town_scorecard.csv", rows)


if __name__ == "__main__":
    main()
