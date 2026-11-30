"""Flat SVG scene illustrations for the one-day news page.

Every scene is drawn from simple shapes in a fixed palette (navy, cream,
crimson, muted region colours) so the whole page reads as one uniform
card grammar. Scenes are composed natively for their strips: heroes at
320x52, grid cards at 240x26, so nothing important is cropped away.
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


def _r(x, y, w, h, fill, rx=0):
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
    s = _r(0, 0, 320, 52, SKY)
    s += _r(0, 0, 320, 6, RED) + _r(0, 6, 320, 4, "#e8a812")
    s += _r(0, 44, 320, 8, SAND)
    # ballot box
    s += _r(48, 18, 88, 28, NAVY, 3)
    s += _r(59, 12, 66, 9, "#0f2740", 2)
    s += _r(82, 15, 24, 3, "#dfe9f2")
    # ballot paper dropping in, red check
    s += _path("M 108 0 L 126 3 L 121 20 L 103 17 Z", fill="#ffffff")
    s += _path("M 108 9 l 4.5 4.5 l 8 -10", stroke=RED, sw=2.6)
    # voters queue
    for i, col in enumerate([RED, "#20507e", ORANGE, GREEN, PURPLE]):
        s += _person(192 + i * 25, 27, 0.95, col)
    s += _r(168, 45, 132, 2.6, GROUND)
    return _svg(320, 52, s)


def tanker():
    s = _r(0, 0, 320, 52, SKY2)
    s += _c(288, 9, 7, "#f2d38a")
    s += _r(0, 30, 320, 22, SEA)
    s += _r(0, 30, 320, 3, "#5d87a0")
    for i in range(5):
        s += _r(16 + i * 62, 44 + (i % 2) * 3, 28, 2, "#a8c4d4")
    # tanker
    s += _p("28,40 246,40 234,49 44,49", "#33393f")
    s += _r(28, 34, 218, 6, RED)
    s += _r(42, 25, 148, 9, "#54626e")
    s += _r(50, 18, 24, 7, "#76858f") + _r(88, 18, 24, 7, "#76858f") + _r(126, 18, 24, 7, "#76858f")
    s += _r(200, 8, 28, 26, "#e8e2d2")
    s += _r(207, 2, 13, 7, "#c9c2ae")
    s += _r(200, 14, 28, 2.6, NAVY)
    # mine + dashed claim line
    s += _path("M 232 32 Q 256 16 276 20", stroke=RED, sw=2, dash="4 3")
    for dx, dy in [(0, -8), (6, -6), (8, 0), (6, 6), (0, 8), (-6, 6), (-8, 0), (-6, -6)]:
        s += _path(f"M 284 22 l {dx} {dy}", stroke=INK, sw=2.2)
    s += _c(284, 22, 5.8, INK)
    s += _c(282, 20, 1.8, "#9fb2c1")
    return _svg(320, 52, s)


def taiwan():
    s = _r(0, 0, 320, 52, "#8fb0c4")
    for i in range(4):
        s += _r(12 + i * 82, 45 + (i % 2) * 3, 30, 2, "#c3d6e2")
    # island silhouette (stylised Taiwan), centred in the frame
    s += _p(
        "128,4 142,2 149,10 147,20 152,30 147,42 138,50 131,46 127,34 "
        "121,20 123,10",
        GREEN,
    )
    s += _p("128,4 142,2 149,10 147,20 141,24 132,16 126,9", "#57a047")
    # check badge
    s += _c(172, 13, 10, "#ffffff") + _c(172, 13, 8, GREEN)
    s += _path("M 167 13 l 3.6 3.6 l 6.4 -7.2", stroke="#ffffff", sw=2.4)
    # tally bars
    s += _r(212, 7, 92, 10, "#20507e")
    s += _r(212, 20, 84, 10, "#3d9e4d")
    s += (
        '<text x="217" y="15" font-family="Noto Sans" font-size="8" '
        'font-weight="700" fill="#ffffff">KMT 11</text>'
        '<text x="217" y="28" font-family="Noto Sans" font-size="8" '
        'font-weight="700" fill="#ffffff">DPP 10</text>'
    )
    return _svg(320, 52, s)


# ---------------------------------------------------------------- grid scenes (240x26)


def dome_vote():
    s = _r(0, 0, 240, 26, SKY)
    s += _c(208, 6, 5, "#f2d38a")
    s += _r(0, 21, 240, 5, SAND)
    s += _p("72,21 72,12 168,12 168,21", "#e8e2d2")
    s += _path("M 88 12 a 32 13 0 0 1 64 0 z", fill=NAVY)
    s += _r(118, 0, 4, 4, NAVY) + _c(120, 1.5, 2, RED)
    for i in range(5):
        s += _r(82 + i * 16, 14, 5, 7, "#b9c4cd")
    s += _person(36, 12, 0.72, RED) + _person(198, 13, 0.72, "#20507e")
    return _svg(240, 26, s)


def podiums():
    s = _r(0, 0, 240, 26, SKY2)
    s += _r(0, 22, 240, 4, SAND)
    s += _r(56, 2, 3, 12, GREY) + _r(181, 2, 3, 12, GREY)
    s += _r(59, 2, 22, 10, "#20507e") + _r(159, 2, 22, 10, "#dfe9f2")
    s += _p("60,14 90,14 85,24 65,24", NAVY)
    s += _p("150,14 180,14 175,24 155,24", NAVY)
    s += _path("M 90 15 q 30 -8 60 0", stroke=RED, sw=2, dash="4 3")
    s += _person(75, 8, 0.66, INK) + _person(165, 8, 0.66, INK)
    return _svg(240, 26, s)


def school_blast():
    s = _r(0, 0, 240, 26, SKY)
    s += _r(0, 21, 240, 5, SAND)
    s += _r(26, 9, 72, 13, "#e8e2d2")
    s += _p("20,9 62,1 104,9", RED)
    s += _r(56, 14, 11, 8, NAVY)
    s += _r(34, 12, 9, 6, "#9fc2d8") + _r(82, 12, 9, 6, "#9fc2d8")
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        rad = 12.5 if i % 2 == 0 else 6
        pts.append(f"{170 + rad * math.cos(ang):.0f},{13 + rad * math.sin(ang) * 0.8:.0f}")
    s += _p(" ".join(pts), ORANGE)
    s += _c(170, 13, 4.4, "#f6c453")
    s += _c(204, 19, 2.4, GREY) + _c(220, 9, 2, GREY) + _c(196, 4, 1.8, GREY)
    return _svg(240, 26, s)


def wedding_strike():
    s = _r(0, 0, 240, 26, "#c4d3df")
    s += _r(0, 21, 240, 5, SAND)
    s += _r(82, 11, 76, 11, "#e8e2d2")
    s += _p("74,11 120,3 166,11", "#7a4a2b")
    s += _r(113, 15, 11, 7, NAVY)
    for i in range(6):
        s += _c(88 + i * 13, 9 - (3 if i % 2 else 0), 1.9, [RED, ORANGE, GREEN][i % 3])
    s += _path("M 198 1 l 24 6 l -7 4 l -5 -1.6 l -3.4 5 l -2.6 -6 l -5 -1.6 z", fill=INK)
    s += _path("M 192 12 q -12 6 -24 7", stroke=GREY, sw=1.8, dash="3.4 2.6")
    s += _c(48, 17, 2.4, RED) + _c(34, 10, 1.9, RED)
    return _svg(240, 26, s)


def funeral():
    s = _r(0, 0, 240, 26, "#c9d6de")
    s += _r(0, 21, 240, 5, "#9a8a6c")
    for bx in (30, 134):
        s += _r(bx, 7, 58, 10, "#f2efe6")
        s += _r(bx + 24, 9.4, 9, 3, RED) + _r(bx + 27, 6.4, 3, 9, RED)
        s += _person(bx + 5, 15, 0.6, INK) + _person(bx + 50, 15, 0.6, INK)
    return _svg(240, 26, s)


def intercepts():
    s = _r(0, 0, 240, 26, "#33506e")
    s += _c(218, 5, 4, "#e8eef2")
    s += _p("0,26 0,16 24,16 24,26 42,26 42,11 64,11 64,26 90,26 90,18 118,18 118,26", "#1d2f42")
    s += _p("148,26 148,13 170,13 170,26 194,26 194,19 240,19 240,26", "#1d2f42")
    s += _path("M 16 24 Q 62 2 112 8", stroke="#f2d38a", sw=2)
    s += _path("M 54 24 Q 96 6 138 12", stroke="#f2d38a", sw=2)
    for cx, cy in [(116, 8), (142, 12)]:
        for dx, dy in [(0, -6), (5, -4), (6, 1), (3, 5), (-4, 4), (-6, -1), (-3, -5)]:
            s += _path(f"M {cx} {cy} l {dx} {dy}", stroke=ORANGE, sw=1.8)
        s += _c(cx, cy, 2.4, "#ffd98a")
    return _svg(240, 26, s)


def drones_night():
    s = _r(0, 0, 240, 26, "#1b2f47")
    s += _c(26, 5, 4.4, "#e8eef2")
    for x, y in [(66, 4), (148, 3), (206, 6), (104, 7)]:
        s += _c(x, y, 1.1, "#cfe0ee")
    s += _p("204,26 224,6 240,26", "#f2d38a", opacity="0.30")
    for x, y, sc in [(48, 10, 0.9), (98, 14, 0.72), (146, 9, 1.0), (188, 16, 0.66)]:
        s += _path(f"M {x - 8 * sc} {y} h {16 * sc} M {x} {y - 3.4 * sc} v {6.8 * sc}", stroke="#0d1622", sw=2.6)
        s += _c(x, y, 2.6 * sc, "#0d1622")
        s += _c(x, y + 4.4 * sc, 1.2, RED)
    s += _r(0, 23, 240, 3, "#122335")
    return _svg(240, 26, s)


def quake_city():
    s = _r(0, 0, 240, 26, SKY)
    s += _p("8,21 8,8 28,8 28,21 42,21 42,3 64,3 64,21 80,21 80,11 100,11 100,21", "#54626e")
    s += _p("146,21 146,7 166,7 166,21 180,21 180,13 200,13 200,21 228,21 228,21", "#6b7c89")
    s += _r(0, 21, 240, 5, SAND)
    s += _path("M 92 23.4 l 9 -3 l 7 4 l 9 -3.4 l 7 3", stroke=INK, sw=1.8)
    s += _r(108, 2, 62, 20, "#ffffff")
    s += _path("M 111 12 h 10 l 3.4 -6 l 5 12 l 4 -9 l 3.4 3 h 12 l 3.4 -4.4 l 4 4.4 h 11", stroke=RED, sw=1.8)
    return _svg(240, 26, s)


def swiss_ballot():
    s = _r(0, 0, 240, 26, SKY2)
    s += _r(0, 22, 240, 4, SAND)
    s += _r(20, 3, 24, 24, RED, 2)
    s += _r(29, 8, 6, 14, "#ffffff") + _r(25, 12, 14, 6, "#ffffff")
    for i, col in enumerate(["#20507e", ORANGE, GREEN, PURPLE]):
        x = 66 + i * 34
        s += _r(x, 5, 27, 17, "#ffffff", 2)
        s += _r(x, 5, 27, 5.4, col, 2)
        s += _c(x + 13.5, 15.4, 3.6, col)
    s += _person(216, 11, 0.68, NAVY)
    return _svg(240, 26, s)


def protest():
    s = _r(0, 0, 240, 26, "#c4d3df")
    s += _r(0, 21, 240, 5, "#9a8a6c")
    s += _r(152, 10, 50, 12, "#54626e", 2)
    s += _c(163, 23, 4, INK) + _c(190, 23, 4, INK)
    s += _r(196, 4, 9, 8, "#76858f")
    s += _path("M 198 6 Q 132 0 86 12", stroke="#7fb6d9", sw=3.4, opacity="0.75")
    s += _path("M 198 9 Q 142 4 98 16", stroke="#7fb6d9", sw=2.4, opacity="0.5")
    for i, col in enumerate([RED, NAVY, ORANGE, GREEN, PURPLE, INK]):
        s += _person(16 + i * 12, 12, 0.66, col)
    s += _r(10, 2, 2.4, 10, GREY) + _r(12.4, 1.4, 14, 7.4, RED)
    return _svg(240, 26, s)


def tennis():
    s = _r(0, 0, 240, 26, "#7d9c6e")
    s += _p("28,23 92,7 148,7 212,23", "#3d7a37")
    s += _path("M 28 23 L 92 7 M 212 23 L 148 7 M 50 17.4 L 190 17.4", stroke="#ffffff", sw=1.3)
    s += _path("M 42 19.6 L 198 19.6", stroke="#e8e2d2", sw=2.2)
    s += _c(120, 12, 2.8, "#e8f26a")
    s += _path("M 208 2 h 17 v 6.4 a 8.5 7.6 0 0 1 -17 0 z", fill="#e8a812")
    s += _r(214.4, 15, 4.6, 4.6, "#e8a812") + _r(210, 19.6, 13.4, 2.8, "#c78f0a")
    return _svg(240, 26, s)


def f1():
    s = _r(0, 0, 240, 26, "#243447")
    s += _c(28, 4, 1.3, "#cfe0ee") + _c(120, 3, 1.1, "#cfe0ee") + _c(206, 5, 1.2, "#cfe0ee")
    for x in (38, 118, 198):
        s += _r(x, 3, 2.4, 12, "#54626e")
        s += _c(x + 1.2, 3, 4, "#f2d38a")
        s += _p(f"{x - 10},15 {x + 12.4},15 {x + 6},21 {x - 4},21", "#f2d38a", opacity="0.25")
    s += _r(0, 21, 240, 5, "#171f29")
    s += _r(0, 21, 240, 2.2, RED)
    # car silhouette
    s += _path("M 56 20 l 5 -4.6 h 22 l 10 -5.4 h 38 l 14 5.4 h 19 l 7 4.6 z", fill="#0d1622")
    s += _r(50, 17.4, 13, 3, "#0d1622") + _r(172, 16, 12, 4, "#0d1622")
    s += _c(80, 20.4, 6.4, "#05090f") + _c(80, 20.4, 2.9, "#76858f")
    s += _c(148, 20.4, 6.4, "#05090f") + _c(148, 20.4, 2.9, "#76858f")
    s += _path("M 96 11.4 q 19 -4 38 0", stroke=RED, sw=2)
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
