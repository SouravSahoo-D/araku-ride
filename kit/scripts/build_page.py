#!/usr/bin/env python3
"""Render a ride JSON into the ride page.

Usage:
  python3 build_page.py ride.json OUT_DIR

Writes two files into OUT_DIR:
  index.html          web version (Google Fonts), for publishing as an artifact
  index-offline.html  same page with fonts inlined, for the Android app assets
Also prints the app name, slug, applicationId and APK file name for ride.properties.
"""
import base64
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
FONTS = [
    ("Big Shoulders Display", 700, "big-shoulders-display-latin-700-normal.woff2"),
    ("Big Shoulders Display", 800, "big-shoulders-display-latin-800-normal.woff2"),
    ("Big Shoulders Display", 900, "big-shoulders-display-latin-900-normal.woff2"),
    ("DM Sans", 400, "dm-sans-latin-400-normal.woff2"),
    ("DM Sans", 500, "dm-sans-latin-500-normal.woff2"),
    ("DM Sans", 700, "dm-sans-latin-700-normal.woff2"),
]
WEB_FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800;900'
    '&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&display=swap" rel="stylesheet">'
)


def fail(msg):
    sys.exit("ride.json problem: " + msg)


def check(r):
    for k in ["title", "app", "hero", "figs", "route", "days", "stays", "notes", "kit", "shoot"]:
        if k not in r:
            fail(f"missing top-level key '{k}'")
    a = r["app"]
    for k in ["name", "slug", "appId", "file"]:
        if not a.get(k):
            fail(f"app.{k} is required")
    if not re.fullmatch(r"[a-z][a-z0-9]*", a["slug"]):
        fail("app.slug must be lowercase letters and digits, starting with a letter")
    if not re.fullmatch(r"[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+", a["appId"]):
        fail("app.appId must look like com.souravsahoo.ride.<slug>")
    if not re.fullmatch(r"[A-Za-z0-9._-]+", a["file"]):
        fail("app.file may use only letters, digits, dot, dash and underscore")
    if r["hero"].get("scene", "hills") not in ("hills", "coast"):
        fail("hero.scene must be 'hills' or 'coast'")
    if len(r["figs"]) != 4:
        fail("figs needs exactly 4 [value, label] pairs")
    cams = {c["id"] for c in r["kit"]} | {"ALL"}
    day_ns = [str(d["n"]) for d in r["days"]]
    for d in r["days"]:
        for s in d["stops"]:
            for k in ["time", "name", "tags", "q"]:
                if k not in s:
                    fail(f"day {d['n']} stop missing '{k}'")
    codes = set()
    for d in r["shoot"]:
        if str(d["n"]) not in day_ns:
            fail(f"shoot day {d['n']} has no matching ride day")
        for c in d["scenes"]:
            if c["code"] in codes:
                fail(f"duplicate scene code {c['code']}")
            codes.add(c["code"])
            for x in c["shots"]:
                if x["cam"] not in cams:
                    fail(f"{c['code']}: camera '{x['cam']}' is not a kit id {sorted(cams)}")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = sys.argv[1], sys.argv[2]
    r = json.load(open(src, encoding="utf-8"))
    check(r)
    tpl = open(os.path.join(ASSETS, "template.html"), encoding="utf-8").read()
    data = json.dumps(r, ensure_ascii=False).replace("</", "<\\/")
    page = (
        tpl.replace("__TITLE__", html.escape(r["title"]))
        .replace("__SEARCH__", html.escape(r.get("search", r["title"]), quote=True))
        .replace("/*RIDE_DATA*/null", data)
    )
    css = "".join(
        "@font-face{font-family:'%s';font-weight:%d;font-style:normal;font-display:swap;"
        "src:url(data:font/woff2;base64,%s) format('woff2')}"
        % (fam, w, base64.b64encode(open(os.path.join(ASSETS, "fonts", f), "rb").read()).decode())
        for fam, w, f in FONTS
    )
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page.replace("<!--FONTS-->", WEB_FONTS))
    open(os.path.join(out, "index-offline.html"), "w", encoding="utf-8").write(
        page.replace("<!--FONTS-->", "<style>" + css + "</style>")
    )
    a = r["app"]
    shots = sum(len(c["shots"]) for d in r["shoot"] for c in d["scenes"])
    print(f"ok: {len(r['days'])} days, {shots} shots")
    print(f"name={a['name']}\nappId={a['appId']}\nfile={a['file']}")


if __name__ == "__main__":
    main()
