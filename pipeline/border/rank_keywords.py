"""Phase 2, step S0b - rank what people search near the border: by keyword and by product.

Inputs : raw/keyword_planner_kh.csv        (36 service keywords, 12 Dec 2026)
         raw/keyword_planner_kh_items.csv  (24 product keywords the manager named: caps, pens, notebooks,
                                            mugs, calendars, menus, backdrops, decals...; 13 Dec 2026)
         config.toml [keyword_planner.industry] and [keyword_planner.item]
Outputs: processed/keyword_ranking_kh.csv  one row per keyword, ranked
         processed/item_demand_kh.csv      one row per product, ranked

Border demand = the three border provinces together (Svay Rieng + Tbong Khmum + Kampong Cham). Keyword
Planner shows ranges to an account without ad spend, so a keyword's demand is a band: the sum of the
bucket bounds over the three provinces. Ranking order: border upper bound, then border lower bound,
then the whole of Cambodia, then the Tay Ninh benchmark. A dash ("no data") counts as zero.

A product's demand is the band of its best keyword (not the sum: a product with more keyword variants
should not rank higher only because it was probed more often); the sum is kept as a second column.
"""
from collections import defaultdict

from bcommon import CFG, PROCESSED, RAW, read_csv, write_csv
from process_search_volume import BUCKETS, script

BORDER = ["Svay Rieng", "Tbong Khmum", "Kampong Cham"]
OTHER = {"Cambodia": "cambodia", "Tay Ninh (VN benchmark)": "tay_ninh_benchmark"}
COL = {"Svay Rieng": "svay_rieng", "Tbong Khmum": "tbong_khmum", "Kampong Cham": "kampong_cham", **OTHER}
VIETNAMESE_ASCII = {"in ly"}  # Vietnamese keywords written without diacritics-bearing letters
FILES = {"keyword_planner_kh.csv": "2026-12-12", "keyword_planner_kh_items.csv": "2026-12-13"}


def band(text: str) -> tuple[int, int]:
    return BUCKETS.get(text, (0, 0))


def main() -> None:
    industry_of = {k: ind for ind, kws in CFG["keyword_planner"]["industry"].items() for k in kws}
    item_of = {k: item for item, kws in CFG["keyword_planner"]["item"].items() for k in kws}
    kw: dict[str, dict] = {}
    for fname, collected in FILES.items():
        for r in read_csv(RAW / fname):
            k = r["keyword"]
            if k not in industry_of or k not in item_of:
                raise SystemExit(f"keyword not mapped in config.toml [keyword_planner]: {k!r}")
            row = kw.setdefault(k, {"keyword": k, "language": "Vietnamese" if k in VIETNAMESE_ASCII else script(k), "industry": industry_of[k], "item": item_of[k],
                                    "collected": collected})
            row[COL[r["location_key"]]] = r["avg_monthly_searches"]
            if r["location_key"] == "Cambodia":
                row["competition_cambodia"] = r["competition"]
    rows = []
    for r in kw.values():
        lo = sum(band(r.get(COL[p], "—"))[0] for p in BORDER)
        hi = sum(band(r.get(COL[p], "—"))[1] for p in BORDER)
        r["border_provinces_with_data"] = sum(r.get(COL[p], "—") in BUCKETS for p in BORDER)
        r["border_searches_low"], r["border_searches_high"] = lo, hi
        r["_key"] = (-hi, -lo, -band(r.get("cambodia", "—"))[1], -band(r.get("tay_ninh_benchmark", "—"))[1], r["keyword"])
        rows.append(r)
    rows.sort(key=lambda r: r["_key"])
    cols = ["rank", "keyword", "language", "industry", "item", "svay_rieng", "tbong_khmum", "kampong_cham",
            "border_provinces_with_data", "border_searches_low", "border_searches_high", "cambodia", "competition_cambodia",
            "tay_ninh_benchmark", "collected"]
    out = [{**{c: r.get(c, "—") for c in cols}, "rank": i} for i, r in enumerate(rows, 1)]
    write_csv(PROCESSED / "keyword_ranking_kh.csv", out)

    items: dict[str, list] = defaultdict(list)
    for r in rows:
        items[r["item"]].append(r)
    agg = []
    for item, rs in items.items():
        best = min(rs, key=lambda r: r["_key"])
        agg.append({
            "item": item, "industry": best["industry"], "keywords": len(rs),
            "best_keyword": best["keyword"],
            "border_searches_low": best["border_searches_low"], "border_searches_high": best["border_searches_high"],
            "border_searches_high_all_keywords": sum(r["border_searches_high"] for r in rs),
            "cambodia_high_best": max(band(r.get("cambodia", "—"))[1] for r in rs),
            "tay_ninh_high_best": max(band(r.get("tay_ninh_benchmark", "—"))[1] for r in rs),
            "_key": (best["_key"][0], -sum(r["border_searches_high"] for r in rs), best["_key"][2], best["_key"][3], item),
        })
    agg.sort(key=lambda a: a["_key"])
    write_csv(PROCESSED / "item_demand_kh.csv",
              [{"rank": i, **{k: v for k, v in a.items() if k != "_key"}} for i, a in enumerate(agg, 1)])


if __name__ == "__main__":
    main()
