"""Acceptance checks for phase 2, the Cambodian border market (docs/08_phase2_cambodia_border.md).

Run after the pipeline:  python -m unittest discover tests
"""
import sys
import unittest
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline" / "border"))

from bcommon import CFG, INDUSTRIES, PROCESSED, RAW, TOWNS, km, read_csv  # noqa: E402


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


    def test_sez_and_access_inputs_are_recomputed_from_raw_points(self):
        sez = read_csv(RAW / "sez_points.csv")
        road = {r["town"]: r for r in read_csv(RAW / "road_distances.csv") if r["origin"] == CFG["survey"]["hub"]["name"]}
        town = {t["name"]: t for t in TOWNS}
        for r in self.rows:
            t = town[r["town"]]
            n = sum(km(t["lat"], t["lng"], float(z["lat"]), float(z["lng"])) <= CFG["score"]["sez_radius_km"] for z in sez)
            self.assertEqual(int(r["sez_within_radius"]), n, r["town"])
            self.assertEqual(float(r["drive_minutes_from_hub"]), float(road[r["town"]]["drive_minutes"]), r["town"])


class TestSearchVolume(unittest.TestCase):
    def test_volume_bands_are_ordered_and_khmer_has_no_data(self):
        rows = read_csv(PROCESSED / "search_volume_kh.csv")
        self.assertEqual(len(rows), 5 * len(INDUSTRIES))
        for r in rows:
            self.assertLessEqual(int(r["monthly_searches_low"]), int(r["monthly_searches_high"]))
            self.assertEqual(int(r["khmer_keywords_with_data"]), 0, r["location"])
        mapped = {k for kws in CFG["keyword_planner"]["industry"].values() for k in kws}
        self.assertFalse({r["keyword"] for r in read_csv(RAW / "keyword_planner_kh.csv")} - mapped)


class TestPrices(unittest.TestCase):
    def test_landed_price_formula_and_gap(self):
        p = CFG["prices"]
        rows = read_csv(PROCESSED / "price_competitiveness.csv")
        self.assertEqual(len(rows), len(p["pairs"]))
        for r in rows:
            k = (1 + float(r["atiga_duty_pct"]) / 100) * (1 + p["import_vat_pct"] / 100) * (1 + p["cross_border_cost_pct"] / 100)
            self.assertAlmostEqual(float(r["landed_with_form_d"]), float(r["vn_price_mid"]) * k, delta=0.02, msg=r["product"])
            gap = 100 * (float(r["kh_price_mid"]) / float(r["landed_with_form_d"]) - 1)
            self.assertAlmostEqual(int(r["price_gap_pct"]), gap, delta=2, msg=r["product"])
            if r["landed_without_form_d"]:
                self.assertGreaterEqual(float(r["landed_without_form_d"]), float(r["landed_with_form_d"]))

    def test_every_cambodian_price_cites_a_url(self):
        for r in read_csv(RAW / "cambodia_prices.csv"):
            self.assertTrue(r["source_url"].startswith("http"), r["item_en"])
            self.assertLessEqual(float(r["price_from_usd"]), float(r["price_to_usd"]), r["item_en"])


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


class TestDemandRanking(unittest.TestCase):
    """What people search near the border, ranked by keyword and by product (pipeline/border/rank_keywords.py)."""

    BUCKETS = {"0 – 10": (0, 10), "10 – 100": (10, 100), "100 – 1K": (100, 1000), "1K – 10K": (1000, 10000)}
    BORDER = ["Svay Rieng", "Tbong Khmum", "Kampong Cham"]

    def setUp(self):
        self.raw = read_csv(RAW / "keyword_planner_kh.csv") + read_csv(RAW / "keyword_planner_kh_items.csv")
        self.kw = read_csv(PROCESSED / "keyword_ranking_kh.csv")
        self.items = read_csv(PROCESSED / "item_demand_kh.csv")

    def test_manager_named_items_were_probed(self):
        probed = {r["keyword"] for r in self.raw}
        for k in ["cap printing", "pen printing", "notebook printing", "menu printing", "calendar printing",
                  "backdrop", "decal printing", "banner printing", "sign board", "packaging", "furniture"]:
            self.assertIn(k, probed)

    def test_every_keyword_ranked_once_in_every_location(self):
        self.assertEqual(sorted(r["keyword"] for r in self.kw), sorted({r["keyword"] for r in self.raw}))
        self.assertEqual([int(r["rank"]) for r in self.kw], list(range(1, len(self.kw) + 1)))
        per_kw = defaultdict(set)
        for r in self.raw:
            per_kw[r["keyword"]].add(r["location_key"])
        self.assertTrue(all(len(v) == 5 for v in per_kw.values()), "each keyword needs 5 locations")

    def test_border_band_recomputed_from_raw_and_sorted(self):
        bands = defaultdict(lambda: [0, 0])
        for r in self.raw:
            if r["location_key"] in self.BORDER:
                lo, hi = self.BUCKETS.get(r["avg_monthly_searches"], (0, 0))
                bands[r["keyword"]][0] += lo
                bands[r["keyword"]][1] += hi
        for r in self.kw:
            self.assertEqual([int(r["border_searches_low"]), int(r["border_searches_high"])], bands[r["keyword"]],
                             r["keyword"])
        highs = [int(r["border_searches_high"]) for r in self.kw]
        self.assertEqual(highs, sorted(highs, reverse=True))

    def test_product_demand_is_its_best_keyword(self):
        best = defaultdict(int)
        for r in self.kw:
            best[r["item"]] = max(best[r["item"]], int(r["border_searches_high"]))
        self.assertEqual(sorted(r["item"] for r in self.items), sorted(best))
        for r in self.items:
            self.assertEqual(int(r["border_searches_high"]), best[r["item"]], r["item"])
        self.assertEqual([int(r["rank"]) for r in self.items], list(range(1, len(self.items) + 1)))


if __name__ == "__main__":
    unittest.main()
