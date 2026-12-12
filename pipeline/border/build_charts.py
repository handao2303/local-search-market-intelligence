"""Phase 2, step B1 - README charts for the border market (light and dark SVG).

Output: docs/img/border-towns-{light,dark}.svg   town score with factor contributions
        docs/img/border-supply-{light,dark}.svg  relevant local suppliers per town and industry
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


def main():
    for mode, t in THEMES.items():
        towns(t, mode)
        supply(t, mode)
    print("  wrote docs/img/border-*.svg (4 files)")


if __name__ == "__main__":
    main()
