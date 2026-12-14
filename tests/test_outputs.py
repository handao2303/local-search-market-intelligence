"""Acceptance checks for the published outputs (docs/02_requirements_traceability.md).

Run after the pipeline:  python -m unittest discover tests
"""
import statistics
import subprocess
import sys
import unittest
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))

from common import CFG, PROCESSED, TABLEAU, read_csv  # noqa: E402

INTERNAL_MARKERS = ("our ", "client customers", "customers", "margin", "cost", "funnel", "won")


class TestMapsOutputs(unittest.TestCase):
    def test_result_type_shares_sum_to_one(self):
        totals = defaultdict(float)
        for r in read_csv(TABLEAU / "maps_result_quality.csv"):
            totals[(r["Industry"], r["Search Area"])] += float(r["Share"])
        for key, total in totals.items():
            self.assertAlmostEqual(total, 1.0, delta=0.005, msg=str(key))

    def test_visibility_scores_in_range_and_ranked(self):
        groups = defaultdict(list)
        for r in read_csv(TABLEAU / "maps_top_businesses.csv"):
            self.assertTrue(0 <= float(r["Visibility Score"]) <= 100, r["Business"])
            groups[(r["Industry"], r["Search Area"])].append(r)
        for key, rows in groups.items():
            ranks = sorted(int(r["Rank"]) for r in rows)
            self.assertEqual(ranks[0], 1, key)
            scores = [float(r["Visibility Score"]) for r in sorted(rows, key=lambda r: int(r["Rank"]))]
            self.assertEqual(scores, sorted(scores, reverse=True), key)

    def test_visibility_counts_only_local_relevant_results(self):
        results = read_csv(PROCESSED / "google_maps_results.csv")
        eligible = {(r["industry"], r["search_area"], r["business"]) for r in results
                    if r["in_search_area"] == "Y" and r["relevant"] == "Y"}
        for v in read_csv(PROCESSED / "google_maps_visibility.csv"):
            self.assertIn((v["industry"], v["search_area"], v["business"]), eligible)


class TestPrices(unittest.TestCase):
    def test_every_price_has_valid_range_and_source(self):
        for r in read_csv(TABLEAU / "price_reference_local.csv"):
            self.assertLessEqual(int(r["price_from_vnd"]), int(r["price_to_vnd"]), r["item_en"])
            self.assertTrue(r["source_url"].startswith("http"), r["item_en"])

    def test_client_prices_never_benchmarked_as_local(self):
        owned = CFG["client"]["owned_domains"]
        for r in read_csv(TABLEAU / "price_reference_local.csv"):
            if any(d in r["source_url"] for d in owned):
                self.assertNotEqual(r["scope"], "Local", r["item_en"])


class TestOpportunityMatrix(unittest.TestCase):
    def test_priority_rule_reproduced_independently(self):
        rows = read_csv(TABLEAU / "opportunity_matrix.csv")
        demand_col = "Market Search Volume (upper bound, /month)"
        median = statistics.median({r["Industry"]: int(r[demand_col]) for r in rows}.values())
        gap_t = CFG["opportunity"]["gap_threshold"]
        for r in rows:
            gap, demand = float(r["HCMC-Binh Duong Share"]), int(r[demand_col])
            expected = ("1" if demand >= median else "2") if gap >= gap_t else ("3" if demand >= median else "4")
            self.assertTrue(r["Priority"].startswith(expected), r["Label"])

    def test_gap_matches_maps_dashboard(self):
        outside = {(r["Industry"], r["Search Area"]): float(r["Share"])
                   for r in read_csv(TABLEAU / "maps_result_quality.csv") if r["Result Type"] == "HCMC / Binh Duong"}
        for r in read_csv(TABLEAU / "opportunity_matrix.csv"):
            self.assertAlmostEqual(float(r["HCMC-Binh Duong Share"]),
                                   outside.get((r["Industry"], r["Search Area"]), 0.0), delta=0.001)


    def test_local_gap_matches_maps_dashboard(self):
        local = {(r["Industry"], r["Search Area"]): float(r["Share"])
                 for r in read_csv(TABLEAU / "maps_result_quality.csv") if r["Result Type"] == "Local & relevant"}
        for r in read_csv(TABLEAU / "opportunity_matrix.csv"):
            self.assertAlmostEqual(float(r["Local Supply Gap"]), 1 - local.get((r["Industry"], r["Search Area"]), 0.0), delta=0.002)


class TestConfidentiality(unittest.TestCase):
    def test_public_extracts_have_no_internal_columns(self):
        for f in TABLEAU.glob("*.csv"):
            header = f.read_text(encoding="utf-8-sig").splitlines()[0].lower()
            for marker in INTERNAL_MARKERS:
                self.assertNotIn(marker, header, f"{f.name} looks like it contains internal data")

    def test_internal_folders_are_git_ignored(self):
        ignored = (ROOT / ".gitignore").read_text(encoding="utf-8")
        for folder in ("data/internal/", "tableau/internal/", "report/internal/"):
            self.assertIn(folder, ignored)

    def test_no_internal_file_is_tracked(self):
        try:
            tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError):
            self.skipTest("not a git checkout")
        self.assertNotRegex(tracked, r"(^|/)internal/")


if __name__ == "__main__":
    unittest.main()
