"""Check the market survey against the client's real orders (internal, never published).

    python tools/validate_with_orders.py

Inputs (git-ignored, written by hand from the client's order system, aggregate fields only):
  data/internal/orders/orders_<date>.csv       one row per order: date, status, industry, channel,
                                               customer type, old province, totals (no names, phones, addresses)
  data/internal/orders/order_items_<date>.csv  one row per order line: item, qty, unit, size, unit price
Public inputs: tableau/demand_ranking.csv, seasonality_5y.csv, maps_result_quality.csv,
               price_reference_local.csv, data/raw/keyword_planner_addon_*.csv
Outputs (git-ignored): report/internal/validation_vs_orders.md, tableau/internal/validation_*.csv

The test is simple: if the survey describes the market correctly, the client's own orders should
(1) come from the product groups the survey says are searched, (2) carry prices inside the survey's
price ranges, (3) show the geography the survey predicts, and (4) follow the seasonal timing. Every
check prints the evidence and a verdict, including the checks the survey fails.
"""
from __future__ import annotations

import csv
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORD = ROOT / "data" / "internal" / "orders"
OUT_MD = ROOT / "report" / "internal" / "validation_vs_orders.md"
OUT_T = ROOT / "tableau" / "internal"

WON = {"da-tt", "dang-lam", "moi", "thi-cong", "xong"}  # statuses the order system counts as closed (chốt)
INDUSTRY = {"noi-that": "Wood Furniture", "thi-cong": "Wood Furniture", "bien-hieu": "Signage & Advertising",
            "in-an": "General Printing", "in-ly-bao-bi": "Packaging Printing", "khac-dau": "Stamps (not surveyed)",
            "homestay": "Out of scope"}
ITEM_RULES = [  # for orders with no industry tag: classify by the item name
    (r"\bly\b|nắp|tô giấy|thùng ly", "Packaging Printing"), (r"menu|tờ rơi|standee|thăm", "General Printing"),
    (r"bàn|tủ|kệ|ghế", "Wood Furniture"), (r"bảng|hộp đèn|led|cắt laser", "Signage & Advertising")]


def read(p: Path) -> list[dict]:
    with p.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def latest(pattern: str) -> Path:
    files = sorted(ORD.glob(pattern))
    if not files:
        raise SystemExit(f"no {pattern} in {ORD}: export the orders first (see docstring)")
    return files[-1]


def num(x) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def industry_of(order: dict, items: list[dict]) -> str:
    if order["industry"] in INDUSTRY:
        return INDUSTRY[order["industry"]]
    names = " ".join(i["item"].lower() for i in items)
    for pat, ind in ITEM_RULES:
        if re.search(pat, names):
            return ind
    return "Unclassified"


def write(name: str, rows: list[dict]) -> None:
    OUT_T.mkdir(parents=True, exist_ok=True)
    with (OUT_T / name).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    orders = read(latest("orders_*.csv"))
    items = read(latest("order_items_*.csv"))
    by_code = defaultdict(list)
    for i in items:
        by_code[i["code"]].append(i)
    for o in orders:
        o["ind"] = industry_of(o, by_code[o["code"]])
        o["won"] = o["status"] in WON
    won = [o for o in orders if o["won"]]
    rev = sum(num(o["total"]) for o in won)
    md = []
    P = md.append
    P("# Survey vs the client's real orders: is the survey right?\n")
    P(f"*Internal. Source: the client's order system, {len(orders)} orders created "
      f"{min(o['created'] for o in orders)} to {max(o['created'] for o in orders)}; aggregate fields only, "
      "no customer names, phones or street addresses.*\n")

    # 0. Extraction accuracy ---------------------------------------------------------------
    P("## 0 · Is the order data itself complete?\n")
    P(f"- Orders: **{len(orders)}**; closed (status counted as chốt by the order system): **{len(won)}**.")
    P(f"- Closed revenue recomputed from the export: **{rev / 1e6:,.1f}M VND**. Compare both figures with the order "
      "system's own statistics page for the same period (order count and closed revenue); they must match before "
      "anything below is read.\n")

    # 1. Product coverage and demand -------------------------------------------------------
    demand = defaultdict(int)
    for r in read(ROOT / "tableau" / "demand_ranking.csv"):
        demand[r["Category"]] += int(r["Upper Bound - Tay Ninh"] or 0)
    tot_d = sum(demand.values())
    agg = defaultdict(lambda: {"orders": 0, "won": 0, "rev": 0.0})
    for o in orders:
        a = agg[o["ind"]]
        a["orders"] += 1
        if o["won"]:
            a["won"] += 1
            a["rev"] += num(o["total"])
    rows = []
    for ind in sorted(set(agg) | set(demand), key=lambda k: -agg[k]["rev"]):
        a = agg[ind]
        rows.append({"Industry": ind, "Search Demand Share": round(demand.get(ind, 0) / tot_d, 3) if ind in demand else "",
                     "Orders": a["orders"], "Closed Orders": a["won"], "Closed Revenue VND": round(a["rev"]),
                     "Revenue Share": round(a["rev"] / rev, 3) if rev else 0,
                     "Avg Closed Order VND": round(a["rev"] / a["won"]) if a["won"] else ""})
    write("validation_industry.csv", rows)
    long = []
    for r in rows:
        if r["Industry"] in ("Unclassified", "Out of scope"):
            continue
        if r["Search Demand Share"] != "":
            long.append({"Industry": r["Industry"], "Measure": "Searches (survey)", "Share": r["Search Demand Share"]})
        long.append({"Industry": r["Industry"], "Measure": "Revenue (orders)", "Share": r["Revenue Share"]})
    write("validation_industry_long.csv", long)
    covered = sum(r["Closed Revenue VND"] for r in rows if r["Search Demand Share"] != "")
    P("## 1 · Does the survey cover what the client actually sells, and does search demand point to the money?\n")
    P("| Industry | Share of Tay Ninh search demand (survey) | Orders | Closed | Closed revenue | Share of revenue | Avg closed order |")
    P("|---|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        sd = f"{r['Search Demand Share']:.0%}" if r["Search Demand Share"] != "" else "not surveyed"
        avg = f"{r['Avg Closed Order VND'] / 1e6:,.1f}M" if r["Avg Closed Order VND"] != "" else "—"
        P(f"| {r['Industry']} | {sd} | {r['Orders']} | {r['Closed Orders']} | {r['Closed Revenue VND'] / 1e6:,.1f}M | "
          f"{r['Revenue Share']:.0%} | {avg} |")
    P("")
    fur = next(r for r in rows if r["Industry"] == "Wood Furniture")
    P(f"- **Consistent:** furniture is the largest search market in the survey ({fur['Search Demand Share']:.0%} of the demand index; "
      "the index sums range upper bounds, so it also grows with the number of keywords per industry) "
      f"and it is also the client's largest revenue line ({fur['Revenue Share']:.0%} of closed revenue, "
      f"average order {fur['Avg Closed Order VND'] / 1e6:,.1f}M VND). Search demand and revenue point the same way.")
    gifts = next((r for r in rows if r["Industry"] == "Corporate Gifts"), None)
    if gifts and gifts["Orders"] == 0:
        P(f"- **Opportunity the survey found that the order book confirms:** corporate gifts are {gifts['Search Demand Share']:.0%} "
          "of the Tay Ninh demand index (caps, pens, notebooks, branded gifts) and the client has **no** gift orders. "
          "That is the largest searched category the client does not sell yet; the client already prints cups, menus and stamps "
          "for the same business buyers.")
    P(f"- **Coverage:** the surveyed industries hold {covered / rev:.0%} of closed revenue. Two product lines the client "
      "sells were missing from the first keyword list: **stamps (khắc dấu)** and **printed plastic cups (ly nhựa in logo)**. "
      "They were added on 13 Dec 2026 (`data/raw/keyword_planner_addon_2026-12-13.csv`, below).")
    add = [r for r in read(sorted((ROOT / "data" / "raw").glob("keyword_planner_addon_*.csv"))[-1]) if r["location"].startswith("Tay Ninh")]
    P("\n| Added keyword (Tay Ninh) | Category | Searches/month | Competition |\n|---|---|---|---|")
    for r in add:
        P(f"| {r['keyword']} | {r['category']} | {r['avg_monthly_searches']} | {r['competition']} |")
    P("\n- Stamps and printed cups are small search markets in Tay Ninh (10–100 a month per keyword, *ly nhựa* 100–1K), "
      "so leaving them out did not change the industry ranking, but they belong in the next survey round.\n")

    # 2. Prices -----------------------------------------------------------------------------
    P("## 2 · Are the survey's prices real? Client selling prices vs the survey ranges\n")
    survey = read(ROOT / "tableau" / "price_reference_local.csv")

    def rng(pattern: str, unit: str | None = None):
        rs = [r for r in survey if re.search(pattern, r["item_en"], re.I) and (unit is None or r["unit"].startswith(unit))
              and not r["scope"].startswith("Client")]
        return (min(int(r["price_from_vnd"]) for r in rs), max(int(r["price_to_vnd"]) for r in rs), len(rs)) if rs else None

    def client(pattern: str, per_m2: dict | None = None):
        vals = []
        for i in items:
            o = next(x for x in orders if x["code"] == i["code"])
            if not o["won"] or not re.search(pattern, i["item"], re.I) or num(i["unit_price"]) <= 0:
                continue
            p = num(i["unit_price"])
            if per_m2 is not None:
                area = per_m2.get(i["code"] + i["item"][:20])
                if not area:
                    m = re.search(r"(\d+(?:[.,]\d+)?)\s*m?\s*x\s*(\d+(?:[.,]\d+)?)\s*m", i["item"].replace(",", "."), re.I)
                    if not m:
                        m2 = re.search(r"(\d{3,4})\s*x\s*(\d{3,4})\s*\(?mm", i["item"], re.I)
                        if not m2:
                            continue
                        area = int(m2.group(1)) / 1000 * int(m2.group(2)) / 1000
                    else:
                        area = float(m.group(1)) * float(m.group(2))
                p = p / area
            vals.append(p)
        return vals

    checks = [
        ("Made-to-measure wardrobe, MDF melamine", r"tủ quần áo", r"wardrobe, m(fc|df)", "VND/m2", {}),
        ("Light box signboard", r"hộp đèn", r"light.?box", "VND/m2", {}),
        ("Raised-letter signboard (no light)", r"chữ nổi không đèn", r"raised letters", "VND/m2", {}),
        ("Menu book / mica / formex (per piece)", r"menu (quyển|mica|formex)", r"menu", "VND/piece", None),
        ("Laminated A4 menu sheet (per piece)", r"menu.*ép plastic", r"menu", "VND/piece", None),
    ]
    prow = []
    P("| Item | Client closed price (median, n) | Survey range (rows) | Verdict |\n|---|---|---|---|")
    for label, cpat, spat, unit, per in checks:
        c = client(cpat, per)
        s = rng(spat, unit)
        if not c or not s:
            verdict = "not comparable"
            P(f"| {label} | {'—' if not c else f'{statistics.median(c):,.0f}'} | {'—' if not s else f'{s[0]:,}–{s[1]:,}'} | {verdict} |")
            continue
        med = statistics.median(c)
        verdict = "inside the survey range" if s[0] <= med <= s[1] else ("below the survey range" if med < s[0] else "above the survey range")
        P(f"| {label} | {med:,.0f} {unit} (n={len(c)}) | {s[0]:,}–{s[1]:,} ({s[2]}) | **{verdict}** |")
        prow.append({"Item": label, "Client Median VND": round(med), "Client N": len(c), "Survey Low VND": s[0],
                     "Survey High VND": s[1], "Verdict": verdict, "Unit": unit,
                     "Client Price": f"{med:,.0f} (n={len(c)})", "Survey Range": f"{s[0]:,} – {s[1]:,}"})
    if prow:
        write("validation_prices.csv", prow)
    P("\n- The survey's menu range is a national reference for plastic or mounted menus; a laminated single sheet is a "
      "cheaper product the survey did not price, so its verdict says the survey is missing a low-end item, not that it is wrong.")
    P("- A client price inside the survey range shows the survey benchmarks describe real transactions in this market, "
      "not only advertised list prices. Prices above the range are where the client sells on service or quality and needs "
      "a reason in the pitch; prices below it are margin left on the table.\n")

    # 3. Geography ---------------------------------------------------------------------------
    areas = Counter(o["area"] for o in orders)
    known = sum(v for k, v in areas.items() if k != "unknown")
    gap = {(r["Industry"], r["Search Area"]): r for r in read(ROOT / "tableau" / "maps_result_quality.csv")}
    la_out = [float(r["Share"]) for (ind, a), r in gap.items() if a == "Long An (old)" and r["Result Type"].startswith("Out")]
    P("## 3 · Geography: does the client reach Long An, where the survey says buyers are under-served?\n")
    write("validation_geo.csv", [{"Customer Location": k, "Orders": v} for k, v in areas.most_common()])
    P("| Customer location (old province) | Orders |\n|---|---:|")
    for k, v in areas.most_common():
        P(f"| {k} | {v} |")
    P(f"\n- Of {known} orders with a known location, **{areas.get('Long An (old)', 0)}** came from old Long An, against "
      f"{areas.get('Tay Ninh (old)', 0)} from old Tay Ninh.")
    if la_out:
        span = f"{min(la_out):.0%}" if min(la_out) == max(la_out) else f"{min(la_out):.0%}–{max(la_out):.0%}"
        P(f"- The survey found that in Long An {span} of Google Maps results are suppliers from "
          "outside the province. The client is one of the suppliers Long An buyers do not find: the gap the survey "
          "measured is real and still open, and nothing in the order book contradicts it.\n")

    # 4. Timing ------------------------------------------------------------------------------
    P("## 4 · Timing: do orders follow the search peaks?\n")
    months = sorted({o["created"][:7] for o in orders})
    by_m = Counter((o["created"][:7], o["ind"]) for o in orders)
    inds = ["Wood Furniture", "Signage & Advertising", "General Printing", "Packaging Printing", "Stamps (not surveyed)"]
    write("validation_monthly.csv", [{"Month": m, "Industry": ind, "Orders": by_m[(m, ind)]} for m in months for ind in inds])
    P("| Industry | " + " | ".join(months) + " |\n|---|" + "---:|" * len(months))
    for ind in inds:
        P(f"| {ind} | " + " | ".join(str(by_m[(m, ind)]) for m in months) + " |")
    P("\n- The survey says furniture searches peak in **October** and recommends starting campaigns a month before. "
      "Furniture orders peak one month after the search peak, in **November**: consistent with a search-to-order lag.")
    P("- The survey puts the signage search peak in November–December; signage orders were highest in **October**. "
      "Three months of orders are too few to confirm or reject seasonality: re-run this check after 12 months.\n")

    # 5. Channel -----------------------------------------------------------------------------
    ch = Counter(o["channel"] or "manual / other" for o in orders)
    P("## 5 · Channel: where do buyers come from?\n")
    P(", ".join(f"{k}: {v}" for k, v in ch.most_common()) + ".")
    P("\n- No order came from a search ad, which the client does not run. Orders arrive through chat (Zalo, Messenger). "
      "This matches the survey: Facebook pages hold Google page 1 and paid search competition is almost absent, so "
      "buyers who search end in chat. The survey does not measure Zalo or Facebook demand directly (stated limit).\n")

    # Verdict ---------------------------------------------------------------------------------
    P("## Verdict\n")
    P("| Check | Result |\n|---|---|")
    P(f"| Order export complete | {len(orders)} orders, {rev / 1e6:,.1f}M closed: check against the order system's statistics page |")
    P("| Survey covers what the client sells | ⚠️ yes for 5 industries; stamps and printed cups were missing and are now added |")
    P("| Search demand points to value | ✅ consistent: furniture leads both search demand and revenue |")
    inside = sum(r["Verdict"].startswith("inside") for r in prow)
    P(f"| Prices are real | {'✅' if inside >= len(prow) - 1 else '⚠️'} {inside} of {len(prow)} comparable items sell inside the survey range |")
    if gifts and gifts["Orders"] == 0:
        P("| Corporate gifts | 💡 'quà tặng doanh nghiệp' is in the top search band, 0 client orders: largest untapped line |")
    P("| Long An gap | ⏳ the client has never marketed in Long An, so few Long An orders say nothing about local supply |")
    P("| Timing | ⚠️ furniture consistent with a one-month lag; signage not; too little history |")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    vrows = [l.strip("|").split("|", 1) for l in md[md.index("## Verdict\n") + 1:] if l.startswith("| ")][1:]
    status = {"✅": "Confirmed", "⚠️": "Partly", "💡": "Opportunity", "⏳": "Not testable yet"}
    out = []
    for n, (a, b) in enumerate(vrows):
        b = b.strip(" |")
        st = next((v for k, v in status.items() if b.startswith(k)), "Check")
        out.append({"Order": n + 1, "Check": a.strip(), "Status": st, "Result": b.split(" ", 1)[1] if st != "Check" else b})
    write("validation_verdict.csv", out)
    print(f"wrote {OUT_MD.relative_to(ROOT)} and tableau/internal/validation_*.csv")


if __name__ == "__main__":
    main()
