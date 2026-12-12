"""Phase 2, step C2 - Road distance and drive time from the client's hub to each town (network).

Uses the public OSRM demo router (OpenStreetMap road network, car profile). Only coordinates are
sent. Straight-line distance understates the cost of reaching towns behind a river or with no
direct crossing, so the town score uses road time.
Output: markets/cambodia_border/data/raw/road_distances.csv
"""
import json
import time
import urllib.request

from bcommon import CFG, RAW, SNAPSHOT, TOWNS, km, write_csv

ORIGINS = [CFG["survey"]["hub"], {"name": "Moc Bai gate", "lat": 11.0768, "lng": 106.1752}]


def route(a: dict, b: dict) -> tuple[float, float]:
    url = (f"https://router.project-osrm.org/route/v1/driving/{a['lng']},{a['lat']};{b['lng']},{b['lat']}"
           "?overview=false")
    req = urllib.request.Request(url, headers={"User-Agent": "market-study-router/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.loads(r.read().decode("utf-8"))
    best = d["routes"][0]
    return best["distance"] / 1000, best["duration"] / 60


def main() -> None:
    rows = []
    for o in ORIGINS:
        for t in TOWNS:
            road_km, minutes = route(o, t)
            rows.append({"origin": o["name"], "town": t["name"], "road_km": round(road_km, 1),
                         "drive_minutes": round(minutes), "straight_km": round(km(o["lat"], o["lng"], t["lat"], t["lng"]), 1),
                         "collected_date": SNAPSHOT,
                         "source": "OSRM demo router (router.project-osrm.org), OpenStreetMap, car profile; "
                                   "excludes border-crossing waiting time"})
            time.sleep(1.1)
    write_csv(RAW / "road_distances.csv", rows)


if __name__ == "__main__":
    main()
