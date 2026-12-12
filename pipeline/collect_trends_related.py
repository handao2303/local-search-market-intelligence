"""Step C2 - Google Trends related queries (Top / Rising) per seed and per area, past 12 months.

Low-volume seeds return nothing at province level; they are recorded as 'no data' because
"too few searches to measure" is itself a finding.
Output: data/processed/google_trends_related_queries.csv
"""
import time

from common import AREAS, INDUSTRIES, PROCESSED, SNAPSHOT, write_csv
from trends_client import explore, widget

# Off-topic or spam queries that Trends returns because of loose matching.
NOISE = ["nangcuc", "gocdidong", "satanophany", "trọng sinh", "unilever", "cuộc sống", "đảng viên", "quà tặng cuộc"]


def related(kw: str, geo: str):
    for w in explore([{"keyword": kw, "geo": geo, "time": "today 12-m"}]):
        if w["id"] == "RELATED_QUERIES":
            rl = widget("relatedsearches", w)["default"]["rankedList"]
            top = [(k["query"], k["value"]) for k in rl[0]["rankedKeyword"]] if rl else []
            rising = [(k["query"], k["formattedValue"]) for k in rl[1]["rankedKeyword"]] if len(rl) > 1 else []
            return top, rising
    return [], []


def is_noise(q: str) -> bool:
    ql = q.lower()
    if any(n in ql for n in NOISE) or ql == "sổ tay ou":
        return True
    return not all(ord(c) < 0x3000 for c in q)  # drop CJK and other unrelated scripts


def main() -> None:
    rows = []
    for ind in INDUSTRIES:
        for seed in ind["trends_seeds"]:
            for area in AREAS:
                top, rising = related(seed, area["trends_geo"])
                base = dict(category=ind["name"], seed=seed, geo=area["trends_geo"], region=area["label"])
                if not top and not rising:
                    rows.append({**base, "list": "no data", "rank": "", "query": "", "value": "",
                                 "relevant": "", "collected_date": SNAPSHOT})
                for lst, items in (("Top", top), ("Rising", rising)):
                    for i, (q, v) in enumerate(items, 1):
                        rows.append({**base, "list": lst, "rank": i, "query": q, "value": v,
                                     "relevant": "N" if is_noise(q) else "Y", "collected_date": SNAPSHOT})
                time.sleep(2)
            print("  ", seed, "done")
    write_csv(PROCESSED / "google_trends_related_queries.csv", rows)


if __name__ == "__main__":
    main()
