"""Run the whole study end to end.

    python run_pipeline.py            # rebuild everything from the raw snapshot (offline, ~2 s)
    python run_pipeline.py --collect  # first re-collect Autocomplete and Google Trends (network, ~15 min)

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

COLLECT = ["collect_autocomplete", "collect_trends_related", "collect_trends_timeseries"]
BUILD = ["process_keyword_planner", "process_maps", "process_serp", "build_price_reference",
         "build_tableau_extracts", "build_opportunity_matrix", "build_readme_charts"]


def main() -> None:
    steps = (COLLECT if "--collect" in sys.argv else []) + BUILD
    t0 = time.time()
    for step in steps:
        print(f"> {step}")
        runpy.run_path(str(PIPELINE / f"{step}.py"), run_name="__main__")
    print(f"done: {len(steps)} steps in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
