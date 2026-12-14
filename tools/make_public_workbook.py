"""Build the Tableau Public copy of the report from the Tableau Cloud workbook.

    python tools/make_public_workbook.py SOURCE.twbx OUTPUT.twbx

Tableau Public shows every viz *and its data* to anyone, so the public copy must not carry the
internal pages. This script:

1. removes the internal dashboards (8. Our Position vs Market, 9. Where to Play, 11. Survey vs Real Orders,
   12. Company Websites: the client's own site traffic), the worksheets
   only they use, and their window entries;
2. removes every data source no remaining worksheet uses, and its CSV inside the package; page 3's price table
   (public prices, built by the internal overlay) is renamed and moved out of Data/internal;
3. replaces each packaged CSV that has a public twin in the repo (tableau/*.csv and
   markets/*/tableau/*.csv) with that twin, so the public copy carries exactly the anonymised data
   that is already in this public repo (for example, the client's own site is labelled
   "Client-owned site", not by name);
4. refuses to write the output if any internal marker is still present.

The source .twbx (downloaded from Tableau Cloud) contains internal data: keep it outside the repo.
Stdlib only.
"""
from __future__ import annotations

import io
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DROP_DASHBOARDS = {"8. Our Position vs Market (internal)", "9. Where to Play", "11. Survey vs Real Orders (internal)", "12. Company Websites"}
# Text that must never reach the public copy (company name, internal page and file names).
FORBIDDEN = [r"\bGETA\b", r"cuonggeta", r"our_funnel", r"our_share_vs_market", r"our_position_by_industry",
             r"Our Sales Funnel", r"Our Leads vs Market", r"Our Facebook", r"inbound customers", r"validation_", r"Real Orders"]


# Sources built by the internal overlay whose content is public market data (page 3's price table, read from the
# report's published-price ranges): renamed and moved out of Data/internal so the internal markers stay out.
PUBLIC_SAFE = {"federated.validation_prices_summary": "federated.price_summary_public",
               # captions written for the internal edition: use the public repo's wording
               "'Own company' rows are the company's own website prices": "'Client-owned site' rows are the client's own website prices",
               "the company does not make them": "the client does not make them"}
MOVED = {"Data/price_summary/price_summary.csv": "Data/internal/price_summary.csv"}   # new path -> path in the source package


def public_twins() -> dict[str, Path]:
    files = list((ROOT / "tableau").glob("*.csv")) + list(ROOT.glob("markets/*/tableau/*.csv"))
    return {p.name: p for p in files}


def build(src: Path, out: Path) -> None:
    zin = zipfile.ZipFile(src)
    twb_name = next(n for n in zin.namelist() if n.endswith(".twb"))
    raw = zin.read(twb_name).decode("utf-8")
    for old, new in PUBLIC_SAFE.items():
        raw = raw.replace(old, new)
    for new, old in MOVED.items():
        d_old, f = old.rsplit("/", 1)
        raw = raw.replace(f"directory='{d_old}' filename='{f}'", f"directory='{new.rsplit('/', 1)[0]}' filename='{f}'")
    for prefix, uri in set(re.findall(r"xmlns:([\w.-]+)='([^']+)'", raw)):
        ET.register_namespace(prefix, uri)
    root = ET.fromstring(raw)

    dashboards = root.find("dashboards")
    worksheets = root.find("worksheets")
    windows = root.find("windows")

    def zone_sheets(dash: ET.Element) -> set[str]:
        return {z.get("name") for z in dash.iter("zone") if z.get("name")}

    dropped = [d for d in dashboards.findall("dashboard") if d.get("name") in DROP_DASHBOARDS]
    missing = DROP_DASHBOARDS - {d.get("name") for d in dropped}
    if missing:
        sys.exit(f"internal dashboards not found: {sorted(missing)}")
    kept_dashboards = [d for d in dashboards.findall("dashboard") if d not in dropped]
    used_by_kept = set().union(*(zone_sheets(d) for d in kept_dashboards))
    drop_sheets = set().union(*(zone_sheets(d) for d in dropped)) - used_by_kept
    for d in dropped:
        dashboards.remove(d)
    for w in list(worksheets):
        if w.get("name") in drop_sheets:
            worksheets.remove(w)
    gone = drop_sheets | DROP_DASHBOARDS
    for w in list(windows):
        if w.get("name") in gone:
            windows.remove(w)

    # Data sources still referenced by a worksheet (or by a dashboard filter / parameter).
    used_ds = {ds.get("name") for parent in (worksheets, dashboards) for ds in parent.iter("datasource")}
    datasources = root.find("datasources")
    keep_files: set[str] = set()
    for ds in list(datasources):
        name = ds.get("name")
        if name != "Parameters" and name not in used_ds:
            datasources.remove(ds)
            continue
        for c in ds.iter("connection"):
            if c.get("class") == "textscan" and c.get("filename"):
                keep_files.add(f"{c.get('directory')}/{c.get('filename')}")

    twb = ET.tostring(root, encoding="unicode")
    twb = "<?xml version='1.0' encoding='utf-8' ?>\n" + twb

    twins = public_twins()
    replaced, kept = [], []
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zout:
        zout.writestr(twb_name, twb.encode("utf-8"))
        for n in sorted(keep_files):
            if n == twb_name or MOVED.get(n, n) not in zin.namelist():
                continue
            base = n.rsplit("/", 1)[-1]
            data = zin.read(MOVED.get(n, n))
            if base in twins:
                new = twins[base].read_bytes()
                if new != data:
                    replaced.append(base)
                data = new
            kept.append(base)
            zout.writestr(n, data)

    text = twb + "".join(zipfile.ZipFile(io.BytesIO(buf.getvalue())).read(n).decode("utf-8", "ignore")
                         for n in keep_files)
    leaks = [p for p in FORBIDDEN if re.search(p, text, re.I)]
    if leaks:
        sys.exit(f"refusing to write: internal markers still present: {leaks}")

    out.write_bytes(buf.getvalue())
    print(f"dashboards kept: {len(kept_dashboards)}; worksheets dropped: {sorted(drop_sheets)}")
    print(f"data files kept: {len(kept)}; replaced with the repo's public copy: {replaced}")
    print(f"wrote {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    build(Path(sys.argv[1]), Path(sys.argv[2]))
