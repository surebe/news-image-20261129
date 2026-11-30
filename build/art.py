"""Flat SVG scene illustrations for the one-day news page.

Every scene is drawn from simple shapes in a fixed palette (navy, cream,
crimson, muted region colours) so the whole page reads as one uniform
card grammar. Scenes are composed natively for their strips: heroes at
320x52, grid cards at 240x26. Each scene is ONE motif drawn large enough
to fill its strip — a single bold shape the eye catches at a glance, not
a diorama of small parts.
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


def _person(x, y, s, colour):
    """A head-and-shoulders silhouette; (x, y) is the head centre."""
    return (
        _c(x, y, 5.2 * s, colour)
        + f'<path d="M {x - 8 * s} {y + 13 * s} a {8 * s} {7 * s} 0 0 1 {16 * s} 0 z" fill="{colour}"/>'
    )


# ---------------------------------------------------------------- heroes (320x52)


def ballot_box():
    s = _rf(0, 0, 320, 52, SKY)
    s += _rf(0, 0, 320, 6, RED) + _rf(0, 6, 320, 4, "#e8a812")
    s += _rf(0, 45, 320, 7, SAND)
    # ballot box, drawn big
    s += _rf(30, 16, 128, 32, NAVY, 3)
    s += _rf(44, 9, 100, 11, "#0f2740", 2)
    s += _rf(76, 12.4, 38, 4, "#dfe9f2")
    # ballot paper dropping in, red check
    s += _path("M 118 0 L 142 3 L 136 22 L 112 19 Z", fill="#ffffff")
    s += _path("M 119 10 l 5.5 5.5 l 9.5 -12", stroke=RED, sw=3.2)
    # three voters, large
    for i, col in enumerate([RED, "#20507e", ORANGE]):
        s += _person(204 + i * 38, 26, 1.3, col)
    s += _rf(182, 46, 126, 3, GROUND)
    return _svg(320, 52, s)


def tanker():
    s = _rf(0, 0, 320, 52, SKY2)
    s += _c(292, 10, 9, "#f2d38a")
    s += _rf(0, 31, 320, 21, SEA)
    s += _rf(0, 31, 320, 3, "#5d87a0")
    # tanker, hull filling the frame
    s += _p("14,42 262,42 248,51 30,51", "#33393f")
    s += _rf(14, 35, 248, 7, RED)
    s += _rf(30, 24, 168, 11, "#54626e")
    s += _rf(40, 15, 32, 9, "#76858f") + _rf(84, 15, 32, 9, "#76858f") + _rf(128, 15, 32, 9, "#76858f")
    s += _rf(212, 4, 36, 31, "#e8e2d2")
    s += _rf(221, -2, 17, 8, "#c9c2ae")
    s += _rf(212, 13, 36, 3.4, NAVY)
    # mine + dashed claim line
    s += _path("M 246 34 Q 268 18 282 22", stroke=RED, sw=2.4, dash="5 3")
    for dx, dy in [(0, -10), (7, -7), (10, 0), (7, 7), (0, 10), (-7, 7), (-10, 0), (-7, -7)]:
        s += _path(f"M 292 24 l {dx} {dy}", stroke=INK, sw=2.6)
    s += _c(292, 24, 7, INK)
    s += _c(289.5, 21.5, 2.2, "#9fb2c1")
    return _svg(320, 52, s)


def taiwan():
    s = _rf(0, 0, 320, 52, "#8fb0c4")
    # island silhouette (stylised Taiwan), large and centred
    s += _p(
        "118,3 140,1 150,10 147,21 154,32 148,46 136,52 126,47 120,34 "
        "112,19 115,8",
        GREEN,
    )
    s += _p("118,3 140,1 150,10 147,21 139,26 128,16 117,8", "#57a047")
    # check badge, large
    s += _c(178, 14, 13, "#ffffff") + _c(178, 14, 10.4, GREEN)
    s += _path("M 171.5 14 l 4.6 4.6 l 8.2 -9.2", stroke="#ffffff", sw=3)
    # tally bars, taller
    s += _rf(214, 6, 96, 13, "#20507e")
    s += _rf(214, 23, 88, 13, "#3d9e4d")
    s += (
        '<text x="220" y="16.4" font-family="Noto Sans" font-size="9.5" '
        'font-weight="700" fill="#ffffff">KMT 11</text>'
        '<text x="220" y="33.4" font-family="Noto Sans" font-size="9.5" '
        'font-weight="700" fill="#ffffff">DPP 10</text>'
    )
    return _svg(320, 52, s)


# ---------------------------------------------------------------- grid scenes (240x26)


def dome_vote():
    s = _rf(0, 0, 240, 26, SKY)
    s += _c(212, 6, 6, "#f2d38a")
    s += _rf(0, 21, 240, 5, SAND)
    s += _p("58,21 58,12 182,12 182,21", "#e8e2d2")
    s += _path("M 72 12 a 48 15 0 0 1 96 0 z", fill=NAVY)
    s += _rf(117.6, -1, 4.8, 5, NAVY) + _c(120, 0.5, 2.6, RED)
    for i in range(5):
        s += _rf(72 + i * 19, 14, 6.4, 7, "#b9c4cd")
    s += _person(30, 11, 0.9, RED) + _person(204, 12, 0.9, "#20507e")
    return _svg(240, 26, s)


def podiums():
    s = _rf(0, 0, 240, 26, SKY2)
    s += _rf(0, 22, 240, 4, SAND)
    s += _rf(48, 1, 3.6, 13, GREY) + _rf(188, 1, 3.6, 13, GREY)
    s += _rf(51.6, 1, 28, 12, "#20507e") + _rf(160.4, 1, 28, 12, "#dfe9f2")
    s += _p("52,15 94,15 88,25 58,25", NAVY)
    s += _p("146,15 188,15 182,25 152,25", NAVY)
    s += _path("M 94 16 q 26 -9 52 0", stroke=RED, sw=2.4, dash="5 3")
    s += _person(72, 7, 0.85, INK) + _person(168, 7, 0.85, INK)
    return _svg(240, 26, s)


def school_blast():
    s = _rf(0, 0, 240, 26, SKY)
    s += _rf(0, 21, 240, 5, SAND)
    s += _rf(20, 8, 88, 14, "#e8e2d2")
    s += _p("12,8 64,0 116,8", RED)
    s += _rf(58, 13, 13, 9, NAVY)
    s += _rf(29, 11, 11, 7, "#9fc2d8") + _rf(88, 11, 11, 7, "#9fc2d8")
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
    s = _rf(0, 0, 240, 26, "#c4d3df")
    s += _rf(0, 21, 240, 5, SAND)
    s += _rf(66, 10, 96, 12, "#e8e2d2")
    s += _p("56,10 114,1 172,10", "#7a4a2b")
    s += _rf(107, 14, 13, 8, NAVY)
    for i in range(4):
        s += _c(80 + i * 22, 6.5 - (3 if i % 2 else 0), 2.6, [RED, ORANGE, GREEN, RED][i])
    s += _path("M 192 -1 l 32 8 l -9 5.4 l -6.6 -2 l -4.4 6.4 l -3.4 -7.8 l -6.6 -2 z", fill=INK)
    s += _path("M 186 13 q -14 7 -28 8", stroke=GREY, sw=2.2, dash="4 3")
    s += _c(38, 16, 3, RED) + _c(24, 8, 2.4, RED)
    return _svg(240, 26, s)


def funeral():
    s = _rf(0, 0, 240, 26, "#c9d6de")
    s += _rf(0, 21, 240, 5, "#9a8a6c")
    for bx in (16, 138):
        s += _rf(bx, 5, 76, 13, "#f2efe6")
        s += _rf(bx + 32, 7.6, 11, 3.6, RED) + _rf(bx + 35.7, 4.2, 3.6, 11, RED)
        s += _person(bx + 6, 13, 0.78, INK) + _person(bx + 68, 13, 0.78, INK)
    return _svg(240, 26, s)


def intercepts():
    s = _rf(0, 0, 240, 26, "#33506e")
    s += _c(220, 5, 5, "#e8eef2")
    s += _p("0,26 0,15 30,15 30,26 52,26 52,10 78,10 78,26 108,26 108,17 134,17 134,26", "#1d2f42")
    s += _p("160,26 160,12 186,12 186,26 208,26 208,18 240,18 240,26", "#1d2f42")
    s += _path("M 12 25 Q 60 0 116 7", stroke="#f2d38a", sw=2.6)
    s += _path("M 52 25 Q 98 4 144 11", stroke="#f2d38a", sw=2.6)
    for cx, cy in [(120, 7), (148, 11)]:
        for dx, dy in [(0, -8), (6.4, -5), (8, 1), (4, 6.4), (-5, 5), (-8, -1), (-4, -6.4)]:
            s += _path(f"M {cx} {cy} l {dx} {dy}", stroke=ORANGE, sw=2.3)
        s += _c(cx, cy, 3.1, "#ffd98a")
    return _svg(240, 26, s)


def drones_night():
    s = _rf(0, 0, 240, 26, "#1b2f47")
    s += _c(24, 5, 5.6, "#e8eef2")
    s += _p("202,26 224,4 240,26", "#f2d38a", opacity="0.30")
    for x, y, sc in [(52, 10, 1.25), (104, 15, 0.95), (152, 9, 1.4), (196, 16, 0.9)]:
        s += _path(f"M {x - 9 * sc} {y} h {18 * sc} M {x} {y - 4 * sc} v {8 * sc}", stroke="#0d1622", sw=3.2)
        s += _c(x, y, 3.2 * sc, "#0d1622")
        s += _c(x, y + 5.4 * sc, 1.5, RED)
    s += _rf(0, 23, 240, 3, "#122335")
    return _svg(240, 26, s)


def quake_city():
    s = _rf(0, 0, 240, 26, SKY)
    s += _p("4,21 4,9 22,9 22,21 34,21 34,4 54,4 54,21 68,21 68,12 84,12 84,21", "#54626e")
    s += _p("196,21 196,8 214,8 214,21 226,21 226,14 240,14 240,21", "#6b7c89")
    s += _rf(0, 21, 240, 5, SAND)
    s += _rf(92, 1, 76, 23, "#ffffff")
    s += _path("M 96 12.5 h 11 l 4 -8 l 6 16 l 4.6 -11 l 4 3.5 h 13 l 4 -6 l 4.6 6 h 13", stroke=RED, sw=2.4)
    return _svg(240, 26, s)


def swiss_ballot():
    s = _rf(0, 0, 240, 26, SKY2)
    s += _rf(0, 22, 240, 4, SAND)
    s += _rf(14, 1, 27, 27, RED, 2)
    s += _rf(24.5, 6.5, 6.6, 15, "#ffffff") + _rf(20.3, 10.7, 15, 6.6, "#ffffff")
    for i, col in enumerate(["#20507e", ORANGE, GREEN, PURPLE]):
        x = 58 + i * 36
        s += _rf(x, 3.4, 31, 19, "#ffffff", 2)
        s += _rf(x, 3.4, 31, 6, col, 2)
        s += _c(x + 15.5, 15.6, 4.4, col)
    s += _person(216, 10, 0.85, NAVY)
    return _svg(240, 26, s)


def protest():
    s = _rf(0, 0, 240, 26, "#c4d3df")
    s += _rf(0, 21, 240, 5, "#9a8a6c")
    s += _rf(146, 8, 62, 14, "#54626e", 2)
    s += _c(160, 23, 5, INK) + _c(192, 23, 5, INK)
    s += _rf(200, 2, 11, 10, "#76858f")
    s += _path("M 203 4 Q 128 -2 78 11", stroke="#7fb6d9", sw=4.4, opacity="0.75")
    s += _path("M 203 8 Q 138 2 90 15", stroke="#7fb6d9", sw=3, opacity="0.5")
    for i, col in enumerate([RED, NAVY, ORANGE, GREEN, PURPLE]):
        s += _person(18 + i * 15, 11, 0.85, col)
    s += _rf(8, 0, 3, 12, GREY) + _rf(11, -0.6, 17, 9, RED)
    return _svg(240, 26, s)


def tennis():
    s = _rf(0, 0, 240, 26, "#7d9c6e")
    s += _p("24,24 90,6 150,6 216,24", "#3d7a37")
    s += _path("M 24 24 L 90 6 M 216 24 L 150 6 M 46 17.6 L 194 17.6", stroke="#ffffff", sw=1.5)
    s += _path("M 38 20 L 202 20", stroke="#e8e2d2", sw=2.6)
    s += _c(118, 11.4, 4, "#e8f26a")
    s += _path("M 204 0 h 21 v 8 a 10.5 9.4 0 0 1 -21 0 z", fill="#e8a812")
    s += _rf(211.6, 15.4, 5.8, 5.8, "#e8a812") + _rf(207, 21.2, 16.6, 3.4, "#c78f0a")
    return _svg(240, 26, s)


def f1():
    s = _rf(0, 0, 240, 26, "#243447")
    for x in (52, 178):
        s += _rf(x, 2, 3, 13, "#54626e")
        s += _c(x + 1.5, 2, 5.4, "#f2d38a")
        s += _p(f"{x - 13},15 {x + 16},15 {x + 8},22 {x - 5},22", "#f2d38a", opacity="0.25")
    s += _rf(0, 21, 240, 5, "#171f29")
    s += _rf(0, 21, 240, 2.2, RED)
    # car silhouette, stretched large
    s += _path("M 40 20 l 6 -5.4 h 26 l 12 -6.2 h 44 l 16 6.2 h 22 l 8 5.4 z", fill="#0d1622")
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
