"""Phase 2, step B1 - README charts for the border market (light and dark SVG).

Output: docs/img/border-towns-{light,dark}.svg   town score with factor contributions
        docs/img/border-supply-{light,dark}.svg  relevant local suppliers per town and industry
        docs/img/border-prices-{light,dark}.svg  Cambodian asking price vs landed Tay Ninh price
        docs/img/border-demand-{light,dark}.svg  products ranked by search demand in the border provinces
"""
from bcommon import CFG, INDUSTRIES, PROCESSED, read_csv
from build_readme_charts import THEMES, Svg, footer, header

SOURCE = "Source: Google Maps, Google Trends, census 2019 and desk research · snapshot 12 Dec 2026"
FACTORS = [("market_size", "Size"), ("economic_engine", "Industry"), ("access", "Access"),
           ("supply_gap", "Gap"), ("digital_signal", "Search")]
SHORT = {"Wood Furniture": "Furniture", "Packaging Printing": "Packaging", "Corporate Gifts": "Gifts",
         "Signage & Advertising": "Signage", "General Printing": "Printing"}


def towns(t, mode):
    rows = read_csv(PROCESSED / "town_scorecard.csv")
    w = CFG["score"]["weights"]
    s = Svg(880, 130 + 40 * len(rows) + 40, t)
    header(s, "Border towns ranked by entry attractiveness (score 0-100)",
           "Bar = weighted score · columns = points contributed by each factor (max = weight x 100)")
    L, R, T = 150, 470, 112
    X = lambda v: L + v / 100 * (R - L)
    cols = [540 + i * 68 for i in range(len(FACTORS))]
    for (key, label), cx in zip(FACTORS, cols):
        s.text(cx, T - 22, label, size=12, weight=600, anchor="middle")
        s.text(cx, T - 8, f"max {w[key] * 100:.0f}", size=10.5, color=t["ink2"], anchor="middle")
    for v in (0, 25, 50, 75, 100):
        s.line(X(v), T, X(v), T + 40 * len(rows), t["grid"])
        s.text(X(v), T + 40 * len(rows) + 16, str(v), size=11, color=t["ink2"], anchor="middle")
    for i, r in enumerate(rows):
        y = T + 40 * i
        s.text(L - 12, y + 18, f"{r['rank']}. {r['town']}", size=13, weight=600, anchor="end")
        s.text(L - 12, y + 32, r["province"], size=10.5, color=t["ink2"], anchor="end")
        s.hbar(L, y + 8, X(float(r["score"])) - L, 20, t["s1"])
        s.text(X(float(r["score"])) + 6, y + 23, f"{float(r['score']):.0f}", size=12.5, weight=600)
        for (key, _), cx in zip(FACTORS, cols):
            v = float(r[f"{key}_contribution"])
            s.text(cx, y + 23, f"{v:.0f}", size=12.5, color=t["ink"] if v > 0 else t["ink2"], anchor="middle")
    footer(s, SOURCE)
    s.save(f"border-towns-{mode}.svg", "Border towns ranked by entry attractiveness")


def supply(t, mode):
    rows = read_csv(PROCESSED / "town_industry_supply.csv")
    order = [r["town"] for r in read_csv(PROCESSED / "town_scorecard.csv")]
    cell = {(r["town"], r["industry"]): r for r in rows}
    top = max(int(r["local_relevant_suppliers"]) for r in rows)
    s = Svg(880, 150 + 38 * len(order) + 30, t)
    header(s, f"Relevant suppliers on Google Maps within {CFG['maps']['radius_km']} km of each town",
           "Darker = more local competition · 0 = Google shows no local supplier at all (open field)")
    L, T, cw, ch = 190, 100, 128, 32
    for j, ind in enumerate(INDUSTRIES):
        s.text(L + j * cw + cw / 2, T - 10, SHORT[ind["name"]], size=12.5, weight=600, anchor="middle")
    for i, town in enumerate(order):
        y = T + i * (ch + 6)
        s.text(L - 14, y + 21, town, size=13, weight=600, anchor="end")
        for j, ind in enumerate(INDUSTRIES):
            r = cell[(town, ind["name"])]
            n = int(r["local_relevant_suppliers"])
            x = L + j * cw
            op = 0 if n == 0 else 0.15 + 0.85 * n / top
            s.add(f'<rect x="{x + 2}" y="{y}" width="{cw - 4}" height="{ch}" rx="4" fill="{t["tile"]}"/>')
            if n:
                s.add(f'<rect x="{x + 2}" y="{y}" width="{cw - 4}" height="{ch}" rx="4" fill="{t["s1"]}" '
                      f'fill-opacity="{op:.2f}"/>')
            ink = t["surface"] if op > 0.55 else t["ink"]
            label = str(n) + (f"  ({r['vietnamese_named_suppliers']} VN)" if int(r["vietnamese_named_suppliers"]) else "")
            s.text(x + cw / 2, y + 21, label, size=12.5, weight=600 if n else 400, color=ink if n else t["ink2"],
                   anchor="middle")
    s.text(24, s.h - 34, "VN = supplier with a Vietnamese business name", size=11, color=t["ink2"])
    footer(s, SOURCE)
    s.save(f"border-supply-{mode}.svg", "Local supplier counts by border town and industry")


def neg_bar(s, x0, y, length, thick, color):
    """Bar growing left from the zero line, 4px rounded data end on the left."""
    r = min(4, length / 2, thick / 2)
    if length <= 0:
        return
    s.add(f'<path d="M{x0:.1f},{y:.1f} h-{length - r:.1f} a{r},{r} 0 0 0 -{r},{r} v{thick - 2 * r:.1f} '
          f'a{r},{r} 0 0 0 {r},{r} h{length - r:.1f} z" fill="{color}"/>')


def prices(t, mode):
    rows = read_csv(PROCESSED / "price_competitiveness.csv")
    p = CFG["prices"]
    s = Svg(880, 150 + 34 * len(rows) + 40, t)
    header(s, "Cambodian asking price vs Tay Ninh price landed in Cambodia (with e-Form D)",
           f"Gap = Cambodian mid price / landed Vietnamese mid price - 1 · landed = 0% ATIGA duty, "
           f"{p['import_vat_pct']}% VAT, {p['cross_border_cost_pct']}% border cost")
    L, Z, R, T = 250, 470, 760, 104
    lo, hi = -100, 200
    X = lambda v: Z + v / hi * (R - Z) if v >= 0 else Z + v / -lo * (Z - (L + 20))
    for v in (-50, 0, 50, 100, 150, 200):
        s.line(X(v), T - 6, X(v), T + 34 * len(rows), t["axis"] if v == 0 else t["grid"])
        s.text(X(v), T + 34 * len(rows) + 16, f"{v:+d}%" if v else "0", size=11, color=t["ink2"], anchor="middle")
    s.text(R + 60, T - 12, "no Form D", size=11, weight=600, color=t["ink2"], anchor="middle")
    for i, r in enumerate(rows):
        y = T + 34 * i
        g = int(r["price_gap_pct"])
        s.text(L - 12, y + 17, r["product"], size=12.5, weight=600, anchor="end")
        s.text(L - 12, y + 30, f"{r['industry']} · {r['unit']}", size=10, color=t["ink2"], anchor="end")
        if g >= 0:
            s.hbar(Z, y + 6, X(min(g, hi)) - Z, 18, t["s1"])
            s.text(X(min(g, hi)) + 6, y + 20, f"+{g}%", size=12, weight=600)
        else:
            neg_bar(s, Z, y + 6, Z - X(max(g, lo)), 18, t["s2"])
            s.text(Z + 6, y + 20, f"{g}%", size=12, weight=600)
        m = r["price_gap_without_form_d_pct"]
        s.text(R + 60, y + 20, f"{int(m):+d}%" if m else "n/a", size=12, color=t["ink2"], anchor="middle")
    s.text(24, s.h - 34, "Blue = Cambodian sellers ask more (room to compete) · orange = Vietnamese goods "
           "cost more once landed · Cambodian prices are Phnom Penh listings", size=11, color=t["ink2"])
    footer(s, f"Source: Khmer24, shop price lists, phase-1 Tay Ninh prices, ASEAN ATIGA schedule · "
              f"{p['vnd_per_usd']:,} VND/USD · 12 Dec 2026")
    s.save(f"border-prices-{mode}.svg", "Price competitiveness of Tay Ninh goods in Cambodia")


def demand(t, mode):
    rows = read_csv(PROCESSED / "item_demand_kh.csv")
    s = Svg(880, 150 + 26 * len(rows) + 40, t)
    header(s, "What people search near the border: products ranked by monthly Google searches",
           "Svay Rieng + Tbong Khmum + Kampong Cham provinces, best keyword per product · bar = Keyword Planner range")
    L, R, T, C = 230, 680, 100, 815
    top = max(int(r["border_searches_high"]) for r in rows)
    X = lambda v: L + v / top * (R - L)
    for v in range(0, top + 1, 300):
        s.line(X(v), T - 6, X(v), T + 26 * len(rows), t["grid"])
        s.text(X(v), T + 26 * len(rows) + 16, f"{v:,}", size=11, color=t["ink2"], anchor="middle")
    s.text(C, T - 12, "all Cambodia", size=11, weight=600, color=t["ink2"], anchor="middle")
    for i, r in enumerate(rows):
        y = T + 26 * i
        lo, hi = int(r["border_searches_low"]), int(r["border_searches_high"])
        s.text(L - 12, y + 15, f"{r['rank']}. {r['item']}", size=12, weight=600, anchor="end")
        if hi:
            s.add(f'<rect x="{X(lo):.1f}" y="{y + 5}" width="{max(X(hi) - X(lo), 3):.1f}" height="14" rx="4" '
                  f'fill="{t["s1"]}"/>')
        s.text(X(hi) + 6, y + 16, f"{lo:,}-{hi:,}" if hi else "no data", size=11.5, color=t["ink"] if hi else t["ink2"])
        c = int(r["cambodia_high_best"])
        s.text(C, y + 16, f"up to {c:,}" if c else "no data", size=11.5, color=t["ink2"], anchor="middle")
    s.text(24, s.h - 34, "Per province almost every keyword is 0-100 searches a month (only printing and banner printing "
           "reach 100-1K, in Tbong Khmum). Khmer-script keywords return no data.", size=11, color=t["ink2"])
    footer(s, "Source: Google Ads Keyword Planner, avg. monthly searches Dec 2025 - Nov 2026, 60 keywords, "
              "collected 12-13 Dec 2026")
    s.save(f"border-demand-{mode}.svg", "Products ranked by search demand in the Cambodian border provinces")


def main():
    for mode, t in THEMES.items():
        towns(t, mode)
        supply(t, mode)
        prices(t, mode)
        demand(t, mode)
    print("  wrote docs/img/border-*.svg (8 files)")


if __name__ == "__main__":
    main()
