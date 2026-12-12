"""Phase 2, step S2 - Can a Tay Ninh supplier compete on price in Cambodia? (BQ2 for the border)

Inputs : raw/cambodia_prices.csv            asking prices of Cambodian sellers (USD)
         data/processed/price_reference_local.csv  phase-1 prices in Tay Ninh / southern Vietnam (VND)
         raw/tariffs.csv                    Cambodian ATIGA and MFN duty by HS code
Output : processed/price_competitiveness.csv  one row per product pair in config [[prices.pairs]]

For each pair the Vietnamese price is converted to USD and landed at the buyer:
    landed = VN x (1 + duty) x (1 + import VAT) x (1 + cross-border cost)
twice: with an e-Form D (ATIGA duty, 0%) and without (MFN duty). Each side is summarised by the
midpoint of its price range across the matched rows. price_gap_pct > 0 means Cambodian sellers ask
more than the landed Vietnamese price: room to compete.
"""
from bcommon import CFG, PROCESSED, RAW, ROOT, SNAPSHOT, read_csv, write_csv

P = CFG["prices"]


def match(rows: list[dict], key: str, spec_field: str = "spec") -> list[dict]:
    """'Item' matches item_en exactly; 'Item|text' also requires text in the spec."""
    item, _, spec = key.partition("|")
    return [r for r in rows if r["item_en"] == item and spec in r[spec_field]]


def rnd(x: float) -> float:
    """Two decimals for prices of 10 USD and more, four below (a flyer costs 0.05 USD)."""
    return round(x, 2 if x >= 10 else 4)


def band(rows: list[dict], lo: str, hi: str, div: float = 1.0) -> tuple[float, float]:
    return min(float(r[lo]) for r in rows) / div, max(float(r[hi]) for r in rows) / div


def main() -> None:
    kh_rows = read_csv(RAW / "cambodia_prices.csv")
    vn_rows = read_csv(ROOT / "data" / "processed" / "price_reference_local.csv")
    duty = {r["hs_code"]: r for r in read_csv(RAW / "tariffs.csv")}
    vat, xb, fx = P["import_vat_pct"] / 100, P["cross_border_cost_pct"] / 100, P["vnd_per_usd"]
    out = []
    for pair in P["pairs"]:
        kh = [r for k in pair["kh"] for r in match(kh_rows, k)]
        vn = [r for k in pair["vn"] for r in match(vn_rows, k)]
        if not kh or not vn:
            raise SystemExit(f"price pair {pair['name']!r} matched no rows (kh={len(kh)}, vn={len(vn)})")
        kh_lo, kh_hi = band(kh, "price_from_usd", "price_to_usd")
        vn_lo, vn_hi = band(vn, "price_from_vnd", "price_to_vnd", fx)
        kh_mid, vn_mid = (kh_lo + kh_hi) / 2, (vn_lo + vn_hi) / 2
        t = duty.get(pair["hs"])
        group = kh[0]["group"]

        def landed(rate_pct):
            return None if rate_pct is None else vn_mid * (1 + rate_pct / 100) * (1 + vat) * (1 + xb)

        atiga = landed(float(t["atiga_rate_pct"]) if t else 0.0)
        mfn = landed(float(t["mfn_rate_pct"]) if t else None)
        out.append({
            "industry": group, "product": pair["name"], "unit": pair["unit"], "hs_code": pair["hs"],
            "kh_price_low": rnd(kh_lo), "kh_price_high": rnd(kh_hi), "kh_price_mid": rnd(kh_mid),
            "kh_sources": len(kh), "kh_city": "; ".join(sorted({r["city"] for r in kh})),
            "vn_price_low": rnd(vn_lo), "vn_price_high": rnd(vn_hi), "vn_price_mid": rnd(vn_mid),
            "vn_sources": len(vn), "vn_province": "; ".join(sorted({r["supplier_province"] for r in vn})),
            "atiga_duty_pct": t["atiga_rate_pct"] if t else "0", "mfn_duty_pct": t["mfn_rate_pct"] if t else "",
            "landed_with_form_d": rnd(atiga),
            "landed_without_form_d": "" if mfn is None else rnd(mfn),
            "price_gap_pct": round(100 * (kh_mid / atiga - 1)),
            "price_gap_without_form_d_pct": "" if mfn is None else round(100 * (kh_mid / mfn - 1)),
            "verdict": ("Competitive" if kh_mid >= atiga * 1.2 else
                        "Marginal" if kh_mid >= atiga * 0.95 else "Not competitive"),
            "vnd_per_usd": fx, "cross_border_cost_pct": P["cross_border_cost_pct"],
            "collected_date": SNAPSHOT,
        })
    out.sort(key=lambda r: -r["price_gap_pct"])
    write_csv(PROCESSED / "price_competitiveness.csv", out)


if __name__ == "__main__":
    main()
