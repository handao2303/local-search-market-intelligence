"""Build the internal Tableau workbook "Survey vs Real Orders" from tableau/internal/validation_*.csv.

    python tools/validate_with_orders.py        # writes the CSVs (internal, git-ignored)
    python tools/build_validation_workbook.py   # writes tableau/internal/Survey_vs_Orders_internal.twbx

The workbook holds the client's own order figures, so it is written to the git-ignored tableau/internal
folder and is never published to Tableau Public.
"""
from __future__ import annotations

import csv
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tableau" / "internal"
OUT = SRC / "Survey_vs_Orders_internal.twbx"
DASH = "Survey vs Real Orders"
REMOTE = {"string": 129, "integer": 20, "real": 5}

# datasource name -> (csv file, {column: (datatype, role, default format)})
SOURCES = {
    "industry": ("validation_industry_long.csv", {"Industry": ("string", "dimension", ""), "Measure": ("string", "dimension", ""),
                                                   "Share": ("real", "measure", "p0%")}),
    "geo": ("validation_geo.csv", {"Customer Location": ("string", "dimension", ""), "Orders": ("integer", "measure", "")}),
    "monthly": ("validation_monthly.csv", {"Month": ("string", "dimension", ""), "Industry": ("string", "dimension", ""),
                                           "Orders": ("integer", "measure", "")}),
    "prices": ("validation_prices.csv", {"Item": ("string", "dimension", ""), "Unit": ("string", "dimension", ""),
                                         "Client Price": ("string", "dimension", ""), "Survey Range": ("string", "dimension", ""),
                                         "Verdict": ("string", "dimension", "")}),
    "verdict": ("validation_verdict.csv", {"Order": ("string", "dimension", ""), "Check": ("string", "dimension", ""),
                                           "Status": ("string", "dimension", ""), "Result": ("string", "dimension", "")}),
}
COLORS = {  # fixed colours: survey = blue, orders = orange; status colours carry a word, never colour alone
    "industry": ("Measure", {"Searches (survey)": "#2f6db5", "Revenue (orders)": "#e08a2c"}),
    "monthly": ("Industry", {"Wood Furniture": "#2f6db5", "Signage & Advertising": "#e08a2c", "General Printing": "#3a9a5b",
                             "Packaging Printing": "#8a5cc2", "Stamps (not surveyed)": "#8c8c8c"}),
}


def ds_name(key: str) -> str:
    return f"federated.validation_{key}"


def datasource(key: str) -> str:
    fname, cols = SOURCES[key]
    header = next(csv.reader((SRC / fname).open(encoding="utf-8-sig")))
    tname = fname.replace(".csv", "")
    colxml = "".join(f"<column datatype='{cols[h][0] if h in cols else 'string'}' name={quoteattr(h)} ordinal='{i}' />"
                     for i, h in enumerate(header))
    meta = "".join(
        f"<metadata-record class='column'><remote-name>{escape(h)}</remote-name>"
        f"<remote-type>{REMOTE[cols.get(h, ('string',))[0]]}</remote-type><local-name>[{escape(h)}]</local-name>"
        f"<parent-name>[{fname}]</parent-name><remote-alias>{escape(h)}</remote-alias><ordinal>{i}</ordinal>"
        f"<local-type>{cols.get(h, ('string',))[0]}</local-type>"
        f"<aggregation>{'Sum' if cols.get(h, ('string',))[0] != 'string' else 'Count'}</aggregation>"
        f"<contains-null>true</contains-null></metadata-record>" for i, h in enumerate(header))
    fields = "".join(
        f"<column caption={quoteattr(c)} datatype='{t}'{f' default-format={quoteattr(fmt)}' if fmt else ''} name={quoteattr('[' + c + ']')} "
        f"role='{role}' type='{'quantitative' if role == 'measure' else 'nominal'}' />" for c, (t, role, fmt) in cols.items())
    style = ""
    if key in COLORS:
        field, mapping = COLORS[key]
        maps = "".join(f"<map to='{hexv}'><bucket>&quot;{escape(v)}&quot;</bucket></map>"
                       for v, hexv in mapping.items())
        style = (f"<column-instance column='[{field}]' derivation='None' name='[none:{field}:nk]' pivot='key' type='nominal' />"
                 f"<layout dim-ordering='alphabetic' measure-ordering='alphabetic' show-structure='true' />"
                 f"<style><style-rule element='mark'><encoding attr='color' field='[none:{field}:nk]' type='palette'>"
                 f"{maps}</encoding></style-rule></style>")
    return (
        f"<datasource caption='{tname}' inline='true' name='{ds_name(key)}' version='18.1'>"
        f"<connection class='federated'><named-connections><named-connection caption='{tname}' name='textscan.{key}'>"
        f"<connection class='textscan' directory='Data/internal' filename='{fname}' /></named-connection></named-connections>"
        f"<relation connection='textscan.{key}' name='{fname}' table='[{tname}#csv]' type='table'>"
        f"<columns character-set='UTF-8' header='yes' locale='en_US' separator=','>{colxml}</columns></relation>"
        f"<metadata-records>{meta}</metadata-records></connection>{fields}{style}</datasource>")


def inst(key: str, col: str, agg: str = "none") -> str:
    kind = "qk" if agg == "sum" else "nk"
    return f"[{ds_name(key)}].[{agg}:{col}:{kind}]"


def worksheet(name: str, title: str, subtitle: str, key: str, rows: list[str], cols: list[str], mark: str,
              color: str | None = None, text: str | None = None, sort: tuple[str, str, str] | None = None,
              labels: bool = True, widths: dict | None = None, cell: int | None = None) -> str:
    _, defs = SOURCES[key]
    used = {c for c, _ in [(r.split(":")[1], 0) for r in rows + cols + [x for x in (color, text) if x]]}
    if sort:
        used |= {sort[0], sort[1]}
    deps = ""
    for c in used:
        t, role, fmt = defs[c]
        deps += (f"<column datatype='{t}'{f' default-format={quoteattr(fmt)}' if fmt else ''} name={quoteattr('[' + c + ']')} "
                 f"role='{role}' type='{'quantitative' if role == 'measure' else 'nominal'}' />")
    for c in sorted(used):
        t, role, _ = defs[c]
        if role == "measure":
            deps += f"<column-instance column={quoteattr('[' + c + ']')} derivation='Sum' name={quoteattr('[sum:' + c + ':qk]')} pivot='key' type='quantitative' />"
        else:
            deps += f"<column-instance column={quoteattr('[' + c + ']')} derivation='None' name={quoteattr('[none:' + c + ':nk]')} pivot='key' type='nominal' />"

    def ref(spec: str) -> str:
        agg, col = spec.split(":")
        return inst(key, col, agg)

    shelf = lambda specs: " / ".join(ref(s) for s in specs) if len(specs) < 2 else "(" + " / ".join(ref(s) for s in specs) + ")"
    enc = ""
    if color:
        enc += f"<color column={quoteattr(ref(color))} />"
    if text:
        enc += f"<text column={quoteattr(ref(text))} />"
    sort_xml = (f"<computed-sort column={quoteattr(inst(key, sort[0]))} direction='{sort[2]}' using={quoteattr(inst(key, sort[1], 'sum'))} />"
                if sort else "")
    lab = ("<style><style-rule element='mark'><format attr='mark-labels-show' value='true' />"
           "<format attr='mark-labels-cull' value='true' /></style-rule></style>") if labels and mark != "Text" else ""
    table_style = ""
    if widths or cell:
        hdr = "".join(f"<format attr='width' field={quoteattr(inst(key, c))} value='{w}' />" for c, w in (widths or {}).items())
        table_style = ("<style>" + (f"<style-rule element='header'>{hdr}</style-rule>" if hdr else "")
                       + (f"<style-rule element='cell'><format attr='width' value='{cell}' /></style-rule>" if cell else "") + "</style>")
    else:
        table_style = "<style />"
    return (
        f"<worksheet name={quoteattr(name)}><layout-options><title><formatted-text>"
        f"<run bold='true' fontsize='12'>{escape(title)}</run><run>Æ&#10;</run><run fontcolor='#555555' fontsize='9'>{escape(subtitle)}</run>"
        f"</formatted-text></title></layout-options><table><view><datasources><datasource caption='{SOURCES[key][0][:-4]}' name='{ds_name(key)}' /></datasources>"
        f"<datasource-dependencies datasource='{ds_name(key)}'>{deps}</datasource-dependencies>{sort_xml}"
        f"<aggregation value='true' /></view>{table_style}<panes><pane selection-relaxation-option='selection-relaxation-allow'>"
        f"<view><breakdown value='auto' /></view><mark class='{mark}' /><encodings>{enc}</encodings>{lab}</pane></panes>"
        f"<rows>{shelf(rows) if rows else ''}</rows><cols>{shelf(cols) if cols else ''}</cols></table></worksheet>")


SHEETS = [
    ("V1 Verdict", "What the order book says about the survey", "One line per check; full evidence in report/internal/validation_vs_orders.md",
     "verdict", ["none:Order", "none:Check", "none:Status"], [], "Text", None, "none:Result", None, True,
     {"Order": 50, "Check": 260, "Status": 110}, 900),
    ("V2 Search vs Revenue", "Search demand and revenue point the same way",
     "Blue: Tay Ninh demand index (Keyword Planner, sum of range upper bounds; grows with keywords per industry). Orange: share of the client's closed revenue, Oct–Dec 2026. Gifts: in the top search band, no orders yet.",
     "industry", ["none:Industry", "none:Measure"], ["sum:Share"], "Bar", "none:Measure", None, ("Industry", "Share", "DESC")),
    ("V3 Price Check", "Client selling prices vs the survey's price ranges",
     "Median closed price per item; per m² where the order gives the size. Laminated sheets are a cheaper product the survey did not price.",
     "prices", ["none:Item", "none:Unit", "none:Client Price", "none:Survey Range"], [], "Text", None, "none:Verdict", None, True,
     {"Item": 215, "Unit": 70, "Client Price": 105, "Survey Range": 135}, 135),
    ("V4 Orders by Location", "Orders by customer location (old province)",
     "Long An: 46–64% of Maps results are HCMC or Binh Duong suppliers. The client has not marketed there yet, so this is not a test of that gap.",
     "geo", ["none:Customer Location"], ["sum:Orders"], "Bar", None, None, ("Customer Location", "Orders", "DESC")),
    ("V5 Orders by Month", "Orders by month and industry",
     "Number of orders. Survey search peaks: furniture October, signage November–December. Three months only: a signal, not proof.",
     "monthly", ["none:Industry"], ["none:Month"], "Text", None, "sum:Orders", None, True, {"Industry": 170}, 90),
]


def zone(zid: int, name: str, x: int, y: int, w: int, h: int) -> str:
    return f"<zone h='{h}' id='{zid}' name={quoteattr(name)} w='{w}' x='{x}' y='{y}' />"


def dashboard() -> str:
    title = ("<zone h='7000' id='2' type-v2='text' w='98000' x='1000' y='1000'><formatted-text>"
             f"<run bold='true' fontsize='18'>Survey vs Real Orders: is the search survey right?</run><run>Æ&#10;</run>"
             "<run fontcolor='#555555' fontsize='10'>The survey (Keyword Planner, Trends, Maps, price lists, Dec 2026) checked against "
             "the client's own orders, Oct–Dec 2026. Internal: contains the client's own figures.</run></formatted-text></zone>")
    n = [s[0] for s in SHEETS]
    body = (title + zone(3, n[0], 1000, 8000, 98000, 23000)
            + zone(4, n[1], 1000, 31000, 53000, 38000) + zone(5, n[2], 55000, 31000, 44000, 38000)
            + zone(6, n[3], 1000, 70000, 53000, 29000) + zone(7, n[4], 55000, 70000, 44000, 29000))
    return (f"<dashboard name={quoteattr(DASH)}><style /><size maxheight='1100' maxwidth='1400' minheight='1100' minwidth='1400' sizing-mode='fixed' />"
            f"<zones><zone h='100000' id='1' type-v2='layout-basic' w='100000' x='0' y='0'>"
            f"{body}</zone></zones></dashboard>")


def windows() -> str:
    ws = "".join(f"<window class='worksheet' name={quoteattr(s[0])}><cards><edge name='left'><strip size='160'><card type='marks' /></strip></edge>"
                 f"<edge name='top'><strip size='31'><card type='columns' /></strip><strip size='31'><card type='rows' /></strip></edge></cards></window>"
                 for s in SHEETS)
    vps = "".join(f"<viewpoint name={quoteattr(s[0])} />" for s in SHEETS)
    return f"<windows>{ws}<window class='dashboard' maximized='true' name={quoteattr(DASH)}><viewpoints>{vps}</viewpoints><active id='-1' /></window></windows>"


def main() -> None:
    sheets = "".join(worksheet(*s) for s in SHEETS)
    twb = ("<?xml version='1.0' encoding='utf-8' ?>\n"
           "<workbook original-version='18.1' source-build='2026.2.0 (20262.0.0.0)' source-platform='win' version='18.1' "
           "xmlns:user='http://www.tableausoftware.com/xml/user'><preferences />"
           f"<datasources>{''.join(datasource(k) for k in SOURCES)}</datasources>"
           f"<worksheets>{sheets}</worksheets><dashboards>{dashboard()}</dashboards>{windows()}</workbook>")
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("Survey_vs_Orders_internal.twb", twb)
        for fname, _ in SOURCES.values():
            z.write(SRC / fname, f"Data/internal/{fname}")
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
