"""Phase 2, step P1 - Google Maps supply around each border town.

Input : markets/cambodia_border/data/raw/google_maps_raw.json
        (one record per result card; query "<industry query> near <town>, Cambodia", hl=en)
Output: data/processed/maps_results.csv        one row per card, with distance and relevance
        data/processed/town_industry_supply.csv one row per (town, industry)

A card counts as local supply when the business is within `radius_km` of the town centre and
its Maps category (or, for generic categories, its name) matches the industry. Each business is
counted once per town and industry. When few local suppliers exist, Google pads the list with
far-away or unrelated businesses, so the supply gap is the share of cards that are NOT a local,
relevant supplier (phase 1 used the share outside the province; here unrelated local shops are
common too, so they count as gap).
"""
import json
import re
from collections import defaultdict

from bcommon import CFG, INDUSTRIES, PROCESSED, QUERY_TO_INDUSTRY, RAW, SNAPSHOT, TOWNS, km, write_csv

RADIUS = CFG["maps"]["radius_km"]
GENERIC = set(CFG["maps"]["generic_categories"]) | {"Open"}  # "Open" = card shows hours, no category
CAT_OK = {i["name"]: i["category_ok"] for i in INDUSTRIES}
NAME_OK = {i["name"]: i["name_ok"] for i in INDUSTRIES}
TOWN = {t["name"]: t for t in TOWNS}
VIETNAMESE = re.compile(r"[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", re.I)


def relevant(industry: str, name: str, category: str) -> bool:
    n, c = (name or "").lower(), (category or "").lower()
    name_hit = any(k.lower() in n for k in NAME_OK[industry])
    if category in GENERIC:
        return name_hit
    return any(k in c for k in CAT_OK[industry]) or name_hit


def main() -> None:
    raw = json.loads((RAW / "google_maps_raw.json").read_text(encoding="utf-8"))
    rows = []
    for r in raw:
        t = TOWN[r["town"]]
        industry = QUERY_TO_INDUSTRY[r["service"]]
        d = km(t["lat"], t["lng"], r["lat"], r["lng"])
        rows.append({
            "town": r["town"], "industry": industry, "query": r["query"], "rank": r["rank"],
            "sponsored": "Y" if r["sponsored"] else "N", "business": r["name"],
            "rating": r["rating"] or "", "reviews": r["reviews"] if r["reviews"] is not None else "",
            "gmaps_category": r["category"], "lat": r["lat"], "lng": r["lng"],
            "distance_km": round(d, 1), "within_radius": "Y" if d <= RADIUS else "N",
            "relevant": "Y" if relevant(industry, r["name"], r["category"]) else "N",
            "vietnamese_name": "Y" if VIETNAMESE.search(r["name"] or "") else "N",
            "collected_date": SNAPSHOT, "source": "Google Maps search (hl=en), list view",
        })
    write_csv(PROCESSED / "maps_results.csv", rows)

    agg = defaultdict(lambda: {"cards": 0, "outside": 0, "local_relevant": 0, "biz": {}})
    for r in rows:
        a = agg[(r["town"], r["industry"])]
        a["cards"] += 1
        a["outside"] += r["within_radius"] == "N"
        if r["within_radius"] == "Y" and r["relevant"] == "Y":
            a["local_relevant"] += 1
            a["biz"].setdefault(r["business"], r)
    out = []
    for t in TOWNS:
        for ind in INDUSTRIES:
            a = agg[(t["name"], ind["name"])]
            biz = list(a["biz"].values())
            top = max(biz, key=lambda b: int(b["reviews"] or 0), default=None)
            out.append({
                "town": t["name"], "industry": ind["name"], "maps_cards": a["cards"],
                "cards_outside_radius": a["outside"],
                "supply_gap": round(1 - a["local_relevant"] / a["cards"], 3) if a["cards"] else "",
                "local_relevant_suppliers": len(biz),
                "local_reviews_total": sum(int(b["reviews"] or 0) for b in biz),
                "vietnamese_named_suppliers": sum(b["vietnamese_name"] == "Y" for b in biz),
                "top_local_supplier": top["business"] if top else "",
                "top_supplier_reviews": top["reviews"] if top else "",
                "radius_km": RADIUS, "collected_date": SNAPSHOT,
            })
    write_csv(PROCESSED / "town_industry_supply.csv", out)


if __name__ == "__main__":
    main()
