"""Step P4 - Validate the hand-collected price observations and tag the client's own prices.

Input : data/raw/price_observations.csv - one row per published price, each with its source URL
        (collected manually from supplier websites, price pages and classified listings)
Output: data/processed/price_reference_local.csv

Rules
  * price_from_vnd <= price_to_vnd, both whole VND; every row needs a source URL;
  * prices published on a client-owned domain (config [client].owned_domains) are re-scoped to
    'Client-owned site' so they are never read as competitor prices (decision D-05).
"""
from common import CFG, PROCESSED, RAW, read_csv, write_csv

CLIENT_SCOPE = "Client-owned site (excluded from benchmark)"
OWNED = CFG["client"]["owned_domains"]


def main() -> None:
    rows = read_csv(RAW / "price_observations.csv")
    problems = []
    for i, r in enumerate(rows, 2):
        lo, hi = r["price_from_vnd"], r["price_to_vnd"]
        if not (lo.isdigit() and hi.isdigit() and int(lo) <= int(hi)):
            problems.append(f"line {i}: bad price range {lo}-{hi}")
        if not r["source_url"].startswith("http"):
            problems.append(f"line {i}: missing source URL")
        if any(d in r["source_url"] or d in r["supplier"] for d in OWNED):
            r["scope"] = CLIENT_SCOPE
    if problems:
        raise SystemExit("price_observations.csv failed validation:\n  " + "\n  ".join(problems))
    write_csv(PROCESSED / "price_reference_local.csv", rows)
    by_scope = {}
    for r in rows:
        by_scope[r["scope"]] = by_scope.get(r["scope"], 0) + 1
    print("  ", by_scope)


if __name__ == "__main__":
    main()
