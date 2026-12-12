"""Paths and configuration for phase 2: the Cambodian border market opposite Tay Ninh.

Phase 2 lives in markets/cambodia_border/ with its own config and data, and reuses the CSV
helpers of phase 1 so both markets produce files in the same format.
"""
from __future__ import annotations

import math
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import ROOT, read_csv, write_csv  # noqa: E402,F401

MARKET = ROOT / "markets" / "cambodia_border"
RAW = MARKET / "data" / "raw"
PROCESSED = MARKET / "data" / "processed"

with (MARKET / "config.toml").open("rb") as _f:
    CFG = tomllib.load(_f)

SNAPSHOT = CFG["survey"]["snapshot_date"]
TOWNS = CFG["towns"]
INDUSTRIES = CFG["industries"]
QUERY_TO_INDUSTRY = {i["maps_query"]: i["name"] for i in INDUSTRIES}


def km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    """Great-circle distance in kilometres."""
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lng2 - lng1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(h))


def minmax(values: dict, invert: bool = False) -> dict:
    """Scale to 0-1 across towns; equal values all get 0.5."""
    lo, hi = min(values.values()), max(values.values())
    out = {k: 0.5 if hi == lo else (v - lo) / (hi - lo) for k, v in values.items()}
    return {k: 1 - v for k, v in out.items()} if invert else out
