"""Run the whole study end to end.

    python run_pipeline.py            # rebuild both markets from the raw snapshots (offline, ~2 s)
    python run_pipeline.py --collect  # first re-collect Autocomplete and Google Trends (network, ~20 min)
    python run_pipeline.py --market cambodia_border   # one market only (or tayninh_longan)

Google Maps, Google Search and Keyword Planner are collected in a browser session (they need a
logged-in Google Ads account or would trigger CAPTCHAs if scraped), and saved to data/raw/ as JSON;
see docs/03_methodology.md for the collection protocol.
"""
import runpy
import sys
import time
from pathlib import Path

PIPELINE = Path(__file__).resolve().parent / "pipeline"
sys.path.insert(0, str(PIPELINE))
sys.path.insert(0, str(PIPELINE / "border"))

MARKETS = {
    # phase 1: Tay Ninh & Long An (config/survey.toml, data/, tableau/)
    "tayninh_longan": {
        "collect": ["collect_autocomplete", "collect_trends_related", "collect_trends_timeseries"],
        "build": ["process_keyword_planner", "process_maps", "process_serp", "build_price_reference",
                  "build_tableau_extracts", "build_opportunity_matrix", "build_readme_charts"],
    },
    # phase 2: the Cambodian border market (markets/cambodia_border/)
    "cambodia_border": {
        "collect": ["border/collect_search_signals", "border/collect_road_distances"],
        "build": ["border/process_maps", "border/process_search_volume", "border/rank_keywords", "border/score_towns", "border/build_price_competitiveness", "border/build_tableau_extracts",
                  "border/build_charts"],
    },
}


def main() -> None:
    chosen = list(MARKETS)
    if "--market" in sys.argv:
        chosen = [sys.argv[sys.argv.index("--market") + 1]]
    steps = []
    for m in chosen:
        steps += (MARKETS[m]["collect"] if "--collect" in sys.argv else []) + MARKETS[m]["build"]
    t0 = time.time()
    for step in steps:
        print(f"> {step}")
        runpy.run_path(str(PIPELINE / f"{step}.py"), run_name="__main__")
    print(f"done: {len(steps)} steps in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
