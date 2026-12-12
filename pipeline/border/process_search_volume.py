"""Phase 2, step S0 - Keyword Planner search volume for the border provinces, with a benchmark.

Inputs : raw/keyword_planner_kh.csv  (Google Ads Keyword Planner, "Get search volume", collected in a
                                      browser session; one run per location, same 36 keywords)
         raw/google_ads_reach.csv     (users Google can reach in each location, from the same tool)
Output : processed/search_volume_kh.csv  one row per (location, industry)

An account without ad spend sees volume buckets ("10 - 100"), not exact numbers, so every total is
a low-high band: the sum of the bucket bounds. A dash means Google has no data for the keyword in
that location (every Khmer-script keyword, everywhere). Searches per 10,000 reachable users puts a
province of 70,000 users and a country of 6 million on one scale.
"""
from collections import defaultdict

from bcommon import CFG, PROCESSED, RAW, SNAPSHOT, read_csv, write_csv

BUCKETS = {"0 – 10": (0, 10), "10 – 100": (10, 100), "100 – 1K": (100, 1000), "1K – 10K": (1000, 10000),
           "10K – 100K": (10000, 100000), "100K – 1M": (100000, 1000000)}
LOCATIONS = {  # location_key in the raw file -> (label, reach row: location, location_type)
    "Svay Rieng": ("Svay Rieng", ("Svay Rieng", "province")),
    "Tbong Khmum": ("Tbong Khmum", ("Tbong Khmum", "province")),
    "Kampong Cham": ("Kampong Cham", ("Kampong Cham", "province")),
    "Cambodia": ("Cambodia (country)", ("Cambodia", "country")),
    "Tay Ninh (VN benchmark)": ("Tay Ninh, Vietnam (benchmark)", ("Tay Ninh", "province")),
}


def script(keyword: str) -> str:
    if any("\u1780" <= ch <= "\u17ff" for ch in keyword):
        return "Khmer"
    if any(ord(ch) > 127 for ch in keyword) or keyword in {"in ấn", "bao bì"}:
        return "Vietnamese"
    return "English"


def main() -> None:
    industry_of = {k: ind for ind, kws in CFG["keyword_planner"]["industry"].items() for k in kws}
    reach = {(r["location"], r["location_type"]): int(r["reach_users"]) for r in read_csv(RAW / "google_ads_reach.csv")}
    agg = defaultdict(lambda: {"kw": 0, "with_data": 0, "lo": 0, "hi": 0, "en_hi": 0, "vi_hi": 0, "km_with_data": 0})
    for r in read_csv(RAW / "keyword_planner_kh.csv"):
        ind = industry_of.get(r["keyword"])
        if ind is None:
            raise SystemExit(f"keyword not mapped to an industry in config.toml: {r['keyword']!r}")
        a = agg[(r["location_key"], ind)]
        a["kw"] += 1
        band = BUCKETS.get(r["avg_monthly_searches"])
        if band is None:
            continue
        lo, hi = band
        a["with_data"] += 1
        a["lo"] += lo
        a["hi"] += hi
        lang = script(r["keyword"])
        a["en_hi" if lang == "English" else "vi_hi" if lang == "Vietnamese" else "km_with_data"] += hi if lang != "Khmer" else 1
    rows = []
    for key, (label, rkey) in LOCATIONS.items():
        users = reach[rkey]
        for ind in CFG["keyword_planner"]["industry"]:
            a = agg[(key, ind)]
            rows.append({
                "location": label, "industry": ind, "keywords": a["kw"], "keywords_with_data": a["with_data"],
                "monthly_searches_low": a["lo"], "monthly_searches_high": a["hi"],
                "english_high": a["en_hi"], "vietnamese_high": a["vi_hi"], "khmer_keywords_with_data": a["km_with_data"],
                "reach_users": users,
                "searches_per_10k_users_low": round(a["lo"] / users * 10000, 1),
                "searches_per_10k_users_high": round(a["hi"] / users * 10000, 1),
                "period": "Dec 2025 - Nov 2026", "collected_date": SNAPSHOT,
            })
    write_csv(PROCESSED / "search_volume_kh.csv", rows)


if __name__ == "__main__":
    main()
