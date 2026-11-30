"""Assemble page.html for the one-day news image from stories.json + art.py.

Counts on the page (stories, regions) are computed from the data itself,
so the masthead can never contradict the content. The world map is a
dot-matrix generated from assets/world.geo.json by point-in-polygon
sampling, with numbered pins for the pictured stories.

V2 (30 Nov): grid body type lifted 8.0 -> 8.3px and the vertical rhythm
tightened across the masthead, heroes and grid so the page still ends
with the DATE CHECK footer inside the 1024px frame.
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

import art  # noqa: E402

CERT_COLORS = {
    "CONFIRMED": "#1e7d46",
    "REPORTED": "#dd7f1a",
    "CLAIM": "#b3231b",
    "OFFICIAL": "#20507e",
    "VOTING": "#5b4a9e",
}

REGION_COLORS = {
    "Europe": "#20507e",
    "Middle East": "#d97a16",
    "East Asia": "#b3231b",
    "S. & C. Asia": "#1f8a8a",
    "SE Asia": "#3d9e4d",
    "N. America": "#10263e",
    "Latin Am.": "#57a639",
    "Africa": "#c78f0a",
    "Oceania": "#3f7fbf",
}


def esc(t):
    return (
        t.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


# ---------------------------------------------------------------- world map


def _ring_contains(ring, x, y):
    inside = False
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i][0], ring[i][1]
        x2, y2 = ring[(i + 1) % n][0], ring[(i + 1) % n][1]
        if (y1 > y) != (y2 > y):
            xin = (x2 - x1) * (y - y1) / (y2 - y1) + x1
            if x < xin:
                inside = not inside
    return inside


def _land_polys(geo):
    polys = []
    for feat in geo.get("features", []):
        geom = feat.get("geometry") or {}
        if geom.get("type") == "Polygon":
            polys.append(geom["coordinates"])
        elif geom.get("type") == "MultiPolygon":
            polys.extend(geom["coordinates"])
    return polys


def _is_land(polys, lon, lat):
    for poly in polys:
        inside = False
        for ring in poly:
            if _ring_contains(ring, lon, lat):
                inside = not inside
        if inside:
            return True
    return False


def world_map_svg(pins, w=238, h=96):
    with open(os.path.join(HERE, "assets", "world.geo.json")) as f:
        geo = json.load(f)
    polys = _land_polys(geo)
    lon0, lon1 = -168.0, 182.0
    lat0, lat1 = 80.0, -58.0
    cols, rows = 59, 24
    dots = []
    for r in range(rows):
        lat = lat0 + (lat1 - lat0) * r / (rows - 1)
        for c in range(cols):
            lon = lon0 + (lon1 - lon0) * c / (cols - 1)
            if _is_land(polys, lon, lat):
                x = (lon - lon0) / (lon1 - lon0) * w
                y = (lat0 - lat) / (lat0 - lat1) * h
                dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.55" fill="#b3a888"/>')
    pin_svg = []
    for p in pins:
        x = (p["lon"] - lon0) / (lon1 - lon0) * w
        y = (lat0 - p["lat"]) / (lat0 - lat1) * h
        pin_svg.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.6" fill="#b3231b"/>'
            f'<text x="{x:.1f}" y="{y + 2.6:.1f}" text-anchor="middle" '
            f'font-family="Noto Sans" font-size="7" font-weight="700" fill="#fff">{p["num"]}</text>'
        )
    return (
        f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">'
        + "".join(dots)
        + "".join(pin_svg)
        + "</svg>"
    )


# ---------------------------------------------------------------- cards


def cert_chip(cert):
    return f'<span class="cert" style="background:{CERT_COLORS[cert]}">{cert}</span>'


def hero_card(st):
    chart = ""
    if "chart" in st:
        rows = "".join(
            f'<div class="chart-row"><span class="chart-party">{esc(r["party"])}</span>'
            f'<span class="chart-bar" style="width:{r["w"]}px;background:{r["color"]}"></span>'
            f'<span class="chart-pct">{esc(r["pct"])}</span></div>'
            for r in st["chart"]
        )
        chart = f'<div class="chart">{rows}</div>'
    return f"""
    <article class="hero">
      <div class="hero-art">{art.scene(st['art'])}
        <div class="badge">{st['num']}</div>
        <div class="fact-strip">{esc(st['fact_strip'])}</div>
      </div>
      <div class="hero-body">
        <div class="kicker-row"><span class="kicker">{esc(st['kicker'])}</span>{cert_chip(st['cert'])}</div>
        <h2>{esc(st['headline'])}</h2>
        <p class="body">{esc(st['body'])}</p>
        {chart}
        <p class="why"><b>WHY IT MATTERS</b> {esc(st['why'])}</p>
        <div class="source">{esc(st['source'])}</div>
      </div>
    </article>"""


def grid_card(st):
    return f"""
    <article class="card">
      <div class="band"><span class="badge-sm">{st['num']}</span><span class="band-text">{esc(st['strip'])}</span></div>
      <div class="card-art">{art.scene(st['art'])}</div>
      <div class="card-body">
        <div class="kicker-row"><span class="kicker">{esc(st['kicker'])}</span>{cert_chip(st['cert'])}</div>
        <h3>{esc(st['headline'])}</h3>
        <p class="body">{esc(st['body'])}</p>
        <div class="source">{esc(st['source'])}</div>
      </div>
    </article>"""


def one_liner(st):
    chip = ""
    if "chip" in st:
        chip = f' <span class="cert cert-xs" style="background:{CERT_COLORS[st["chip"]]}">{st["chip"]}</span>'
    return (
        f'<div class="liner"><span class="liner-num">{st["num"]}</span> '
        f'<b>{esc(st["place"])}</b>: {esc(st["text"])} '
        f'<span class="liner-src">({esc(st["source"])})</span>{chip}</div>'
    )


# ---------------------------------------------------------------- page

CSS = """
@page { size: 1024px 1024px; margin: 0; }
* { margin: 0; padding: 0; box-sizing: border-box; }
body { width: 1024px; height: 1024px; padding: 8px 12px 8px; background: #f6efdd;
  font-family: "Noto Sans", sans-serif; color: #2b2b26; overflow: hidden; }
.masthead { display: flex; justify-content: space-between; font-size: 10px; font-weight: 700;
  letter-spacing: 1.6px; color: #16324f; padding-bottom: 3px; border-bottom: 2.6px solid #16324f; }
h1 { font-family: "Noto Serif", serif; font-weight: 900; font-size: 37.5px; color: #16324f;
  line-height: 1.0; margin-top: 2px; }
h1 .day-num { color: #b3231b; }
.deck { font-family: "Noto Serif", serif; font-style: italic; font-weight: 700; font-size: 14.4px;
  color: #b3231b; margin: 2px 0 4px; white-space: nowrap; }
.stats { display: flex; border-top: 1.4px solid #c4b493; border-bottom: 1.4px solid #c4b493; padding: 1px 0 1.5px; }
.stat { flex: 1; text-align: center; }
.stat + .stat { border-left: 1px solid #ddd0ae; }
.stat b { display: block; font-family: "Noto Serif", serif; font-weight: 800; font-size: 20px; color: #16324f; }
.stat span { font-size: 8px; letter-spacing: 0.4px; color: #7a6f57; text-transform: uppercase; white-space: nowrap; }
.chips { display: flex; gap: 4px; margin-top: 3px; }
.chip { flex: 1; text-align: center; color: #fff; font-size: 9.6px; font-weight: 700;
  letter-spacing: 0.6px; padding: 2px 0; border-radius: 2px; }
.timeline { display: flex; gap: 9px; background: #14181d; color: #f2ead2; margin-top: 3px;
  padding: 2px 9px; font-size: 10px; white-space: nowrap; overflow: hidden; }
.timeline b { color: #fff; letter-spacing: 0.8px; }
.timeline .t { color: #e8a812; font-weight: 700; }
.heroes { display: flex; gap: 9px; margin-top: 3px; }
.hero { flex: 1; border: 1.2px solid #b9a888; background: #fbf7ec; }
.hero-art { position: relative; height: 48px; }
.hero-art svg { width: 100%; height: 100%; display: block; }
.badge { position: absolute; top: 5px; left: 5px; width: 21px; height: 21px; border-radius: 50%;
  background: #b3231b; color: #fff; font-weight: 800; font-size: 12.5px; text-align: center; line-height: 21px; }
.fact-strip { position: absolute; left: 0; right: 0; bottom: 0; background: rgba(16,38,62,0.92);
  color: #fff; text-align: center; font-weight: 800; font-size: 11.5px; letter-spacing: 1.2px; padding: 3px 0; }
.hero-body { padding: 4px 8px 3px; }
.hero .body { font-size: 9.2px; line-height: 1.24; }
.kicker-row { display: flex; justify-content: space-between; align-items: center; }
.kicker { font-size: 9.3px; font-weight: 700; letter-spacing: 1.1px; color: #20507e; }
.cert { color: #fff; font-size: 7.8px; font-weight: 800; letter-spacing: 0.7px; padding: 1.6px 5px; border-radius: 2px; }
.cert-xs { font-size: 6.8px; padding: 0.8px 3.5px; }
.hero h2 { font-family: "Noto Serif", serif; font-weight: 800; font-size: 15.4px; line-height: 1.12; color: #16324f; margin: 2.5px 0 3.5px; }
.body { font-size: 10.2px; line-height: 1.3; color: #33322b; }
.why { font-size: 9.1px; line-height: 1.26; margin-top: 3px; color: #33322b; }
.why b { color: #b3231b; font-size: 8.6px; letter-spacing: 0.5px; }
.source { font-size: 8.3px; letter-spacing: 1px; color: #7a6f57; margin-top: 4.5px; font-weight: 600; }
.chart { margin-top: 4px; }
.chart-row { display: flex; align-items: center; gap: 5px; margin-top: 2px; }
.chart-party { font-size: 8.4px; font-weight: 700; width: 30px; color: #16324f; }
.chart-bar { height: 5px; display: inline-block; }
.chart-pct { font-size: 8.4px; font-weight: 700; color: #33322b; }
.chart-note { font-size: 8.8px; font-style: italic; color: #7a6f57; margin-top: 3px; }
.grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 4px; margin-top: 3px; }
.card { border: 1.2px solid #b9a888; background: #fbf7ec; overflow: hidden; }
.band { display: flex; align-items: center; background: #16324f; height: 13.5px; padding: 0 6px 0 3px; }
.badge-sm { min-width: 15.5px; height: 15.5px; border-radius: 50%; background: #b3231b; color: #fff;
  font-weight: 800; font-size: 9.5px; text-align: center; line-height: 15.5px; margin-right: 5px; padding: 0 2px; }
.band-text { color: #fff; font-size: 9px; font-weight: 800; letter-spacing: 0.9px; }
.card-art { height: 25.5px; }
.card-art svg { width: 100%; height: 100%; display: block; }
.card-body { padding: 2.5px 6.5px 2.5px; }
.card h3 { font-family: "Noto Serif", serif; font-weight: 800; font-size: 11.5px; line-height: 1.10; color: #16324f; margin: 2px 0 2.5px; }
.card .body { font-size: 8.3px; line-height: 1.12; }
.card .source { font-size: 7.6px; margin-top: 2px; }
.bottom { display: flex; gap: 10px; margin-top: 3px; }
.liners { flex: 1; }
.liners-head { display: flex; justify-content: space-between; align-items: baseline;
  border-bottom: 1.4px solid #16324f; padding-bottom: 2px; }
.liners-head b { font-size: 11px; letter-spacing: 0.7px; color: #16324f; }
.liners-head span { font-size: 8.6px; color: #7a6f57; font-style: italic; }
.liners-cols { columns: 3; column-gap: 14px; margin-top: 3px; }
.liner { font-size: 7.7px; line-height: 1.10; margin-bottom: 1.0px; break-inside: avoid; }
.liner-num { color: #b3231b; font-weight: 800; }
.liner-src { color: #7a6f57; }
.mapbox { width: 252px; border: 1.2px solid #b9a888; background: #fbf7ec; padding: 5px 7px 4px; }
.mapbox-head { display: flex; justify-content: space-between; align-items: baseline; }
.mapbox-head b { font-size: 10.5px; letter-spacing: 0.8px; color: #16324f; }
.mapbox-head span { font-size: 8.2px; color: #7a6f57; }
.mapbox svg { width: 100%; display: block; margin-top: 2px; }
.datecheck { display: flex; gap: 9px; border: 1.8px solid #b3231b; margin-top: 3px; padding: 3px 9px 3.5px; background: #fdf3e3; }
.datecheck .dc-label { color: #b3231b; font-weight: 800; font-size: 11px; letter-spacing: 0.6px; line-height: 1.15; }
.datecheck p { font-size: 8.4px; line-height: 1.24; color: #3a372e; }
"""


def build():
    with open(os.path.join(HERE, "stories.json")) as f:
        data = json.load(f)

    all_stories = data["heroes"] + data["grid"] + data["one_liners"]
    total = len(all_stories)
    regions = {}
    for st in all_stories:
        regions[st["region"]] = regions.get(st["region"], 0) + 1
    region_order = [
        "Europe", "Middle East", "East Asia", "S. & C. Asia", "SE Asia",
        "N. America", "Latin Am.", "Africa", "Oceania",
    ]
    chips = "".join(
        f'<div class="chip" style="background:{REGION_COLORS[r]}">{r.upper()} {regions[r]}</div>'
        for r in region_order
        if r in regions
    )
    stats = "".join(
        f'<div class="stat"><b>{esc(s["n"])}</b><span>{esc(s["label"])}</span></div>'
        for s in data["stats"]
    )
    timeline = '<span><b>SUNDAY IN UTC</b></span>' + "".join(
        f'<span><span class="t">{esc(t["t"])}</span> {esc(t["what"])}</span>'
        for t in data["timeline"]
    )
    heroes = "".join(hero_card(st) for st in data["heroes"])
    grid = "".join(grid_card(st) for st in data["grid"])
    liners = "".join(one_liner(st) for st in data["one_liners"])
    n_more = len(data["one_liners"])
    first_more = data["one_liners"][0]["num"]
    last_more = data["one_liners"][-1]["num"]
    map_svg = world_map_svg(data["pins"])
    n_pic = len(data["heroes"]) + len(data["grid"])

    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body>
  <div class="masthead"><span>THE WORLD IN ONE DAY</span>
    <span>{total} DATED STORIES · {len(regions)} REGIONS · ALL FROM SUNDAY 29 NOVEMBER 2026</span></div>
  <h1>Sunday <span class="day-num">29</span> November 2026</h1>
  <div class="deck">{esc(data['deck'])}</div>
  <div class="stats">{stats}</div>
  <div class="chips">{chips}</div>
  <div class="timeline">{timeline}</div>
  <section class="heroes">{heroes}</section>
  <section class="grid">{grid}</section>
  <section class="bottom">
    <div class="liners">
      <div class="liners-head"><b>ALSO ON SUNDAY 29 NOVEMBER — {n_more} MORE DATED STORIES</b>
      <span>numbers {first_more}–{last_more} · every item names its source</span></div>
      <div class="liners-cols">{liners}</div>
    </div>
    <div class="mapbox">
      <div class="mapbox-head"><b>WHERE IT HAPPENED</b><span>pins = pictured stories 1–{n_pic}</span></div>
      {map_svg}
    </div>
  </section>
  <footer class="datecheck"><div class="dc-label">DATE<br>CHECK</div><p>{esc(data['date_check'])}</p></footer>
</body></html>"""

    out = os.path.join(HERE, "page.html")
    with open(out, "w") as f:
        f.write(html)
    print(f"wrote {out}: {total} stories, {len(regions)} regions, {len(html)} bytes html")
    return out


if __name__ == "__main__":
    build()
