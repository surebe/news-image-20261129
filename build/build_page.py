# SV page builder — written from zero for the SUPER VERSION.
import json, math, os
import art as art2

HERE = os.path.dirname(os.path.abspath(__file__))
REGIONS = {1: "Europe", 2: "Middle East", 3: "East Asia", 4: "Europe", 5: "Middle East",
           6: "S. & C. Asia", 7: "Africa", 8: "Europe", 9: "N. America", 10: "Europe",
           11: "N. America", 12: "East Asia", 13: "Oceania", 14: "Oceania", 15: "Europe"}
PINS = [(40.4, -3.7, 1), (26.6, 56.3, 2), (25.0, 121.5, 3), (44.5, 11.3, 4), (25.5, 51.5, 5),
        (29.9, 69.6, 6), (12.0, 28.2, 7), (35.2, 24.9, 8), (39.0, -98.0, 9), (46.9, 7.4, 10),
        (28.5, -80.6, 11), (42.0, 113.0, 12), (-33.9, 151.2, 13), (-46.0, 168.0, 14), (50.4, 30.5, 15)]

CONTINENTS = [
 [(-168,66),(-140,70),(-120,71),(-100,69),(-88,68),(-82,62),(-78,58),(-70,46),(-74,40),(-79,33),(-81,26),(-85,30),(-90,21),(-97,16),(-92,15),(-86,13),(-83,9),(-92,15),(-104,20),(-113,28),(-122,37),(-124,47),(-133,57),(-155,60),(-166,60)],
 [(-79,9),(-71,12),(-63,10),(-54,5),(-50,0),(-44,-3),(-35,-8),(-39,-14),(-40,-22),(-48,-27),(-53,-34),(-58,-39),(-63,-42),(-66,-47),(-68,-52),(-70,-54),(-72,-50),(-74,-40),(-73,-32),(-70,-21),(-75,-15),(-79,-8),(-81,-4),(-79,1),(-77,5)],
 [(-10,36),(-9,44),(-2,49),(-4,50),(1,52),(6,54),(8,56),(6,58),(10,59),(18,56),(21,55),(24,58),(20,61),(24,66),(17,69),(26,71),(41,68),(46,65),(42,60),(33,55),(29,50),(27,45),(31,47),(23,40),(19,40),(16,38),(12,39),(9,37),(3,37),(-2,37),(-6,36)],
 [(-6,35),(1,36),(10,37),(12,34),(20,32),(29,31),(33,30),(36,27),(39,21),(41,15),(44,12),(49,11),(51,12),(47,4),(41,-3),(40,-11),(39,-19),(36,-23),(33,-28),(27,-34),(19,-35),(16,-31),(14,-24),(13,-16),(12,-9),(13,-4),(9,0),(9,4),(-8,5),(-13,8),(-17,15),(-16,21),(-15,26),(-12,29),(-9,32)],
 [(30,46),(40,48),(48,50),(55,51),(60,55),(68,58),(75,62),(85,66),(95,70),(105,72),(115,73),(125,72),(135,71),(145,70),(155,69),(165,68),(176,66),(179,64),(170,62),(160,58),(157,51),(150,45),(142,43),(141,39),(136,35),(130,33),(127,37),(122,38),(121,32),(121,26),(116,23),(109,20),(108,14),(106,9),(103,7),(100,12),(98,16),(94,17),(90,22),(87,21),(81,15),(78,8),(76,10),(73,19),(67,25),(61,25),(56,26),(52,27),(50,29),(48,29),(49,24),(53,17),(55,17),(58,20),(59,22),(55,25),(51,28),(48,30),(44,29),(42,31),(40,36),(36,36),(33,36),(30,36),(27,37),(30,41),(33,42)],
 [(95,6),(100,8),(105,4),(110,2),(115,-1),(120,-3),(125,-4),(131,-3),(136,-2),(141,-3),(141,-7),(136,-8),(130,-9),(124,-10),(119,-10),(113,-8),(107,-7),(101,-5),(96,-1)],
 [(113,-22),(114,-29),(116,-34),(119,-35),(125,-33),(130,-32),(133,-33),(136,-35),(139,-37),(141,-38),(146,-39),(150,-37),(153,-32),(153,-26),(150,-23),(146,-19),(143,-15),(142,-11),(138,-12),(136,-15),(135,-12),(132,-11),(129,-13),(126,-14),(122,-17),(118,-20)],
]

def _inside(x, y, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y):
            xin = (x2 - x1) * (y - y1) / (y2 - y1) + x1
            if x < xin:
                inside = not inside
    return inside

def world_map(w, h):
    cols, rows = 78, 30
    dots = []
    for r in range(rows):
        lat = 82 - r * (140 / (rows - 1))
        for c in range(cols):
            lon = -172 + c * (352 / (cols - 1))
            if any(_inside(lon, lat, p) for p in CONTINENTS):
                x = (c + 0.5) * w / cols
                y = (r + 0.5) * h / rows
                dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.55" fill="#b9c6d4"/>')
    pins = []
    for lat, lon, num in PINS:
        x = (lon + 172) / 352 * w
        y = (82 - lat) / 140 * h
        pins.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.4" fill="#b3231b"/>'
                    f'<text x="{x:.1f}" y="{y + 3.0:.1f}" font-family="sans-serif" font-size="7.6" font-weight="800" fill="#fff" text-anchor="middle">{num}</text>')
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid meet">{"".join(dots)}{"".join(pins)}</svg>'

def ruler_timeline(events, w):
    y_mid, H = 24, 52
    parts = [f'<line x1="6" y1="{y_mid}" x2="{w - 6}" y2="{y_mid}" stroke="#16324f" stroke-width="1.6"/>']
    for hr in range(0, 25, 2):
        x = 6 + (w - 12) * hr / 24
        parts.append(f'<line x1="{x:.1f}" y1="{y_mid - 3.4}" x2="{x:.1f}" y2="{y_mid + 3.4}" stroke="#16324f" stroke-width="1"/>')
        parts.append(f'<text x="{x:.1f}" y="{y_mid + 13}" font-family="sans-serif" font-size="6.4" fill="#5c5340" text-anchor="middle">{hr:02d}</text>')
    for i, ev in enumerate(events):
        x = 6 + (w - 12) * ev["t"] / 24
        above = i % 2 == 0
        yy = y_mid - 8 if above else y_mid + 21
        parts.append(f'<circle cx="{x:.1f}" cy="{y_mid}" r="2.6" fill="#b3231b"/>')
        anchor = 'end' if x > w - 42 else ('start' if x < 42 else 'middle')
        parts.append(f'<text x="{x:.1f}" y="{yy}" font-family="sans-serif" font-size="6.4" font-weight="700" fill="#22303c" text-anchor="{anchor}">{ev["what"]}</text>')
    return f'<svg width="{w}" height="{H}" viewBox="0 0 {w} {H}" preserveAspectRatio="xMidYMid meet">{"".join(parts)}</svg>'

CSS = """
@page { size: 768pt 768pt; margin: 0; }
* { margin: 0; padding: 0; box-sizing: border-box; }
body { width: 1024px; height: 1024px; overflow: hidden; background: #f6efdb; color: #22303c;
  font-family: "DejaVu Sans", sans-serif; padding: 9px 20px 4px; }
.mast { display: flex; justify-content: space-between; font-size: 9.6px; font-weight: 800; letter-spacing: 1.5px; color: #16324f; border-bottom: 2.6px solid #16324f; padding-bottom: 3px; }
h1 { font-family: "DejaVu Serif", serif; font-weight: 900; font-size: 45px; color: #16324f; line-height: 1.0; margin-top: 2px; }
.deck { font-family: "DejaVu Serif", serif; font-style: italic; font-size: 13.5px; color: #b3231b; margin-top: 2px; }
.stats { display: flex; border-top: 1.5px solid #c4b493; border-bottom: 1.5px solid #c4b493; margin-top: 5px; padding: 2px 0 3px; }
.stat { flex: 1; text-align: center; }
.stat b { font-family: "DejaVu Serif", serif; font-size: 19px; color: #16324f; display: block; line-height: 1.02; }
.stat span { font-size: 7.3px; color: #5c5340; }
.chips { display: flex; gap: 4px; margin-top: 3px; }
.chip { background: #16324f; color: #f6efdb; font-size: 7.9px; font-weight: 700; padding: 1.6px 6px; border-radius: 2px; }
.chip b { color: #f2c14e; }
.heroes { display: flex; gap: 10px; margin-top: 5px; }
.hero { flex: 1; border-top: 3.2px solid #16324f; }
.hero-art { position: relative; height: 88px; margin-top: 4px; }
.hero-art svg { width: 100%; height: 100%; display: block; }
.num { position: absolute; top: -7px; left: -4px; background: #b3231b; color: #fff; font-weight: 800; font-size: 12px; width: 21px; height: 21px; border-radius: 50%; text-align: center; line-height: 21px; }
.strip { position: absolute; bottom: 0; left: 0; background: #16324f; color: #f2c14e; font-size: 8.6px; font-weight: 800; padding: 2.2px 7px; letter-spacing: 0.6px; }
.kicker { font-size: 8.4px; font-weight: 800; letter-spacing: 1px; color: #b3231b; margin-top: 4px; }
.cert { float: right; font-size: 7.2px; font-weight: 800; color: #20507e; border: 1.2px solid #20507e; padding: 0.4px 4px; border-radius: 2px; }
.hero h2 { font-family: "DejaVu Serif", serif; font-size: 15.8px; line-height: 1.12; color: #16324f; margin-top: 2px; }
.hero p { font-size: 9.1px; line-height: 1.28; margin-top: 2px; }
.why { font-size: 8.4px; font-style: italic; color: #5c5340; margin-top: 2px; line-height: 1.24; }
.src { font-size: 7.2px; color: #8a7c5c; margin-top: 1px; }
.grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 3px 10px; margin-top: 3px; }
.card { border-top: 2.4px solid #16324f; }
.card-art { position: relative; height: 23px; margin-top: 3px; }
.card-art svg { width: 100%; height: 100%; display: block; }
.card .num { width: 16px; height: 16px; font-size: 9.5px; line-height: 16px; top: -5px; }
.card .strip { font-size: 7.4px; padding: 1.6px 5px; }
.card h3 { font-family: "DejaVu Serif", serif; font-size: 11.8px; line-height: 1.14; color: #16324f; margin-top: 2px; }
.card p { font-size: 8.4px; line-height: 1.24; margin-top: 1px; }
.card .kicker { font-size: 7.6px; margin-top: 3px; }
.bottom { display: flex; gap: 14px; margin-top: 4px; }
.liners { flex: 2.35; }
.liners h4, .rail h4 { font-size: 10px; font-weight: 800; letter-spacing: 1.1px; color: #16324f; border-bottom: 1.6px solid #16324f; padding-bottom: 2px; }
.liners h4 span { color: #b3231b; }
.cols { display: flex; gap: 16px; margin-top: 3px; }
.col { flex: 1; }
.liner { font-size: 7.6px; line-height: 1.12; margin-bottom: 0.3px; break-inside: avoid; }
.liner b { color: #b3231b; }
.liner .pl { font-weight: 800; color: #16324f; }
.liner .so { color: #8a7c5c; }
.lchip { background: #b3231b; color: #fff; font-size: 6px; font-weight: 800; padding: 0.4px 3px; border-radius: 2px; }
.rail { flex: 1; }
.rail .mapbox { margin-top: 3px; }
.rail .tl { margin-top: 2px; }
.datecheck { display: flex; gap: 10px; border: 2px solid #b3231b; background: #fdf3e3; margin-top: 4px; padding: 2px 10px 2px; }
.datecheck .lab { font-family: "DejaVu Serif", serif; font-weight: 900; font-size: 11px; color: #b3231b; line-height: 1.1; }
.datecheck table { font-size: 7.8px; line-height: 1.12; border-collapse: collapse; }
.datecheck td { padding: 0.4px 0; vertical-align: top; }
.datecheck td.k { font-weight: 800; color: #b3231b; white-space: nowrap; padding-right: 8px; }
.foot { display: flex; justify-content: space-between; font-size: 7.2px; color: #8a7c5c; margin-top: 1px; }
"""

def build():
    d = json.load(open(os.path.join(HERE, "stories.json")))
    total = len(d["heroes"]) + len(d["grid"]) + len(d["one_liners"])
    counts = {}
    for s in d["heroes"] + d["grid"]:
        counts[REGIONS[s["num"]]] = counts.get(REGIONS[s["num"]], 0) + 1
    for s in d["one_liners"]:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    chips = ''.join(f'<span class="chip">{r.upper()} <b>{n}</b></span>' for r, n in sorted(counts.items(), key=lambda kv: -kv[1]))
    stats = ''.join(f'<div class="stat"><b>{s["n"]}</b><span>{s["label"]}</span></div>' for s in d["stats"])
    heroes = ''
    for s in d["heroes"]:
        heroes += (f'<div class="hero"><div class="hero-art"><span class="num">{s["num"]}</span>{art2.scene(s["art"], 320, 88)}'
                   f'<span class="strip">{s["strip"]}</span></div>'
                   f'<div class="kicker">{s["kicker"]}<span class="cert">{s["cert"]}</span></div>'
                   f'<h2>{s["headline"]}</h2><p>{s["body"]}</p><div class="why">{s["why"]}</div>'
                   f'<div class="src">Sources: {s["source"]}</div></div>')
    cards = ''
    for s in d["grid"]:
        cards += (f'<div class="card"><div class="card-art"><span class="num">{s["num"]}</span>{art2.scene(s["art"], 320, 30)}'
                  f'<span class="strip">{s["strip"]}</span></div>'
                  f'<div class="kicker">{s["kicker"]}<span class="cert">{s["cert"]}</span></div>'
                  f'<h3>{s["headline"]}</h3><p>{s["body"]}</p><div class="src">{s["source"]}</div></div>')
    def liner_html(s):
        chip = f' <span class="lchip">{s["chip"]}</span>' if "chip" in s else ''
        return (f'<div class="liner"><b>{s["num"]}</b> <span class="pl">{s["place"]}</span> · {s["text"]} '
                f'<span class="so">({s["source"]})</span>{chip}</div>')
    half = (len(d["one_liners"]) + 1) // 2
    liners = ('<div class="col">' + ''.join(liner_html(s) for s in d["one_liners"][:half]) + '</div>'
              '<div class="col">' + ''.join(liner_html(s) for s in d["one_liners"][half:]) + '</div>')
    dc = d["date_check"]
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="mast"><span>THE WORLD IN ONE DAY</span><span>{total} DATED STORIES · {len(counts)} REGIONS · DAY 333 OF 2026</span></div>
<h1>{d["date_line"]}</h1>
<div class="deck">● {d["deck"]}</div>
<div class="stats">{stats}</div>
<div class="chips">{chips}</div>
<div class="heroes">{heroes}</div>
<div class="grid">{cards}</div>
<div class="bottom">
  <div class="liners"><h4>ALSO ON SUNDAY 29 NOVEMBER <span>· {len(d["one_liners"])} MORE DATED STORIES</span></h4><div class="cols">{liners}</div></div>
  <div class="rail"><h4>WHERE IT HAPPENED</h4><div class="mapbox">{world_map(272, 88)}</div>
  <h4 style="margin-top:5px">THE DAY IN UTC</h4><div class="tl">{ruler_timeline(d["timeline"], 272)}</div></div>
</div>
<div class="datecheck"><div class="lab">DATE<br>CHECK</div><table>
<tr><td class="k">IN</td><td>{dc["in"]}</td></tr>
<tr><td class="k">LEFT OUT</td><td>{dc["out"]}</td></tr>
<tr><td class="k">OUTLETS</td><td>{dc["method"]}</td></tr></table></div>
<div class="foot"><span>CONFIRMED: official count or several outlets · OFFICIAL: an authority's word · REPORTED: one outlet or witnesses · CLAIM: one side's word, unverified</span><span>Original drawn scenes · no photographs</span></div>
</body></html>"""
    out = os.path.join(HERE, "page.html")
    open(out, "w").write(html)
    print(f"wrote {out}: {total} stories, {len(counts)} regions, {len(html)} bytes html")
    return out

if __name__ == "__main__":
    build()
