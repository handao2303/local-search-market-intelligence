"""Minimal Google Trends client (public web endpoints, no API key, standard library only)."""
import http.cookiejar
import json
import time
import urllib.error
import urllib.parse
import urllib.request

_cj = http.cookiejar.CookieJar()
_op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(_cj))
_op.addheaders = [("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131 Safari/537.36")]
_warmed = False


def get(url: str) -> dict:
    """GET a Trends endpoint; strips the anti-JSON prefix and backs off on HTTP 429."""
    global _warmed
    if not _warmed:
        _op.open("https://trends.google.com/trends/?geo=VN").read()  # obtain NID cookie
        _warmed = True
    for attempt in range(4):
        try:
            with _op.open(url, timeout=20) as r:
                t = r.read().decode("utf-8")
                return json.loads(t[t.index("{"):])
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(10 * (attempt + 1))
                continue
            raise
    raise RuntimeError("Google Trends rate limit: try again later")


def explore(items: list[dict]) -> list[dict]:
    req = {"comparisonItem": items, "category": 0, "property": ""}
    return get("https://trends.google.com/trends/api/explore?hl=vi&tz=-420&req="
               + urllib.parse.quote(json.dumps(req)))["widgets"]


def widget(kind: str, w: dict) -> dict:
    return get(f"https://trends.google.com/trends/api/widgetdata/{kind}?hl=vi&tz=-420&req="
               + urllib.parse.quote(json.dumps(w["request"])) + "&token=" + w["token"])
