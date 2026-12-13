"""Health check for the published Tableau workbook: every dashboard must render.

    TABLEAU_PAT_NAME=... TABLEAU_PAT_SECRET=... python tools/check_tableau.py

Signs in to Tableau Cloud with a personal access token (read from the environment, never from
a file), lists the dashboards of the workbook and downloads each one as a PNG. A dashboard whose
data source is broken (for example an uploaded CSV that went missing) returns an error instead of
an image, so the script exits with status 1 and names the broken pages. Stdlib only.

Settings (environment, with defaults for this project):
  TABLEAU_SERVER   https://prod-apsoutheast-b.online.tableau.com
  TABLEAU_SITE     handtb2303-8e96e4678b
  TABLEAU_WORKBOOK Search Behavior Survey - Tay Ninh & Long An
  TABLEAU_SKIP     comma-separated view-name prefixes not to check (default "8_,9_": internal pages)
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "3.21"
SERVER = os.environ.get("TABLEAU_SERVER", "https://prod-apsoutheast-b.online.tableau.com").rstrip("/")
SITE = os.environ.get("TABLEAU_SITE", "handtb2303-8e96e4678b")
WORKBOOK = os.environ.get("TABLEAU_WORKBOOK", "Search Behavior Survey - Tay Ninh & Long An")
SKIP = [p for p in os.environ.get("TABLEAU_SKIP", "8_,9_,11_").split(",") if p]
MIN_PNG_BYTES = 5_000  # a rendered dashboard is far larger; an error page is a few hundred bytes


def call(method: str, path: str, token: str | None = None, body: dict | None = None) -> tuple[int, bytes, str]:
    req = urllib.request.Request(f"{SERVER}/api/{API}{path}", method=method,
                                 data=None if body is None else json.dumps(body).encode(),
                                 headers={"Accept": "application/json", "Content-Type": "application/json",
                                          **({"X-Tableau-Auth": token} if token else {})})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return r.status, r.read(), r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        return e.code, e.read(), e.headers.get("Content-Type", "")


def main() -> int:
    name = (os.environ.get("TABLEAU_PAT_NAME") or "").strip()
    secret = (os.environ.get("TABLEAU_PAT_SECRET") or "").strip()
    if not (name and secret):
        print("TABLEAU_PAT_NAME / TABLEAU_PAT_SECRET not set: skipping the Tableau check")
        return 0
    status, data, _ = call("POST", "/auth/signin", body={"credentials": {
        "personalAccessTokenName": name, "personalAccessTokenSecret": secret, "site": {"contentUrl": SITE}}})
    if status != 200:
        try:
            err = json.loads(data).get("error", {})
            detail = f" (Tableau error {err.get('code')}: {err.get('summary')})" if err else ""
        except ValueError:
            detail = ""
        print(f"sign-in failed: HTTP {status}{detail}. Check that TABLEAU_PAT_NAME matches the token name"
              f" and TABLEAU_PAT_SECRET is that token's secret, and that the token is not revoked or expired.")
        return 1
    cred = json.loads(data)["credentials"]
    token, site_id = cred["token"], cred["site"]["id"]
    try:
        q = urllib.parse.quote(f"name:eq:{WORKBOOK}", safe=":")
        status, data, _ = call("GET", f"/sites/{site_id}/workbooks?filter={q}", token)
        books = json.loads(data).get("workbooks", {}).get("workbook", []) if status == 200 else []
        if not books:
            print(f"workbook not found: {WORKBOOK!r} (HTTP {status})")
            return 1
        status, data, _ = call("GET", f"/sites/{site_id}/workbooks/{books[0]['id']}/views", token)
        views = json.loads(data)["views"]["view"]
        broken = []
        for v in sorted(views, key=lambda v: v["contentUrl"]):
            page = v["contentUrl"].split("/sheets/")[-1]
            if not page[:1].isdigit() or any(page.startswith(p) for p in SKIP):
                continue  # worksheets and internal pages are not part of the public report
            status, png, ctype = call("GET", f"/sites/{site_id}/views/{v['id']}/image?maxAge=1", token)
            ok = status == 200 and ctype.startswith("image/png") and len(png) >= MIN_PNG_BYTES
            print(f"{'OK  ' if ok else 'FAIL'} {page:<40} HTTP {status} {len(png):>8} bytes")
            if not ok:
                broken.append(page)
        if broken:
            print(f"\n{len(broken)} dashboard(s) do not render: {', '.join(broken)}")
            print("Fix: open the workbook in Edit, re-upload the missing CSV from the repo's tableau/ "
                  "folders (data source page > Edit Connection), publish, then run this check again.")
            return 1
        print("\nall dashboards render")
        return 0
    finally:
        call("POST", "/auth/signout", token)


if __name__ == "__main__":
    sys.exit(main())
