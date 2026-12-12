"""Acceptance checks for phase 2, the Cambodian border market (docs/08_phase2_cambodia_border.md).

Run after the pipeline:  python -m unittest discover tests
"""
import sys
import unittest
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline" / "border"))

from bcommon import CFG, INDUSTRIES, PROCESSED, RAW, TOWNS, read_csv  # noqa: E402


class TestTownScore(unittest.TestCase):
    def setUp(self):
        self.rows = read_csv(PROCESSED / "town_scorecard.csv")

    def test_weights_sum_to_one(self):
        self.assertAlmostEqual(sum(CFG["score"]["weights"].values()), 1.0, places=9)

    def test_every_town_scored_once_and_ranked(self):
        self.assertEqual(sorted(r["town"] for r in self.rows), sorted(t["name"] for t in TOWNS))
        self.assertEqual([int(r["rank"]) for r in self.rows], list(range(1, len(TOWNS) + 1)))
        scores = [float(r["score"]) for r in self.rows]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_score_is_sum_of_contributions_within_caps(self):
        w = CFG["score"]["weights"]
        for r in self.rows:
            parts = {k: float(r[f"{k}_contribution"]) for k in w}
            self.assertAlmostEqual(sum(parts.values()), float(r["score"]), delta=0.3, msg=r["town"])
            for k, v in parts.items():
                self.assertTrue(0 <= v <= w[k] * 100 + 0.05, (r["town"], k, v))


class TestSupply(unittest.TestCase):
    def test_supply_counts_only_local_relevant_distinct_businesses(self):
        expected = defaultdict(set)
        for r in read_csv(PROCESSED / "maps_results.csv"):
            if r["within_radius"] == "Y" and r["relevant"] == "Y":
                self.assertLessEqual(float(r["distance_km"]), CFG["maps"]["radius_km"])
                expected[(r["town"], r["industry"])].add(r["business"])
        rows = read_csv(PROCESSED / "town_industry_supply.csv")
        self.assertEqual(len(rows), len(TOWNS) * len(INDUSTRIES))
        for r in rows:
            self.assertEqual(int(r["local_relevant_suppliers"]), len(expected[(r["town"], r["industry"])]),
                             (r["town"], r["industry"]))
            self.assertTrue(0 <= float(r["supply_gap"]) <= 1)


class TestEvidence(unittest.TestCase):
    def test_every_town_fact_and_obstacle_cites_a_source(self):
        for r in read_csv(RAW / "town_profiles.csv"):
            self.assertTrue(r["source_population"].startswith("http"), r["town"])
            self.assertTrue(r["population_year"].isdigit(), r["town"])
        for r in read_csv(RAW / "obstacles.csv"):
            self.assertTrue(r["source_url"], r["id"])
            self.assertIn(r["impact"], {"High", "Medium", "Low", "Positive"}, r["id"])

    def test_autocomplete_probe_has_no_collection_errors(self):
        rows = read_csv(PROCESSED / "autocomplete_town_probe.csv")
        self.assertTrue(rows)
        self.assertFalse([r["query_typed"] for r in rows if r["suggestions"] == ""])


if __name__ == "__main__":
    unittest.main()
