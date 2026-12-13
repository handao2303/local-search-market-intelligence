"""Shared paths, configuration and CSV helpers for every pipeline step.

Standard library only (Python 3.11+), so the pipeline runs on any machine without installs.
"""
from __future__ import annotations

import csv
import pathlib
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
INTERNAL = ROOT / "data" / "internal"      # confidential, git-ignored; optional
TABLEAU = ROOT / "tableau"

with (ROOT / "config" / "survey.toml").open("rb") as _f:
    CFG = tomllib.load(_f)

SNAPSHOT = CFG["survey"]["snapshot_date"]
INDUSTRIES = CFG["industries"]
AREAS = CFG["areas"]
PLACES = CFG["places"]["names"]

# service phrase (query without the place name) -> industry
SERVICE_TO_INDUSTRY = {s: ind["name"] for ind in INDUSTRIES for s in ind["services"]}


def split_query(query: str) -> tuple[str, str]:
    """'in ấn tây ninh' -> ('in ấn', 'Tay Ninh (old)')."""
    for area in AREAS:
        if query.endswith(area["suffix"]):
            return query[: -len(area["suffix"])].strip(), area["label"]
    return query, "?"


def classify_keyword(keyword: str) -> str:
    """First industry whose keyword rule matches (config order matters)."""
    for ind in INDUSTRIES:
        if any(w in keyword for w in ind["keyword_rules"]):
            return ind["name"]
    return "Other"


def read_csv(path: pathlib.Path) -> list[dict]:
    with path.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path: pathlib.Path, rows: list[dict], fieldnames: list[str] | None = None) -> None:
    """UTF-8 with BOM so Excel and Tableau read Vietnamese text correctly."""
    if not rows:
        raise ValueError(f"refusing to write empty file {path.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames or list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"  wrote {path.relative_to(ROOT)} ({len(rows)} rows)")


def maps_result_type(r: dict) -> str:
    """Where an organic Maps result sits, seen from the searched area (shared with the opportunity matrix)."""
    if r["in_search_area"] == "Y":
        return "Local & relevant" if r["relevant"] == "Y" else "Local but off-topic"
    loc = r["located_province"]
    if loc in ("Tay Ninh (old)", "Long An (old)"):
        return "Other half of new province"
    return "HCMC / Binh Duong" if loc.startswith("Other") else "Unknown location"
