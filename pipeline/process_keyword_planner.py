"""Step P1 - Clean Google Ads Keyword Planner exports ('Get search volume').

Input : data/raw/keyword_planner_raw.json (rows copied from the Keyword Planner table for two
        locations: the country, and the new Tay Ninh province = former Tay Ninh + former Long An)
Output: data/processed/keyword_planner_volume.csv

The account has no active spend, so Google shows volume RANGES only (10-100, 100-1K ...).
We keep both bounds and rank demand by the upper bound, with the top-of-page bid (a proxy for
commercial value) as tie-breaker.
"""
import json
import re

from common import AREAS, PROCESSED, RAW, SNAPSHOT, classify_keyword, write_csv

RANGE = {"0 – 10": (0, 10), "10 – 100": (10, 100), "100 – 1K": (100, 1000), "1K – 10K": (1000, 10000),
         "10K – 100K": (10000, 100000), "100K – 1M": (100000, 1000000)}
LOCATIONS = (("TN", "Tay Ninh province (new, incl. former Long An)"), ("VN", "Vietnam"))


def money(s: str):
    s = re.sub(r"[^\d]", "", s or "")
    return int(s) if s else ""


def main() -> None:
    raw = json.loads((RAW / "keyword_planner_raw.json").read_text(encoding="utf-8"))
    rows = []
    for loc_key, loc_name in LOCATIONS:
        for c in raw[loc_key]:
            c = c + [""] * (8 - len(c))
            kw, vol, m3, yoy, comp, _, bid_lo, bid_hi = c[:8]
            lo, hi = RANGE.get(vol, ("", ""))
            rows.append({
                "location": loc_name, "keyword": kw, "category": classify_keyword(kw),
                "local_modifier": "Y" if any(a["suffix"] in kw for a in AREAS) else "N",
                "avg_monthly_searches_range": vol, "range_low": lo, "range_high": hi,
                "three_month_change": m3, "yoy_change": yoy, "competition": comp if comp != "—" else "",
                "top_of_page_bid_low_vnd": money(bid_lo), "top_of_page_bid_high_vnd": money(bid_hi),
                "period": "Dec 2025 - Nov 2026", "collected_date": SNAPSHOT,
                "source": "Google Ads Keyword Planner - Get search volume",
            })

    local = [r for r in rows if r["location"].startswith("Tay Ninh")]
    local.sort(key=lambda r: (-(r["range_high"] or 0), -(r["top_of_page_bid_high_vnd"] or 0)))
    for i, r in enumerate(local, 1):
        r["demand_rank_tay_ninh"] = i
    for r in rows:
        r.setdefault("demand_rank_tay_ninh", "")
    write_csv(PROCESSED / "keyword_planner_volume.csv", rows)


if __name__ == "__main__":
    main()
