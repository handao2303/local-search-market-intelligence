"""Step P3 - Google Search page 1: which websites, Facebook pages, directories and ads rank.

Input : data/raw/google_serp_raw.json (collected in the browser, hl=vi, gl=vn, searcher in Tay Ninh)
Output: data/processed/google_serp_results.csv  one row per result (organic / local pack / ad)
        data/processed/google_serp_domains.csv  per industry & area: which domains/brands appear most
"""
import json
from collections import defaultdict

from common import CFG, PROCESSED, RAW, SERVICE_TO_INDUSTRY, SNAPSHOT, split_query, write_csv

PLATFORM = CFG["serp"]["platforms"]


def main() -> None:
    raw = json.loads((RAW / "google_serp_raw.json").read_text(encoding="utf-8"))
    rows = []
    for r in raw:
        if r.get("type") == "CAPTCHA":
            continue
        service, area = split_query(r["q"])
        d = r.get("domain", "")
        rows.append({"query": r["q"], "service": service, "industry": SERVICE_TO_INDUSTRY.get(service, "?"),
                     "search_area": area, "result_type": r["type"], "position": r["pos"], "title": r["title"],
                     "domain": d,
                     "domain_type": PLATFORM.get(d, "Business website" if d else "Google Business Profile"),
                     "collected_date": SNAPSHOT,
                     "source": "Google Search (hl=vi, gl=vn, searcher location: Tay Ninh)"})
    write_csv(PROCESSED / "google_serp_results.csv", rows)

    agg = defaultdict(lambda: {"q": set(), "pos": [], "top3": 0, "ads": 0, "local": 0, "titles": set()})
    for r in rows:
        k = (r["industry"], r["search_area"], r["domain"] or r["title"], r["domain_type"])
        a = agg[k]
        a["q"].add(r["service"])
        a["titles"].add(r["title"][:60])
        if r["result_type"] == "organic":
            a["pos"].append(r["position"])
            a["top3"] += r["position"] <= 3
        elif r["result_type"].startswith("ad"):
            a["ads"] += 1
        else:
            a["local"] += 1
    nq = defaultdict(set)
    for r in rows:
        nq[(r["industry"], r["search_area"])].add(r["service"])

    out = [{"industry": ind, "search_area": area, "domain_or_brand": name, "domain_type": dtype,
            "queries_appeared": len(a["q"]), "industry_queries": len(nq[(ind, area)]),
            "organic_hits": len(a["pos"]), "organic_top3": a["top3"],
            "best_organic_pos": min(a["pos"]) if a["pos"] else "",
            "local_pack_hits": a["local"], "ad_hits": a["ads"],
            "example_title": sorted(a["titles"])[0], "collected_date": SNAPSHOT}
           for (ind, area, name, dtype), a in agg.items()]
    out.sort(key=lambda o: (o["industry"], o["search_area"], -o["queries_appeared"], -o["organic_top3"]))
    write_csv(PROCESSED / "google_serp_domains.csv", out)


if __name__ == "__main__":
    main()
