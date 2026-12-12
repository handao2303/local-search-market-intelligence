"""Phase 2, step C1 - Search signals for the border towns (network step).

  * Google Trends interest by Cambodian province for each industry keyword (past 12 months).
  * Google Autocomplete probes: does anyone type "<service> <town>" in English, Khmer or Vietnamese?

Output: markets/cambodia_border/data/processed/trends_province_index.csv
        markets/cambodia_border/data/processed/autocomplete_town_probe.csv
"""
import json
import re
import time
import urllib.parse
import urllib.request

from bcommon import CFG, INDUSTRIES, PROCESSED, SNAPSHOT, TOWNS, write_csv
from trends_client import explore, widget


def suggest(q: str, hl: str, gl: str) -> list[str]:
    url = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode(
        {"client": "firefox", "hl": hl, "gl": gl, "q": q})
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))[1]


def genuine(suggestion: str, seed: str, town: str, false_matches: list[str]) -> bool:
    """The suggestion names both the service and the town, and is not a known false match."""
    s = suggestion.lower()
    if any(f in s for f in false_matches):
        return False
    return seed.lower() in s and re.search(rf"(?<!\w){re.escape(town.lower())}(?!\w)", s) is not None


def trends() -> None:
    rows = []
    for ind in INDUSTRIES:
        for kw in ind["trends_keywords"]:
            widgets = explore([{"keyword": kw, "geo": "KH", "time": "today 12-m"}])
            geo = next(w for w in widgets if w["id"] == "GEO_MAP")
            data = widget("comparedgeo", geo)["default"]["geoMapData"]
            for d in data:
                rows.append({"industry": ind["name"], "keyword": kw,
                             "language": "Khmer" if any(ord(c) > 0x1780 for c in kw) else "English",
                             "geo": d["geoCode"], "province": d["geoName"],
                             "interest_index": d["value"][0] if d.get("hasData", [True])[0] else 0,
                             "collected_date": SNAPSHOT,
                             "source": "Google Trends, Cambodia by province, past 12 months"})
            print("   trends", kw, "ok")
            time.sleep(3)
    write_csv(PROCESSED / "trends_province_index.csv", rows)


def autocomplete() -> None:
    ac = CFG["autocomplete"]
    km_names = ac["town_names_km"]
    rows = []
    for t in TOWNS:
        en, kh = t["name"].lower(), km_names[t["name"]]
        probes = [(s, en, "en", "kh") for s in ac["seeds_en"]]
        probes += [(s, kh, "km", "kh") for s in ac["seeds_km"]]
        probes += [(s, en, "vi", "vn") for s in ac["seeds_vi"]]
        probes += [("(town only)", en, "en", "kh"), ("(town only)", kh, "km", "kh")]
        for seed, town, hl, gl in probes:
            q = town if seed == "(town only)" else f"{seed} {town}"
            try:
                sugg = suggest(q, hl, gl)
            except Exception as e:  # a failed probe is recorded as an error, not as zero demand
                print("   ERR", q, e)
                sugg = None
            rows.append({"town": t["name"], "language": hl, "seed": seed, "query_typed": q,
                         "suggestions": "" if sugg is None else len(sugg),
                         "service_suggestions": "" if sugg is None or seed == "(town only)"
                         else sum(genuine(s, seed, town, ac["false_matches"]) for s in sugg),
                         "all_suggestions": "" if sugg is None else " | ".join(sugg),
                         "collected_date": SNAPSHOT, "source": f"Google Autocomplete (hl={hl}, gl={gl})"})
            time.sleep(0.4)
        print("   autocomplete", t["name"], "ok")
    write_csv(PROCESSED / "autocomplete_town_probe.csv", rows)


def main() -> None:
    autocomplete()
    trends()


if __name__ == "__main__":
    main()
