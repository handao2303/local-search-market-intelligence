"""Step P2 - Google Maps: who shows up, and how many results are actually local.

Input : data/raw/google_maps_raw.json (one record per result card per query, collected in the
        browser in list view, hl=vi)
Output: data/processed/google_maps_results.csv     one row per (query, business card)
        data/processed/google_maps_visibility.csv  one row per (industry, area, business)

Two judgements are applied to every card and are documented in docs/03_methodology.md:
  * located_province - which old province the business sits in, from its coordinates;
  * relevant         - whether the business really offers the industry's service.
Visibility score = sum(1/rank) over the industry's queries / number of queries x 100
(100 = ranked #1 on every query of the industry).
"""
import json
import re
from collections import defaultdict

from common import CFG, INDUSTRIES, PROCESSED, RAW, SERVICE_TO_INDUSTRY, SNAPSHOT, split_query, write_csv

CAT_OK = {i["name"]: i["maps_category_ok"] for i in INDUSTRIES}
NAME_OK = {i["name"]: i["name_ok"] for i in INDUSTRIES}
GENERIC = set(CFG["maps"]["generic_categories"])
EXCLUDED = CFG["maps"]["excluded_name_words"]


def relevant(industry, name, cat) -> bool:
    """Maps category matches the industry; for generic categories the name must match."""
    if industry not in CAT_OK:
        return False
    n, c = (name or "").lower(), (cat or "").lower()
    if any(x in n or x in c for x in EXCLUDED):
        return False
    if cat in GENERIC or cat.startswith("Xưởng"):
        return any(k in n for k in NAME_OK[industry])
    return any(k in c for k in CAT_OK[industry]) or any(k in n for k in NAME_OK[industry])


def clean_name(n: str) -> str:
    return re.split(r"\W?Đường liên kết", n or "")[0].strip()


def located(lat, lng) -> str:
    """Approximate old-province assignment from coordinates.

    MARKET-SPECIFIC: the border between old Tay Ninh and old Long An is approximated at
    latitude ~10.985, with longitude cut-offs that exclude Ho Chi Minh City and Binh Duong.
    Replace this function when the study is run for another market.
    """
    if lat is None:
        return "Unknown"
    if lat >= 10.985:
        if lng < (106.38 if lat > 11.15 else 106.47):
            return "Tay Ninh (old)"
        return "Other (HCMC/Binh Duong)"
    if lat >= 10.3 and (lng < 106.47 or (lat < 10.66 and lng < 106.80)):
        return "Long An (old)"
    return "Other (HCMC/Binh Duong)"


def main() -> None:
    raw = json.loads((RAW / "google_maps_raw.json").read_text(encoding="utf-8"))
    rows = []
    for r in raw:
        if r.get("err"):
            continue
        service, area = split_query(r["query"])
        industry = SERVICE_TO_INDUSTRY.get(service, "?")
        lat = float(r["lat"]) if r.get("lat") else None
        lng = float(r["lng"]) if r.get("lng") else None
        loc = located(lat, lng)
        rows.append({
            "query": r["query"], "service": service, "industry": industry, "search_area": area,
            "business": clean_name(r["name"]), "rank": r["rank"] if r["rank"] is not None else "",
            "sponsored": "Y" if r["sponsored"] else "N",
            "rating": r["rating"] or "", "reviews": r["reviews"] or "0",
            "gmaps_category": r["category"], "address": r["address"],
            "lat": lat or "", "lng": lng or "", "located_province": loc,
            "in_search_area": "Y" if loc == area else "N",
            "relevant": "Y" if relevant(industry, r["name"], r["category"]) else "N",
            "collected_date": SNAPSHOT, "source": "Google Maps search (hl=vi), list view",
        })
    write_csv(PROCESSED / "google_maps_results.csv", rows)

    queries_per = defaultdict(set)
    for r in rows:
        queries_per[(r["industry"], r["search_area"])].add(r["query"])

    agg = defaultdict(lambda: {"queries": set(), "ranks": [], "top3": 0, "top5": 0, "ads": 0})
    meta = {}
    for r in rows:
        if r["in_search_area"] != "Y" or r["relevant"] != "Y":
            continue
        key = (r["industry"], r["search_area"], r["business"])
        a = agg[key]
        a["queries"].add(r["service"])
        if r["sponsored"] == "Y":
            a["ads"] += 1
        else:
            rk = int(r["rank"])
            a["ranks"].append(rk)
            a["top3"] += rk <= 3
            a["top5"] += rk <= 5
        m = meta.setdefault(key, r)
        if int(r["reviews"] or 0) > int(m["reviews"] or 0):
            meta[key] = r

    vis = []
    for key, a in agg.items():
        ind, area, biz = key
        m = meta[key]
        nq = len(queries_per[(ind, area)])
        vis.append({
            "industry": ind, "search_area": area, "business": biz,
            "queries_appeared": len(a["queries"]), "industry_queries": nq,
            "services_appeared": "; ".join(sorted(a["queries"])),
            "top3_hits": a["top3"], "top5_hits": a["top5"],
            "best_rank": min(a["ranks"]) if a["ranks"] else "",
            "avg_rank": round(sum(a["ranks"]) / len(a["ranks"]), 1) if a["ranks"] else "",
            "sponsored_hits": a["ads"],
            "visibility_score": round(sum(1 / rk for rk in a["ranks"]) / nq * 100, 1) if a["ranks"] else 0,
            "rating": m["rating"], "reviews": m["reviews"], "gmaps_category": m["gmaps_category"],
            "address": m["address"], "lat": m["lat"], "lng": m["lng"], "collected_date": SNAPSHOT,
        })
    vis.sort(key=lambda v: (v["industry"], v["search_area"], -v["visibility_score"]))
    write_csv(PROCESSED / "google_maps_visibility.csv", vis)


if __name__ == "__main__":
    main()
