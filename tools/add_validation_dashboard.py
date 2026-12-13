"""Add the internal "Survey vs Real Orders" dashboard to the main survey workbook.

    python tools/validate_with_orders.py
    python tools/add_validation_dashboard.py <main workbook .twbx> <output .twbx>

The main workbook is the Cloud copy downloaded through the REST API (see tools/check_tableau.py for sign-in).
The dashboard, its five sheets and their CSVs are taken from tools/build_validation_workbook.py, so the
standalone and the merged versions stay identical. Running it again replaces the previous copy.
The output contains the client's order figures: keep it in tableau/internal (git-ignored). The public build
(tools/make_public_workbook.py) drops this dashboard and its data.
"""
from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_validation_workbook as b  # noqa: E402

DASH = "11. Survey vs Real Orders (internal)"


def strip_previous(twb: str) -> str:
    """Remove an earlier merge so the script can be re-run."""
    sheets = [s[0] for s in b.SHEETS]
    for key in b.SOURCES:
        twb = re.sub(rf"<datasource caption='[^']*' inline='true' name='{re.escape(b.ds_name(key))}'.*?</datasource>", "", twb, flags=re.S)
    for name in sheets:
        twb = re.sub(rf"<worksheet name='{re.escape(name)}'>.*?</worksheet>", "", twb, flags=re.S)
        twb = re.sub(rf"<window class='worksheet' name='{re.escape(name)}'>.*?</window>", "", twb, flags=re.S)
    q = re.escape(DASH)
    twb = re.sub(rf"<dashboard name='{q}'>.*?</dashboard>", "", twb, flags=re.S)
    twb = re.sub(rf"<window class='dashboard' maximized='true' name='{q}'>.*?</window>", "", twb, flags=re.S)
    return twb


def main() -> None:
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    b.DASH = DASH
    with zipfile.ZipFile(src) as z:
        names = z.namelist()
        twb_name = next(n for n in names if n.endswith(".twb"))
        twb = strip_previous(z.read(twb_name).decode("utf-8"))
        files = {n: z.read(n) for n in names if n != twb_name and not n.startswith("Data/internal/")}
    # the workbook-level <datasources> is the last one closed before <worksheets>; views have their own
    pos = twb.rfind("</datasources>", 0, twb.find("<worksheets>"))
    twb = twb[:pos] + "".join(b.datasource(k) for k in b.SOURCES) + twb[pos:]
    for tag, xml in [("worksheets", "".join(b.worksheet(*s) for s in b.SHEETS)),
                     ("dashboards", b.dashboard())]:
        assert twb.count(f"</{tag}>") == 1, tag
        twb = twb.replace(f"</{tag}>", xml + f"</{tag}>")
    windows = b.windows()[len("<windows>"):-len("</windows>")]
    assert twb.count("</windows>") == 1
    twb = twb.replace("</windows>", windows + "</windows>")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(twb_name, twb)
        for n, data in files.items():
            z.writestr(n, data)
        for fname, _ in b.SOURCES.values():
            z.write(b.SRC / fname, f"Data/internal/{fname}")
    print(f"wrote {out} ({len(b.SHEETS)} sheets + dashboard {DASH!r})")


if __name__ == "__main__":
    main()
