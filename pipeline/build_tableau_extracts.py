"""Step B1 - Build compact, presentation-ready extracts for the Tableau workbook.

Input : data/processed/*.csv
Output: tableau/*.csv (one file per dashboard need; column names are the labels shown in Tableau)
"""
import shutil
from collections import Counter, defaultdict

from common import AREAS, CFG, PLACES, PROCESSED, TABLEAU, maps_result_type, read_csv, write_csv

FALSE_PLACE_MATCHES = CFG["places"]["false_matches"]
# Words that do not make a phrase a brand name (used by the intent classifier below).
GENERIC_WORDS = {"cũ", "xưa", "gỗ", "nhựa", "inox", "nhôm", "đẹp", "thi", "công", "quảng", "cáo", "cuộn", "mdf",
                 "pallet", "nội", "thất", "giấy", "tân", "an", "đức", "hòa", "cần", "đước", "sắt", "đựng", "quần",
                 "áo", "thanh", "lý", "hiệu", "làm", "bảng", "đồ", "ly", "tủ", "in", "ấn", "decal", "ninh", "long",
                 "nón", "khám", "bệnh", "sổ", "nhãn", "tem", "gò", "dầu", "trảng", "bàng", "bến", "lức",
                 "văn", "phòng", "trang", "trí", "siêu", "thị", "that", "_", "ảnh", "thành"}


def maps_extracts() -> None:
    """Top 5 most visible businesses per industry x area, and where the organic Maps results sit.

    Since the July 2025 merger Tay Ninh and Long An are one province, so "outside the searched area" splits into
    the other half of the new province (100+ km away, but the same province) and Ho Chi Minh City / Binh Duong.
    Sponsored pins are left out so each area's bar adds up to 100% of organic results.
    """
    grp = defaultdict(list)
    for v in read_csv(PROCESSED / "google_maps_visibility.csv"):
        grp[(v["industry"], v["search_area"])].append(v)
    top = []
    for lst in grp.values():
        lst.sort(key=lambda v: (-float(v["visibility_score"]), -int(v["reviews"] or 0)))
        for i, v in enumerate(lst[:5], 1):
            top.append({"Industry": v["industry"], "Search Area": v["search_area"], "Rank": i,
                        "Business": v["business"][:60], "Visibility Score": v["visibility_score"],
                        "Queries Appeared": v["queries_appeared"], "Industry Queries": v["industry_queries"],
                        "Best Rank": v["best_rank"], "Avg Rank": v["avg_rank"], "Rating": v["rating"],
                        "Reviews": v["reviews"], "Google Maps Category": v["gmaps_category"],
                        "Latitude": v["lat"], "Longitude": v["lng"]})
    write_csv(TABLEAU / "maps_top_businesses.csv", top)

    mix = defaultdict(Counter)
    for r in read_csv(PROCESSED / "google_maps_results.csv"):
        if r["sponsored"] == "Y":
            continue
        b = maps_result_type(r)
        mix[(r["industry"], r["search_area"])][b] += 1
    rows = []
    for (ind, area), c in mix.items():
        tot = sum(c.values())
        for b, n in c.items():
            rows.append({"Industry": ind, "Search Area": area, "Result Type": b, "Results": n,
                         "Share": round(n / tot, 3)})
    write_csv(TABLEAU / "maps_result_quality.csv", rows)


def serp_extracts() -> None:
    """Who occupies Google Search page 1."""
    sg = defaultdict(list)
    for d in read_csv(PROCESSED / "google_serp_domains.csv"):
        sg[(d["industry"], d["search_area"])].append(d)
    top = []
    for lst in sg.values():
        lst.sort(key=lambda d: (-int(d["queries_appeared"]), -int(d["organic_top3"]), -int(d["local_pack_hits"])))
        for i, d in enumerate(lst[:6], 1):
            top.append({"Industry": d["industry"], "Search Area": d["search_area"], "Rank": i,
                        "Website / Brand": d["domain_or_brand"][:50], "Type": d["domain_type"],
                        "Queries Appeared": d["queries_appeared"], "Industry Queries": d["industry_queries"],
                        "Organic Top-3": d["organic_top3"], "Local Pack": d["local_pack_hits"], "Ads": d["ad_hits"]})
    write_csv(TABLEAU / "serp_top_sites.csv", top)

    serp = read_csv(PROCESSED / "google_serp_results.csv")
    mix = Counter((r["search_area"], r["domain_type"]) for r in serp if r["result_type"] == "organic")
    rows = [{"Search Area": a, "Type": t, "Organic Results": n} for (a, t), n in mix.items()]
    rows += [{"Search Area": a["label"], "Type": "Ads",
              "Organic Results": sum(1 for r in serp if r["search_area"] == a["label"] and r["result_type"].startswith("ad"))}
             for a in AREAS]
    write_csv(TABLEAU / "serp_result_types.csv", rows)


def demand_extract() -> None:
    """Demand ranking in the province joined with the nationwide range."""
    kp = read_csv(PROCESSED / "keyword_planner_volume.csv")
    vn = {r["keyword"]: r for r in kp if r["location"] == "Vietnam"}
    rows = []
    for r in kp:
        if not r["location"].startswith("Tay Ninh"):
            continue
        n = vn.get(r["keyword"], {})
        rows.append({"Demand Rank": r["demand_rank_tay_ninh"], "Keyword": r["keyword"], "Category": r["category"],
                     "Monthly Searches - Tay Ninh": r["avg_monthly_searches_range"],
                     "Upper Bound - Tay Ninh": r["range_high"] or 0,
                     "Monthly Searches - Vietnam": n.get("avg_monthly_searches_range", ""),
                     "Competition": r["competition"], "CPC Low (VND)": r["top_of_page_bid_low_vnd"],
                     "CPC High (VND)": r["top_of_page_bid_high_vnd"], "YoY": r["yoy_change"],
                     "3-Month Change": r["three_month_change"]})
    write_csv(TABLEAU / "demand_ranking.csv", rows)


def classify_intent(phrase: str, seed: str, place: str) -> str:
    if any(k in phrase for k in ["giá", "rẻ", "bao nhiêu"]):
        return "Price"
    if any(k in phrase for k in ["gần", "ở đâu", "cửa hàng", "xưởng", "showroom", "chợ", "cty", "công ty"]):
        return "Where to buy / supplier"
    seed_words = set(seed.split())
    middle = [w for w in phrase.replace(place, " ").split() if w not in seed_words]
    if middle and not set(middle) <= GENERIC_WORDS:
        return "Brand / business name"
    return "Product / service"


def local_phrases_extract() -> None:
    """Autocomplete phrases that contain a local place name, de-duplicated, with buyer intent."""
    seen, rows = set(), []
    for r in read_csv(PROCESSED / "google_autocomplete.csv"):
        s = r["suggestion"]
        if s in seen or not any(p in s for p in PLACES) or any(x in s for x in FALSE_PLACE_MATCHES):
            continue
        seen.add(s)
        place = next(p for p in PLACES if p in s)
        rows.append({"Category": r["category"], "Seed": r["seed"], "Suggestion": s, "Area": place.title(),
                     "Intent": classify_intent(s, r["seed"], place), "Autocomplete Rank": r["suggestion_rank"]})
    write_csv(TABLEAU / "local_search_phrases.csv", rows)


def trends_extracts() -> None:
    tm = read_csv(PROCESSED / "google_trends_monthly.csv")
    acc = defaultdict(list)
    for r in tm:
        acc[(r["region"], r["category"], r["keyword"], int(r["month"][5:7]))].append(float(r["interest_index"]))
    write_csv(TABLEAU / "seasonality_5y.csv",
              [{"Region": k[0], "Category": k[1], "Keyword": k[2], "Month": k[3],
                "Avg Interest (5y)": round(sum(v) / len(v), 1)} for k, v in acc.items()])
    write_csv(TABLEAU / "trends_monthly_5y.csv",
              [{"Region": r["region"], "Month": r["month"], "Keyword": r["keyword"], "Category": r["category"],
                "Interest": r["interest_index"]} for r in tm])
    rel = [r for r in read_csv(PROCESSED / "google_trends_related_queries.csv") if r["relevant"] == "Y"]
    write_csv(TABLEAU / "trends_related_queries.csv",
              [{"Category": r["category"], "Seed": r["seed"], "Region": r["region"], "List": r["list"],
                "Rank": r["rank"], "Query": r["query"], "Value": r["value"]} for r in rel])


def main() -> None:
    maps_extracts()
    serp_extracts()
    demand_extract()
    local_phrases_extract()
    trends_extracts()
    shutil.copyfile(PROCESSED / "price_reference_local.csv", TABLEAU / "price_reference_local.csv")
    print("  copied price_reference_local.csv")


if __name__ == "__main__":
    main()
