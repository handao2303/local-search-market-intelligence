"""Step C1 - Collect Google Autocomplete suggestions (what people really type) for every
industry seed, alone and combined with every local place name.

Output: data/processed/google_autocomplete.csv
Network step: run with `python run_pipeline.py --collect`.
"""
import json
import time
import urllib.parse
import urllib.request

from common import CFG, INDUSTRIES, PLACES, PROCESSED, SNAPSHOT, write_csv

LANG, COUNTRY = CFG["survey"]["language"], CFG["survey"]["country"]


def suggest(q: str) -> list[str]:
    url = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode(
        {"client": "firefox", "hl": LANG, "gl": COUNTRY, "q": q})
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))[1]


def main() -> None:
    rows = []
    for ind in INDUSTRIES:
        for seed in ind["autocomplete_seeds"]:
            for q in [seed] + [f"{seed} {p}" for p in PLACES]:
                try:
                    sugg = suggest(q)
                except Exception as e:  # keep going; a failed query simply yields no rows
                    print("  ERR", q, e)
                    sugg = []
                for i, t in enumerate(sugg, 1):
                    rows.append({"category": ind["name"], "seed": seed, "query_typed": q,
                                 "place": q[len(seed):].strip() or "(none)",
                                 "suggestion_rank": i, "suggestion": t, "collected_date": SNAPSHOT,
                                 "source": f"Google Autocomplete (hl={LANG}, gl={COUNTRY})"})
                time.sleep(0.4)
    write_csv(PROCESSED / "google_autocomplete.csv", rows)


if __name__ == "__main__":
    main()
