"""Step C3 - Google Trends interest over 5 years for one benchmark keyword per industry.

All benchmark keywords are compared in ONE request per geography, so the 0-100 index is
comparable across industries. Weekly points are averaged to months.
Output: data/processed/google_trends_monthly.csv
"""
import datetime
import time
from collections import defaultdict

from common import AREAS, CFG, INDUSTRIES, PROCESSED, SNAPSHOT, write_csv
from trends_client import explore, widget

KWS = [ind["trends_benchmark"] for ind in INDUSTRIES]
GROUP = {ind["trends_benchmark"]: ind["name"] for ind in INDUSTRIES}
GEOS = {CFG["survey"]["country"].upper(): "Vietnam", **{a["trends_geo"]: a["label"] for a in AREAS}}


def main() -> None:
    rows = []
    for geo, gname in GEOS.items():
        widgets = explore([{"keyword": k, "geo": geo, "time": "today 5-y"} for k in KWS])
        w = next(x for x in widgets if x["id"] == "TIMESERIES")
        month = defaultdict(lambda: defaultdict(list))
        for p in widget("multiline", w)["default"]["timelineData"]:
            m = datetime.datetime.fromtimestamp(int(p["time"]), datetime.UTC).strftime("%Y-%m-01")
            for k, v in zip(KWS, p["value"]):
                month[m][k].append(v)
        for m in sorted(month):
            for k in KWS:
                vals = month[m][k]
                rows.append({"geo": geo, "region": gname, "month": m, "keyword": k, "category": GROUP[k],
                             "interest_index": round(sum(vals) / len(vals), 1), "weeks_in_month": len(vals),
                             "collected_date": SNAPSHOT,
                             "source": f"Google Trends, {len(KWS)} keywords compared together, weekly averaged to month"})
        print("  ", geo, "ok", len(month), "months")
        time.sleep(3)
    write_csv(PROCESSED / "google_trends_monthly.csv", rows)


if __name__ == "__main__":
    main()
