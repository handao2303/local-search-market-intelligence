"""Step B3 - Static SVG charts for the README, drawn straight from the tableau/ extracts.

Each chart is written twice (light and dark) so GitHub can pick the one matching the viewer's
theme through <picture>. Colours follow a CVD-validated categorical order (slot 1 blue, slot 2
orange); text always uses the neutral inks, never a series colour.
Output: docs/img/*-light.svg, docs/img/*-dark.svg
"""
from collections import defaultdict
from html import escape
from pathlib import Path

from common import ROOT, TABLEAU, read_csv

OUT = ROOT / "docs" / "img"
FONT = 'system-ui, -apple-system, &quot;Segoe UI&quot;, Helvetica, Arial, sans-serif'

THEMES = {
    "light": dict(surface="#ffffff", ink="#191919", ink2="#666666", grid="#e7e7e7", axis="#c2c2c2",
                  s1="#257de0", s2="#f47230", muted="#b8b8b8", wash="#257de0", tile="#f6f8fb"),
    "dark": dict(surface="#0d1117", ink="#efefef", ink2="#9c9c9c", grid="#303030", axis="#474747",
                 s1="#338ced", s2="#e76624", muted="#5c5c5c", wash="#338ced", tile="#161b22"),
}
SHORT = {"Wood Furniture": "Furniture", "Packaging Printing": "Packaging", "Corporate Gifts": "Corporate gifts",
         "Signage & Advertising": "Signage", "General Printing": "General printing"}
AREA = {"Tay Ninh (old)": "Tay Ninh", "Long An (old)": "Long An"}
SOURCE = "Source: Google Ads Keyword Planner, Google Maps, Google Trends · snapshot 12 Dec 2026"


def text_w(s: str, size: float) -> float:
    """Rough rendered width of sans-serif text, for layout only."""
    return len(s) * size * 0.56


class Svg:
    def __init__(self, w, h, t):
        self.w, self.h, self.t, self.parts = w, h, t, []

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=13, color=None, weight=400, anchor="start"):
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" '
                 f'fill="{color or self.t["ink"]}" text-anchor="{anchor}">{escape(str(s))}</text>')

    def line(self, x1, y1, x2, y2, color, width=1):
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" '
                 f'stroke-width="{width}" stroke-linecap="round"/>')

    def hbar(self, x, y, length, thick, color):
        """Horizontal bar, square at the baseline, 4px rounded data end."""
        r = min(4, length / 2, thick / 2)
        if length <= 0:
            return
        self.add(f'<path d="M{x:.1f},{y:.1f} h{length - r:.1f} a{r},{r} 0 0 1 {r},{r} v{thick - 2 * r:.1f} '
                 f'a{r},{r} 0 0 1 -{r},{r} h-{length - r:.1f} z" fill="{color}"/>')

    def save(self, name, title):
        body = "\n".join(self.parts)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
               f'viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{escape(title)}" font-family="{FONT}">\n'
               f'<title>{escape(title)}</title>\n'
               f'<rect width="{self.w}" height="{self.h}" rx="8" fill="{self.t["surface"]}"/>\n{body}\n</svg>\n')
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(svg, encoding="utf-8", newline="\n")


def header(s, title, subtitle):
    s.text(24, 34, title, size=17, weight=600)
    s.text(24, 56, subtitle, size=12.5, color=s.t["ink2"])


def footer(s, note=SOURCE):
    s.text(24, s.h - 14, note, size=11, color=s.t["ink2"])


# --------------------------------------------------------------------------------------------
def headline_tiles(t, mode):
    kp = read_csv(TABLEAU / "demand_ranking.csv")
    high = [r for r in kp if int(r["Upper Bound - Tay Ninh"]) >= 1000]
    furn = sum(r["Category"] == "Wood Furniture" for r in high)
    mix = read_csv(TABLEAU / "maps_result_quality.csv")
    gifts_la = next(float(r["Share"]) for r in mix if r["Industry"] == "Corporate Gifts"
                    and r["Search Area"] == "Long An (old)" and r["Result Type"] == "HCMC / Binh Duong")
    types = read_csv(TABLEAU / "serp_result_types.csv")
    ads = sum(int(r["Organic Results"]) for r in types if r["Type"] == "Ads")
    top_cpc = max(int(r["CPC High (VND)"] or 0) for r in kp)
    tiles = [(f"{furn} of {len(high)}", "most-searched keywords", "are furniture terms"),
             (f"{gifts_la:.0%}", "of Long An gift results", "are HCMC / Binh Duong"),
             (f"{ads} ad", "across 28 Google", "result pages"),
             (f"{top_cpc / 1000:.1f}K ₫", "top cost per click", "(in lịch tết, 10–100 searches/mo)")]
    s = Svg(880, 132, t)
    w, gap = 199, 12
    for i, (big, l1, l2) in enumerate(tiles):
        x = 24 + i * (w + gap)
        s.add(f'<rect x="{x}" y="16" width="{w}" height="100" rx="8" fill="{t["tile"]}"/>')
        s.text(x + 16, 58, big, size=30, weight=650)
        s.text(x + 16, 82, l1, size=12.5, color=t["ink2"])
        s.text(x + 16, 100, l2, size=12.5, color=t["ink2"])
    s.save(f"headline-{mode}.svg", "Headline numbers of the study")


# --------------------------------------------------------------------------------------------
def opportunity(t, mode):
    rows = read_csv(TABLEAU / "opportunity_matrix.csv")
    dcol = "Market Search Volume (upper bound, /month)"
    s = Svg(880, 540, t)
    header(s, "Opportunity matrix: local demand vs supply gap, by industry and area",
           "x = share of organic Google Maps results that are HCMC / Binh Duong suppliers · "
           "y = monthly searches (sum of band upper bounds)")
    L, R, T, B = 84, 840, 116, 472
    xmax, ymax = 1.0, 10000
    X = lambda v: L + v / xmax * (R - L)
    Y = lambda v: B - v / ymax * (B - T)
    for v in range(0, 10001, 2500):
        s.line(L, Y(v), R, Y(v), t["grid"])
        s.text(L - 10, Y(v) + 4, f"{v:,}", size=11.5, color=t["ink2"], anchor="end")
    for v in (0, .2, .4, .6, .8, 1.0):
        s.text(X(v), B + 20, f"{v:.0%}", size=11.5, color=t["ink2"], anchor="middle")
    s.line(L, B, R, B, t["axis"])
    s.text((L + R) / 2, B + 40, "HCMC / Binh Duong share of Google Maps results (supply gap)", size=12,
           color=t["ink2"], anchor="middle")
    s.add(f'<text transform="translate(26,{(T + B) / 2}) rotate(-90)" font-size="12" fill="{t["ink2"]}" '
          f'text-anchor="middle">Monthly searches</text>')
    # decision thresholds (rule D-07)
    med = sorted({r["Industry"]: int(r[dcol]) for r in rows}.values())[2]
    s.add(f'<rect x="{X(.6):.1f}" y="{T}" width="{R - X(.6):.1f}" height="{Y(med) - T:.1f}" '
          f'fill="{t["wash"]}" fill-opacity="0.07"/>')
    s.line(X(.6), T, X(.6), B, t["axis"], 1.2)
    s.line(L, Y(med), R, Y(med), t["axis"], 1.2)
    s.text(R - 8, T + 18, "ENTER NOW", size=12, weight=700, color=t["ink"], anchor="end")
    s.text(R - 8, T + 34, "gap ≥ 60% and demand ≥ median", size=11, color=t["ink2"], anchor="end")
    s.text(X(.6) - 6, B - 8, "60% gap", size=11, color=t["ink2"], anchor="end")
    s.text(X(.27), Y(med) - 6, f"median demand {med:,}", size=11, color=t["ink2"])

    color = {"1": t["s1"], "2": t["s2"]}
    nudge = {("Packaging Printing", "Long An (old)"): (0, 22), ("Packaging Printing", "Tay Ninh (old)"): (0, -14),
             ("General Printing", "Long An (old)"): (0, -14), ("General Printing", "Tay Ninh (old)"): (0, 24), ("Corporate Gifts", "Long An (old)"): (0, -14)}
    for r in rows:
        x, y = X(float(r["HCMC-Binh Duong Share"])), Y(int(r[dcol]))
        c = color.get(r["Priority"][0], t["muted"])
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{c}" stroke="{t["surface"]}" stroke-width="2"/>')
        label = f'{SHORT[r["Industry"]]} · {AREA[r["Search Area"]]}'
        dx, dy = nudge.get((r["Industry"], r["Search Area"]), (0, -14))
        anchor = "end" if x + text_w(label, 12) / 2 > R else ("start" if x - text_w(label, 12) / 2 < L else "middle")
        s.text(x + dx, y + dy, label, size=12, weight=600 if r["Priority"][0] == "1" else 400,
               color=t["ink"] if r["Priority"][0] in "12" else t["ink2"], anchor=anchor)
    # legend
    lx = L
    for c, lab in ((t["s1"], "1 · Enter now"), (t["s2"], "2 · Build presence"), (t["muted"], "3–4 · Differentiate / monitor")):
        s.add(f'<circle cx="{lx + 6}" cy="76" r="6" fill="{c}"/>')
        s.text(lx + 18, 80, lab, size=12, color=t["ink2"])
        lx += 30 + text_w(lab, 12)
    footer(s, "Source: Google Ads Keyword Planner (new Tay Ninh province), Google Maps (1,293 results) · 12 Dec 2026 · rule D-07")
    s.save(f"opportunity-{mode}.svg", "Opportunity matrix")


# --------------------------------------------------------------------------------------------
def supply_gap(t, mode):
    share = defaultdict(dict)
    for r in read_csv(TABLEAU / "maps_result_quality.csv"):
        if r["Result Type"] == "HCMC / Binh Duong":
            share[r["Industry"]][r["Search Area"]] = float(r["Share"])
    inds = sorted(share, key=lambda i: -share[i].get("Long An (old)", 0))
    s = Svg(880, 424, t)
    header(s, "Share of Google Maps results that are Ho Chi Minh City or Binh Duong suppliers",
           "Per industry, organic results for queries ending in “… long an” and “… tây ninh” (sponsored pins excluded)")
    L, R, T = 170, 800, 104
    band, thick = 52, 16
    X = lambda v: L + v * (R - L)
    for v in (0, .2, .4, .6, .8, 1.0):
        s.line(X(v), T - 10, X(v), T + band * len(inds) - 6, t["grid"])
        s.text(X(v), T + band * len(inds) + 12, f"{v:.0%}", size=11.5, color=t["ink2"], anchor="middle")
    series = (("Long An (old)", t["s1"]), ("Tay Ninh (old)", t["s2"]))
    for i, ind in enumerate(inds):
        y0 = T + i * band
        s.text(L - 14, y0 + thick + 5, SHORT[ind], size=13, anchor="end")
        for j, (area, c) in enumerate(series):
            v = share[ind].get(area, 0)
            y = y0 + j * (thick + 2)
            s.hbar(L, y, X(v) - L, thick, c)
            s.text(X(v) + 6, y + thick - 3, f"{v:.0%}", size=12, weight=600 if j == 0 else 400,
                   color=t["ink"] if j == 0 else t["ink2"])
    s.line(L, T - 10, L, T + band * len(inds) - 6, t["axis"])
    s.line(X(.6), T - 14, X(.6), T + band * len(inds) - 6, t["ink2"], 1.2)
    s.text(X(.6) + 4, T - 18, "60% gap threshold", size=11, color=t["ink2"])
    lx = L
    for (area, c) in series:
        s.add(f'<rect x="{lx}" y="68" width="12" height="12" rx="3" fill="{c}"/>')
        s.text(lx + 18, 79, AREA[area], size=12, color=t["ink2"])
        lx += 100
    footer(s, "Source: Google Maps list results, 31 queries, 1,293 result cards, located by coordinates · 12 Dec 2026")
    s.save(f"supply-gap-{mode}.svg", "Supply gap by industry and area")


# --------------------------------------------------------------------------------------------
def demand(t, mode):
    kp = read_csv(TABLEAU / "demand_ranking.csv")
    high = [r for r in kp if int(r["Upper Bound - Tay Ninh"]) >= 1000]
    by = defaultdict(list)
    for r in sorted(high, key=lambda r: int(r["Demand Rank"])):
        by[r["Category"]].append(r["Keyword"])
    inds = sorted(by, key=lambda i: -len(by[i]))
    s = Svg(880, 310, t)
    header(s, f"The {len(high)} keywords searched 100–1K times a month, by industry",
           "New Tay Ninh province (incl. former Long An), average month Dec 2025 – Nov 2026")
    L, T, band, thick, unit = 150, 86, 38, 18, 22
    for i, ind in enumerate(inds):
        y = T + i * band
        n = len(by[ind])
        s.text(L - 14, y + 14, SHORT[ind], size=13, anchor="end")
        s.hbar(L, y, n * unit, thick, t["s1"] if i == 0 else t["muted"])
        s.text(L + n * unit + 8, y + 14, str(n), size=13, weight=650)
        kx = L + 9 * unit + 44
        max_chars = int((880 - kx - 24) / (12 * 0.56))
        lines, cur = [], ""
        for kw in by[ind]:
            nxt = f"{cur}, {kw}" if cur else kw
            if len(nxt) > max_chars:
                lines.append(cur + ",")
                cur = kw
            else:
                cur = nxt
        lines.append(cur)
        for j, ln in enumerate(lines[:2]):
            s.text(kx, y + 14 + j * 15, ln, size=12, color=t["ink2"])
    s.line(L, T - 6, L, T + band * len(inds) - 12, t["axis"])
    footer(s, "Source: Google Ads Keyword Planner, 53 keywords surveyed · collected 12 Dec 2026")
    s.save(f"demand-{mode}.svg", "High-demand keywords by industry")


# --------------------------------------------------------------------------------------------
def seasonality(t, mode):
    data = defaultdict(dict)
    for r in read_csv(TABLEAU / "seasonality_5y.csv"):
        if r["Region"] == "Vietnam":
            data[r["Category"]][int(r["Month"])] = float(r["Avg Interest (5y)"])
    order = ["Wood Furniture", "Signage & Advertising", "Packaging Printing", "General Printing"]
    s = Svg(880, 290, t)
    header(s, "When people search: monthly interest vs each industry's own average (= 100)",
           "Google Trends, Vietnam, 5-year mean per calendar month · above the line = busier than an average month")
    pw, gap, T, H = 190, 20, 104, 120
    lo, hi = 60, 140
    M = "JFMAMJJASOND"
    for k, ind in enumerate(order):
        x0 = 24 + k * (pw + gap)
        vals = data[ind]
        mean = sum(vals.values()) / 12
        idx = {m: v / mean * 100 if mean else 100 for m, v in vals.items()}
        X = lambda m: x0 + 8 + (m - 1) / 11 * (pw - 16)
        Y = lambda v: T + H - (min(max(v, lo), hi) - lo) / (hi - lo) * H
        s.text(x0, T - 18, SHORT[ind], size=13, weight=600)
        s.line(x0, Y(100), x0 + pw, Y(100), t["axis"])
        for m in range(1, 13):
            s.text(X(m), T + H + 16, M[m - 1], size=10, color=t["ink2"], anchor="middle")
        pts = " ".join(f"{X(m):.1f},{Y(idx[m]):.1f}" for m in range(1, 13))
        c = t["s1"]
        s.add(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2" '
              f'stroke-linejoin="round" stroke-linecap="round"/>')
        peak = max(range(1, 13), key=lambda m: idx[m])
        s.add(f'<circle cx="{X(peak):.1f}" cy="{Y(idx[peak]):.1f}" r="4.5" fill="{c}" '
              f'stroke="{t["surface"]}" stroke-width="2"/>')
        mon = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][peak - 1]
        lbl = f"{mon} peak"
        s.text(X(peak), max(Y(idx[peak]) - 9, T - 2), lbl, size=11, color=t["ink2"],
               anchor="end" if peak > 9 else "middle")
    s.text(24, T + H + 40, "Grey line = 100 (an average month). Corporate gifts is not shown: its national search "
           "volume is too low for a reliable monthly shape.", size=11, color=t["ink2"])
    footer(s, "Source: Google Trends, 5 benchmark keywords compared in one request, Dec 2021 – Dec 2026")
    s.save(f"seasonality-{mode}.svg", "Seasonality by industry")


def main():
    for mode, t in THEMES.items():
        headline_tiles(t, mode)
        opportunity(t, mode)
        supply_gap(t, mode)
        demand(t, mode)
        seasonality(t, mode)
    print(f"  wrote {len(list(OUT.glob('*.svg')))} charts to docs/img/")


if __name__ == "__main__":
    main()
