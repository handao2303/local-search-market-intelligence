"""Step B2 - Opportunity matrix: where should a local supplier compete first?

Answers the decision question of the study by combining two public signals per industry x area:
  * DEMAND  - Keyword Planner monthly searches in the province (sum of range upper bounds);
  * SUPPLY GAP - share of Google Maps results that are suppliers from OUTSIDE the searched area,
    i.e. buyers searching locally are being sent elsewhere.

Rule (decision D-07, thresholds in config/survey.toml [opportunity]):
  gap >= threshold and demand >= median  -> 1 - Enter now
  gap >= threshold and demand <  median  -> 2 - Build presence
  gap <  threshold and demand >= median  -> 3 - Compete on differentiation
  otherwise                              -> 4 - Monitor

If a confidential file data/internal/customers_by_industry.csv (columns: industry, customers)
exists, the client's current customer count is added as a third dimension; it is never committed.

Output: tableau/opportunity_matrix.csv (public) and tableau/internal/opportunity_matrix_internal.csv
"""
import statistics
from collections import defaultdict

from common import AREAS, CFG, INDUSTRIES, INTERNAL, PROCESSED, TABLEAU, read_csv, write_csv

GAP = CFG["opportunity"]["gap_threshold"]
SHORT = {"Wood Furniture": "Wood", "Packaging Printing": "Packaging", "Corporate Gifts": "Corporate",
         "Signage & Advertising": "Signage", "General Printing": "General"}


def area_code(label: str) -> str:
    return "".join(w[0] for w in label.replace("(old)", "").split()).upper()


def priority(gap: float, demand: int, median: float) -> str:
    if gap >= GAP:
        return "1 - Enter now" if demand >= median else "2 - Build presence"
    return "3 - Compete on differentiation" if demand >= median else "4 - Monitor"


def main() -> None:
    demand = defaultdict(int)
    cpc = defaultdict(int)
    for r in read_csv(PROCESSED / "keyword_planner_volume.csv"):
        if r["location"].startswith("Tay Ninh"):
            demand[r["category"]] += int(r["range_high"] or 0)
            cpc[r["category"]] = max(cpc[r["category"]], int(r["top_of_page_bid_high_vnd"] or 0))
    median = statistics.median(demand[i["name"]] for i in INDUSTRIES)

    total, outside = defaultdict(int), defaultdict(int)
    for r in read_csv(PROCESSED / "google_maps_results.csv"):
        key = (r["industry"], r["search_area"])
        total[key] += 1
        outside[key] += r["sponsored"] == "N" and r["in_search_area"] == "N"  # same rule as the Maps dashboard

    rows = []
    for ind in INDUSTRIES:
        for area in AREAS:
            key = (ind["name"], area["label"])
            if not total[key]:
                continue
            gap = round(outside[key] / total[key], 3)
            rows.append({"Industry": ind["name"], "Search Area": area["label"],
                         "Label": f"{SHORT.get(ind['name'], ind['name'])} · {area_code(area['label'])}",
                         "Market Search Volume (upper bound, /month)": demand[ind["name"]],
                         "Max CPC (VND)": cpc[ind["name"]],
                         "Out-of-province Share": gap,
                         "Priority": priority(gap, demand[ind["name"]], median)})
    rows.sort(key=lambda r: (r["Priority"], -r["Market Search Volume (upper bound, /month)"]))
    write_csv(TABLEAU / "opportunity_matrix.csv", rows)
    print(f"   demand median = {median}, gap threshold = {GAP:.0%}")
    for r in rows:
        print(f"   {r['Priority']:<32} {r['Label']:<14} demand {r['Market Search Volume (upper bound, /month)']:>5}"
              f"  gap {r['Out-of-province Share']:.0%}")

    internal = INTERNAL / "customers_by_industry.csv"
    if internal.exists():  # optional confidential overlay, written to a git-ignored folder
        cust = {r["industry"]: r["customers"] for r in read_csv(internal)}
        write_csv(TABLEAU / "internal" / "opportunity_matrix_internal.csv",
                  [{**r, "Client Customers (all areas)": cust.get(r["Industry"], "")} for r in rows])


if __name__ == "__main__":
    main()
