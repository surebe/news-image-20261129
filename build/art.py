"""Scene illustrations for the one-day news page — v5 craft pass.

Same grammar as v1/v4 (one bold motif per strip, fixed palette), with the
render craft raised: vertical light gradients on skies and seas, radial
glows for sun, lamps, bursts and floodlights, soft ground shadows under
the main motifs, and sheen gradients on metal, glass and paper. Scenes are
composed natively for their strips: heroes at 320x52, grid at 240x26.
No text inside the art except the tally labels on the Taiwan scene.
"""

import math

NAVY = "#16324f"
INK = "#22303c"
RED = "#b3231b"
SKY = "#b9cbda"
SKY2 = "#d3e0ea"
SEA = "#7fa3b8"
SAND = "#ddd2b8"
GROUND = "#8a7a5c"
GREEN = "#3d7a37"
ORANGE = "#d97a16"
PURPLE = "#5b4a9e"
GREY = "#6b7f8f"


def _svg(w, h, inner):
    return (
        f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" '
        f'xmlns="http://www.w3.org/2000/svg">{inner}</svg>'
    )


def _rf(x, y, w, h, fill, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'


def _c(cx, cy, r, fill):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>'


def _p(points, fill, opacity=None):
    op = f' opacity="{opacity}"' if opacity else ""
    return f'<polygon points="{points}" fill="{fill}"{op}/>'


def _path(d, fill=None, stroke=None, sw=2, dash=None, opacity=None):
    s = f'<path d="{d}"'
    s += f' fill="{fill}"' if fill else ' fill="none"'
    if stroke:
        s += f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"'
    if dash:
        s += f' stroke-dasharray="{dash}"'
    if opacity:
        s += f' opacity="{opacity}"'
    return s + "/>"


def _lg(gid, stops, x1=0, y1=0, x2=0, y2=1):
    ss = "".join(
        f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{op}"' if op is not None else "") + "/>"
        for o, c, op in stops
    )
    return (
        f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
        f'gradientUnits="objectBoundingBox">{ss}</linearGradient>'
    )


def _rg(gid, stops):
    ss = "".join(
        f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{op}"' if op is not None else "") + "/>"
        for o, c, op in stops
    )
    return f'<radialGradient id="{gid}">{ss}</radialGradient>'


def _defs(*ds):
    return "<defs>" + "".join(ds) + "</defs>"


def _sh(cx, cy, rx, ry, op=0.16):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#16222e" opacity="{op}"/>'


def _person(x, y, s, colour):
    """A head-and-shoulders silhouette; (x, y) is the head centre."""
    return (
        _c(x, y, 5.2 * s, colour)
        + f'<path d="M {x - 8 * s} {y + 13 * s} a {8 * s} {7 * s} 0 0 1 {16 * s} 0 z" fill="{colour}"/>'
    )


# ---------------------------------------------------------------- heroes (320x52)


def ballot_box():
    s = _defs(
        _lg("bbSky", [(0, "#cfe0ec", None), (0.75, "#a9c2d6", None), (1, "#e6d9b8", None)]),
        _lg("bbBox", [(0, "#1d4066", None), (1, "#0e243c", None)]),
        _rg("bbSun", [(0, "#ffe9a8", 0.95), (0.55, "#ffd968", 0.38), (1, "#ffd968", 0)]),
    )
    s += _rf(0, 0, 320, 52, "url(#bbSky)")
    s += _c(298, 9, 17, "url(#bbSun)") + _c(298, 9, 5.4, "#ffe9a8")
    s += _rf(0, 0, 320, 6, RED) + _rf(0, 6, 320, 4, "#e8a812")
    s += _rf(0, 45, 320, 7, SAND)
    s += _sh(94, 48.6, 66, 2.6, 0.20)
    # ballot box, drawn big
    s += _rf(30, 16, 128, 32, "url(#bbBox)", 3)
    s += _rf(44, 9, 100, 11, "#0f2740", 2)
    s += _rf(76, 12.4, 38, 4, "#dfe9f2")
    # ballot paper dropping in, red check
    s += _path("M 118 0 L 142 3 L 136 22 L 112 19 Z", fill="#ffffff")
    s += _path("M 119 10 l 5.5 5.5 l 9.5 -12", stroke=RED, sw=3.2)
    # three voters, large, fully inside the strip
    s += _sh(245, 47.6, 62, 2.2, 0.18)
    for i, col in enumerate([RED, "#20507e", ORANGE]):
        s += _person(204 + i * 38, 16, 1.22, col)
    s += _rf(182, 46, 126, 3, GROUND)
    return _svg(320, 52, s)


def tanker():
    s = _defs(
        _lg("tkSky", [(0, "#7e6a8e", None), (0.55, "#c97a5e", None), (1, "#f0b269", None)]),
        _lg("tkSea", [(0, "#4d7d99", None), (1, "#2c5069", None)]),
        _lg("tkHull", [(0, "#454e57", None), (1, "#262c33", None)]),
        _rg("tkSun", [(0, "#fff3c4", 1), (0.4, "#ffcf7d", 0.55), (1, "#ffcf7d", 0)]),
        _rg("tkLamp", [(0, "#ffe9a8", 0.9), (1, "#ffe9a8", 0)]),
    )
    s += _rf(0, 0, 320, 33, "url(#tkSky)")
    s += _c(58, 26, 21, "url(#tkSun)") + _c(58, 26, 7.6, "#ffedb5")
    s += _rf(0, 31, 320, 21, "url(#tkSea)")
    s += _rf(0, 31, 320, 3, "#6f9db8")
    s += _path("M 30 45 h 52 M 96 48 h 66 M 178 44.6 h 44", stroke="#e8c9a0", sw=1.6, opacity="0.5")
    # tanker, hull filling the frame
    s += _p("14,42 262,42 248,51 30,51", "url(#tkHull)")
    s += _rf(14, 35, 248, 7, RED)
    s += _rf(30, 24, 168, 11, "#54626e")
    s += _rf(40, 15, 32, 9, "#76858f") + _rf(84, 15, 32, 9, "#76858f") + _rf(128, 15, 32, 9, "#76858f")
    for px in (56, 100, 144):
        s += _c(px, 19.5, 4.6, "url(#tkLamp)") + _c(px, 19.5, 1.7, "#ffe9a8")
    # bridge tower, kept fully inside the frame
    s += _rf(212, 6, 36, 29, "#e8e2d2")
    s += _rf(221, 2, 17, 6, "#c9c2ae")
    s += _rf(212, 15, 36, 3.4, NAVY)
    s += _c(230, 10.5, 4.2, "url(#tkLamp)") + _c(230, 10.5, 1.5, "#ffdf8a")
    # mine + dashed claim line
    s += _path("M 246 34 Q 268 18 282 22", stroke=RED, sw=2.4, dash="5 3")
    for dx, dy in [(0, -10), (7, -7), (10, 0), (7, 7), (0, 10), (-7, 7), (-10, 0), (-7, -7)]:
        s += _path(f"M 292 24 l {dx} {dy}", stroke=INK, sw=2.6)
    s += _c(292, 24, 7, INK)
    s += _c(289.5, 21.5, 2.2, "#9fb2c1")
    return _svg(320, 52, s)


def taiwan():
    s = _defs(
        _lg("twSea", [(0, "#a8c6d8", None), (1, "#6f97b3", None)]),
        _lg("twIsl", [(0, "#4c9440", None), (1, "#2f6b2c", None)]),
        _rg("twSun", [(0, "#fff3c4", 0.95), (0.6, "#ffdf8a", 0.4), (1, "#ffdf8a", 0)]),
        _lg("twBar1", [(0, "#2a5d8f", None), (1, "#173f66", None)]),
        _lg("twBar2", [(0, "#46ac57", None), (1, "#2c7a3a", None)]),
    )
    s += _rf(0, 0, 320, 52, "url(#twSea)")
    s += _c(36, 10, 15, "url(#twSun)") + _c(36, 10, 5, "#fff3c4")
    s += _sh(133, 50.4, 30, 2.2, 0.18)
    # island silhouette (stylised Taiwan), large and centred
    s += _p(
        "118,3 140,1 150,10 147,21 154,32 148,46 136,52 126,47 120,34 "
        "112,19 115,8",
        "url(#twIsl)",
    )
    s += _p("118,3 140,1 150,10 147,21 139,26 128,16 117,8", "#63b355", opacity="0.75")
    # check badge, large
    s += _c(178, 14, 13, "#ffffff") + _c(178, 14, 10.4, GREEN)
    s += _path("M 171.5 14 l 4.6 4.6 l 8.2 -9.2", stroke="#ffffff", sw=3)
    # tally bars with panel shadow
    s += _rf(216, 10, 96, 12, "#16222e", 0) .replace('fill="#16222e"', 'fill="#16222e" opacity="0.18"')
    s += _rf(214, 8, 96, 12, "url(#twBar1)")
    s += _rf(216, 24, 88, 12, "#16222e", 0).replace('fill="#16222e"', 'fill="#16222e" opacity="0.18"')
    s += _rf(214, 22, 88, 12, "url(#twBar2)")
    s += (
        '<text x="220" y="18.2" font-family="Noto Sans" font-size="9.5" '
        'font-weight="700" fill="#ffffff">KMT 11</text>'
        '<text x="220" y="32.2" font-family="Noto Sans" font-size="9.5" '
        'font-weight="700" fill="#ffffff">DPP 10</text>'
    )
    return _svg(320, 52, s)


# ---------------------------------------------------------------- grid scenes (240x26)


def dome_vote():
    s = _defs(
        _lg("dvSky", [(0, "#d7e5ef", None), (1, "#a9c2d6", None)]),
        _lg("dvDome", [(0, "#2a507a", None), (1, "#122c49", None)]),
        _rg("dvSun", [(0, "#ffe9a8", 0.95), (1, "#ffe9a8", 0)]),
    )
    s += _rf(0, 0, 240, 26, "url(#dvSky)")
    s += _c(212, 6, 10, "url(#dvSun)") + _c(212, 6, 3.6, "#f2d38a")
    s += _rf(0, 21, 240, 5, SAND)
    s += _sh(120, 22.4, 66, 1.8, 0.18)
    s += _p("58,21 58,12 182,12 182,21", "#e8e2d2")
    s += _path("M 72 12 a 48 15 0 0 1 96 0 z", fill="url(#dvDome)")
    s += _path("M 88 8.6 a 40 12 0 0 1 30 -4.4", stroke="#9fc2d8", sw=2.2, opacity="0.8")
    s += _rf(117.6, 0, 4.8, 5, NAVY) + _c(120, 1.5, 2.6, RED)
    for i in range(5):
        s += _rf(72 + i * 19, 14, 6.4, 7, "#b9c4cd")
    s += _person(30, 11, 0.9, RED) + _person(204, 12, 0.9, "#20507e")
    return _svg(240, 26, s)


def podiums():
    s = _defs(
        _lg("pdSky", [(0, "#dce9f2", None), (1, "#b9cbda", None)]),
        _lg("pdPod", [(0, "#1d4066", None), (1, "#0e243c", None)]),
    )
    s += _rf(0, 0, 240, 26, "url(#pdSky)")
    s += _rf(0, 22, 240, 4, SAND)
    s += _sh(73, 24, 26, 1.5, 0.18) + _sh(167, 24, 26, 1.5, 0.18)
    s += _rf(48, 1, 3.6, 13, GREY) + _rf(188, 1, 3.6, 13, GREY)
    s += _rf(51.6, 1, 28, 12, "#20507e") + _rf(160.4, 1, 28, 12, "#eef4f9")
    s += _path("M 163 3 l 10 0 l -6 8 l -10 0 z", fill="#ffffff", opacity="0.65")
    s += _p("52,15 94,15 88,25 58,25", "url(#pdPod)")
    s += _p("146,15 188,15 182,25 152,25", "url(#pdPod)")
    s += _path("M 94 16 q 26 -9 52 0", stroke=RED, sw=2.4, dash="5 3")
    s += _person(72, 7, 0.85, INK) + _person(168, 7, 0.85, INK)
    return _svg(240, 26, s)


def school_blast():
    s = _defs(
        _lg("sbSky", [(0, "#d7e5ef", None), (1, "#aec6da", None)]),
        _rg("sbGlow", [(0, "#ffd968", 0.85), (0.6, "#f69c3f", 0.4), (1, "#f69c3f", 0)]),
    )
    s += _rf(0, 0, 240, 26, "url(#sbSky)")
    s += _rf(0, 21, 240, 5, SAND)
    s += _sh(64, 22.6, 52, 1.7, 0.18)
    s += _rf(20, 8, 88, 14, "#e8e2d2")
    s += _p("12,8 64,0 116,8", RED)
    s += _rf(58, 13, 13, 9, NAVY)
    s += _rf(29, 11, 11, 7, "#9fc2d8") + _rf(88, 11, 11, 7, "#9fc2d8")
    s += _c(182, 13, 16, "url(#sbGlow)")
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        rad = 15 if i % 2 == 0 else 7.2
        pts.append(f"{182 + rad * math.cos(ang):.0f},{13 + rad * math.sin(ang) * 0.82:.0f}")
    s += _p(" ".join(pts), ORANGE)
    s += _c(182, 13, 5.4, "#f6c453")
    s += _c(216, 18, 3, GREY) + _c(226, 7, 2.4, GREY)
    return _svg(240, 26, s)


def wedding_strike():
    s = _defs(
        _lg("wsSky", [(0, "#d3dfe9", None), (1, "#a9bfcf", None)]),
        _lg("wsRoof", [(0, "#96683f", None), (1, "#66452a", None)]),
    )
    s += _rf(0, 0, 240, 26, "url(#wsSky)")
    s += _rf(0, 21, 240, 5, SAND)
    s += _sh(114, 22.6, 56, 1.7, 0.18)
    s += _rf(66, 10, 96, 12, "#e8e2d2")
    s += _p("56,10 114,1 172,10", "url(#wsRoof)")
    s += _rf(107, 14, 13, 8, NAVY)
    for i in range(4):
        s += _c(80 + i * 22, 6.5 - (3 if i % 2 else 0), 2.6, [RED, ORANGE, GREEN, RED][i])
    s += _path("M 192 -1 l 32 8 l -9 5.4 l -6.6 -2 l -4.4 6.4 l -3.4 -7.8 l -6.6 -2 z", fill=INK)
    s += _path("M 186 13 q -14 7 -28 8", stroke=GREY, sw=2.2, dash="4 3")
    s += _c(38, 16, 3, RED) + _c(24, 8, 2.4, RED)
    return _svg(240, 26, s)


def funeral():
    s = _defs(
        _lg("fnSky", [(0, "#d9e2e9", None), (1, "#b3c3cf", None)]),
        _lg("fnBox", [(0, "#ffffff", None), (1, "#d9d4c6", None)]),
    )
    s += _rf(0, 0, 240, 26, "url(#fnSky)")
    s += _rf(0, 21, 240, 5, "#9a8a6c")
    for bx in (16, 138):
        s += _sh(bx + 38, 19.6, 42, 1.6, 0.18)
        s += _rf(bx, 5, 76, 13, "url(#fnBox)")
        s += _rf(bx + 32, 7.6, 11, 3.6, RED) + _rf(bx + 35.7, 4.2, 3.6, 11, RED)
        s += _person(bx + 6, 13, 0.78, INK) + _person(bx + 68, 13, 0.78, INK)
    return _svg(240, 26, s)


def intercepts():
    s = _defs(
        _lg("icSky", [(0, "#1d344e", None), (1, "#476b8f", None)]),
        _rg("icGlow", [(0, "#ffd98a", 0.95), (0.55, "#f69c3f", 0.45), (1, "#f69c3f", 0)]),
    )
    s += _rf(0, 0, 240, 26, "url(#icSky)")
    s += _c(220, 5, 5, "#e8eef2")
    s += _p("0,26 0,15 30,15 30,26 52,26 52,10 78,10 78,26 108,26 108,17 134,17 134,26", "#1d2f42")
    s += _p("160,26 160,12 186,12 186,26 208,26 208,18 240,18 240,26", "#1d2f42")
    s += _path("M 12 25 Q 60 0 116 7", stroke="#f2d38a", sw=2.6)
    s += _path("M 52 25 Q 98 4 144 11", stroke="#f2d38a", sw=2.6)
    for cx, cy in [(120, 7), (148, 11)]:
        s += _c(cx, cy, 9, "url(#icGlow)")
        for dx, dy in [(0, -8), (6.4, -5), (8, 1), (4, 6.4), (-5, 5), (-8, -1), (-4, -6.4)]:
            s += _path(f"M {cx} {cy} l {dx} {dy}", stroke=ORANGE, sw=2.3)
        s += _c(cx, cy, 3.1, "#ffd98a")
    return _svg(240, 26, s)


def drones_night():
    s = _defs(
        _lg("dnSky", [(0, "#0e1e33", None), (1, "#2c4a6b", None)]),
        _rg("dnMoon", [(0, "#f4f8fb", 0.9), (1, "#f4f8fb", 0)]),
        _lg("dnBeam", [(0, "#f2d38a", 0.42), (1, "#f2d38a", 0.05)], x1=0.5, y1=0, x2=0.5, y2=1),
    )
    s += _rf(0, 0, 240, 26, "url(#dnSky)")
    s += _c(24, 5, 10, "url(#dnMoon)") + _c(24, 5, 4.4, "#e8eef2")
    s += _p("202,26 224,4 240,26", "url(#dnBeam)")
    for x, y, sc in [(52, 10, 1.25), (104, 15, 0.95), (152, 9, 1.4), (196, 16, 0.9)]:
        s += _path(f"M {x - 9 * sc} {y} h {18 * sc} M {x} {y - 4 * sc} v {8 * sc}", stroke="#0d1622", sw=3.2)
        s += _c(x, y, 3.2 * sc, "#0d1622")
        s += _c(x, y + 5.4 * sc, 1.5, RED)
    s += _rf(0, 23, 240, 3, "#122335")
    return _svg(240, 26, s)


def quake_city():
    s = _defs(
        _lg("qcSky", [(0, "#d7e5ef", None), (1, "#a9c2d6", None)]),
        _lg("qcBld", [(0, "#67798a", None), (1, "#414f5c", None)]),
    )
    s += _rf(0, 0, 240, 26, "url(#qcSky)")
    s += _p("4,21 4,9 22,9 22,21 34,21 34,4 54,4 54,21 68,21 68,12 84,12 84,21", "url(#qcBld)")
    s += _p("196,21 196,8 214,8 214,21 226,21 226,14 240,14 240,21", "#6b7c89")
    s += _rf(0, 21, 240, 5, SAND)
    s += _rf(94, 2, 76, 23, "#16222e").replace('fill="#16222e"', 'fill="#16222e" opacity="0.16"')
    s += _rf(92, 1, 76, 23, "#ffffff")
    s += _path("M 96 12.5 h 11 l 4 -8 l 6 16 l 4.6 -11 l 4 3.5 h 13 l 4 -6 l 4.6 6 h 13", stroke=RED, sw=2.4)
    return _svg(240, 26, s)


def swiss_ballot():
    s = _defs(
        _lg("swSky", [(0, "#dce9f2", None), (1, "#b4c9da", None)]),
        _lg("swRed", [(0, "#d2342a", None), (1, "#9c1f16", None)]),
        _lg("swCard", [(0, "#ffffff", None), (1, "#dde5ec", None)]),
    )
    s += _rf(0, 0, 240, 26, "url(#swSky)")
    s += _rf(0, 22, 240, 4, SAND)
    s += _sh(27, 24.4, 17, 1.4, 0.18)
    s += _rf(14, 1, 27, 27, "url(#swRed)", 2)
    s += _rf(24.5, 6.5, 6.6, 15, "#ffffff") + _rf(20.3, 10.7, 15, 6.6, "#ffffff")
    for i, col in enumerate(["#20507e", ORANGE, GREEN, PURPLE]):
        x = 58 + i * 36
        s += _sh(x + 15.5, 23.6, 17, 1.4, 0.16)
        s += _rf(x, 3.4, 31, 19, "url(#swCard)", 2)
        s += _rf(x, 3.4, 31, 6, col, 2)
        s += _c(x + 15.5, 15.6, 4.4, col)
    s += _person(216, 10, 0.85, NAVY)
    return _svg(240, 26, s)


def protest():
    s = _defs(
        _lg("prSky", [(0, "#d3dfe9", None), (1, "#a9bfcf", None)]),
        _lg("prBody", [(0, "#67798a", None), (1, "#414f5c", None)]),
        _lg("prFlag", [(0, "#d2342a", None), (1, "#9c1f16", None)]),
    )
    s += _rf(0, 0, 240, 26, "url(#prSky)")
    s += _rf(0, 21, 240, 5, "#9a8a6c")
    s += _sh(177, 23.4, 36, 1.6, 0.20)
    s += _rf(146, 8, 62, 14, "url(#prBody)", 2)
    s += _c(160, 23, 5, INK) + _c(192, 23, 5, INK)
    s += _rf(200, 2, 11, 10, "#76858f")
    s += _path("M 203 4 Q 128 -2 78 11", stroke="#7fb6d9", sw=4.4, opacity="0.75")
    s += _path("M 203 8 Q 138 2 90 15", stroke="#7fb6d9", sw=3, opacity="0.5")
    for i, col in enumerate([RED, NAVY, ORANGE, GREEN, PURPLE]):
        s += _person(18 + i * 15, 11, 0.85, col)
    s += _rf(8, 0, 3, 12, GREY) + _rf(11, -0.6, 17, 9, "url(#prFlag)")
    return _svg(240, 26, s)


def tennis():
    s = _defs(
        _lg("tnCourt", [(0, "#4c8a41", None), (1, "#2f6629", None)]),
        _lg("tnGold", [(0, "#f6cd55", None), (1, "#c78f0a", None)]),
        _rg("tnGlow", [(0, "#ffe9a8", 0.8), (1, "#ffe9a8", 0)]),
    )
    s += _rf(0, 0, 240, 26, "#7d9c6e")
    s += _p("24,24 90,6 150,6 216,24", "url(#tnCourt)")
    s += _path("M 24 24 L 90 6 M 216 24 L 150 6 M 46 17.6 L 194 17.6", stroke="#ffffff", sw=1.5)
    s += _path("M 38 20 L 202 20", stroke="#e8e2d2", sw=2.6)
    s += _c(118, 11.4, 4, "#e8f26a")
    s += _c(214, 6, 11, "url(#tnGlow)")
    s += _path("M 204 0 h 21 v 8 a 10.5 9.4 0 0 1 -21 0 z", fill="url(#tnGold)")
    s += _rf(211.6, 15.4, 5.8, 5.8, "url(#tnGold)") + _rf(207, 21.2, 16.6, 3.4, "#c78f0a")
    return _svg(240, 26, s)


def f1():
    s = _defs(
        _lg("f1Sky", [(0, "#131f2e", None), (1, "#33465e", None)]),
        _lg("f1Beam", [(0, "#f2d38a", 0.34), (1, "#f2d38a", 0.04)], x1=0.5, y1=0, x2=0.5, y2=1),
        _lg("f1Car", [(0, "#1d2f47", None), (1, "#05090f", None)]),
    )
    s += _rf(0, 0, 240, 26, "url(#f1Sky)")
    for x in (52, 178):
        s += _p(f"{x - 13},15 {x + 16},15 {x + 8},22 {x - 5},22", "url(#f1Beam)")
        s += _rf(x, 2, 3, 13, "#54626e")
        s += _c(x + 1.5, 2, 5.4, "#f2d38a")
    s += _rf(0, 21, 240, 5, "#171f29")
    s += _rf(0, 21, 240, 2.2, RED)
    # car silhouette, stretched large
    s += _path("M 40 20 l 6 -5.4 h 26 l 12 -6.2 h 44 l 16 6.2 h 22 l 8 5.4 z", fill="url(#f1Car)")
    s += _rf(32, 17, 15, 3.4, "#0d1622") + _rf(178, 15.6, 14, 4.4, "#0d1622")
    s += _c(72, 20.4, 7.4, "#05090f") + _c(72, 20.4, 3.4, "#76858f")
    s += _c(150, 20.4, 7.4, "#05090f") + _c(150, 20.4, 3.4, "#76858f")
    s += _path("M 88 10.6 q 22 -4.6 44 0", stroke=RED, sw=2.4)
    return _svg(240, 26, s)


SCENES = {
    "ballot_box": ballot_box,
    "tanker": tanker,
    "taiwan": taiwan,
    "dome_vote": dome_vote,
    "podiums": podiums,
    "school_blast": school_blast,
    "wedding_strike": wedding_strike,
    "funeral": funeral,
    "intercepts": intercepts,
    "drones_night": drones_night,
    "quake_city": quake_city,
    "swiss_ballot": swiss_ballot,
    "protest": protest,
    "tennis": tennis,
    "f1": f1,
}


def scene(name):
    return SCENES[name]()
