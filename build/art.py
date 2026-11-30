"""Flat SVG scene illustrations for the one-day news page.

Every scene is drawn from simple shapes in a fixed palette (navy, cream,
crimson, muted region colours) so the whole page reads as one uniform
card grammar. Scenes are composed natively for their strips: heroes at
320x52, grid cards at 240x26, so nothing important is cropped away.
No text inside the art except the tally labels on the Taiwan scene.

V2 (30 Nov): every scene gained a depth layer the first pass lacked —
a background silhouette band (skyline, hills, a second ship), mid-ground
detail (windows, wakes, crowds) and small foreground accents — because
the dev leader's strips carry two or three layers where ours carried
one. Same palette, same grammar, same canvases; only the drawing is
richer.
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
FAR = "#9db4c4"  # far-silhouette tone, one step paler than the sky's horizon
FAR2 = "#879fb2"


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


def _crowd(xs, y, s, colours):
    return "".join(_person(x, y, s, colours[i % len(colours)]) for i, x in enumerate(xs))


# ---------------------------------------------------------------- heroes (320x52)


def ballot_box():
    s = _r(0, 0, 320, 52, SKY)
    s += _r(0, 0, 320, 6, RED) + _r(0, 6, 320, 4, "#e8a812")
    # polling-station building behind: long facade, window row, flag
    s += _r(150, 14, 164, 30, FAR)
    s += _p("144,14 232,6 320,14", FAR2)
    for i in range(6):
        s += _r(160 + i * 26, 24, 13, 11, "#e6edf2")
    s += _r(226, 0, 2.4, 9, INK) + _r(228.4, 0, 11, 6, RED)
    # bunting from the building toward the box
    s += _path("M 8 12 Q 80 22 148 13", stroke=INK, sw=1.1, opacity="0.55")
    for i, col in enumerate([RED, "#e8a812", "#20507e", GREEN, ORANGE]):
        bx = 26 + i * 26
        s += _p(f"{bx},14.6 {bx + 9},15.8 {bx + 4.5},21", col)
    s += _r(0, 44, 320, 8, SAND)
    # ballot box, nearer and larger, with its slot lit
    s += _r(40, 17, 96, 29, NAVY, 3)
    s += _r(52, 11, 72, 9, "#0f2740", 2)
    s += _r(76, 14.5, 26, 3, "#dfe9f2")
    s += _r(40, 40, 96, 2.4, "#0f2740")
    # ballot paper dropping in, red check
    s += _path("M 104 0 L 124 3 L 118 21 L 99 17 Z", fill="#ffffff")
    s += _path("M 105 9 l 4.5 4.5 l 8 -10", stroke=RED, sw=2.6)
    # voters queue, two deep at the front
    for i, col in enumerate([RED, "#20507e", ORANGE, GREEN, PURPLE, INK]):
        s += _person(196 + i * 21, 26, 0.95, col)
    s += _person(186, 33, 0.8, "#20507e") + _person(300, 33, 0.8, RED)
    s += _r(164, 45, 142, 2.6, GROUND)
    return _svg(320, 52, s)


def tanker():
    s = _r(0, 0, 320, 52, SKY2)
    s += _c(288, 9, 7, "#f2d38a")
    s += _path("M 60 8 q 5 -3.4 10 0 M 76 11 q 4 -2.8 8 0 M 150 5 q 4.4 -3 9 0", stroke=INK, sw=1.3, opacity="0.6")
    # distant headland + lighthouse at the horizon
    s += _p("0,30 0,20 34,16 62,24 84,30", FAR)
    s += _r(16, 6, 5, 15, "#e8e2d2") + _r(14.6, 3.4, 7.8, 3.4, RED)
    s += _path("M 21 5 L 44 9", stroke="#f2d38a", sw=2.4, opacity="0.6")
    # a second, farther tanker in silhouette
    s += _p("196,29 268,29 262,33 202,33", FAR2)
    s += _r(196, 25.4, 72, 3.6, FAR2) + _r(252, 19, 9, 10, FAR2)
    s += _r(0, 30, 320, 22, SEA)
    s += _r(0, 30, 320, 3, "#5d87a0")
    for i in range(5):
        s += _r(16 + i * 62, 44 + (i % 2) * 3, 28, 2, "#a8c4d4")
    # the near tanker, riding lower and larger
    s += _p("22,41 250,41 236,50 46,50", "#33393f")
    s += _r(22, 35, 228, 6, RED)
    s += _r(36, 26, 152, 9, "#54626e")
    for i, col in enumerate(["#76858f", "#8a6f4d", "#76858f", "#5d7263"]):
        s += _r(44 + i * 38, 18.6, 26, 7.4, col)
        s += _r(44 + i * 38, 21.4, 26, 1.4, "#46525c")
    s += _r(204, 8, 28, 27, "#e8e2d2")
    s += _r(211, 2, 13, 7, "#c9c2ae")
    s += _r(204, 14, 28, 2.6, NAVY)
    for i in range(3):
        s += _c(211 + i * 7, 22, 1.7, "#f2d38a")
    # bow wake
    s += _path("M 250 44 q 14 2 24 -1 M 248 48 q 12 2 20 0", stroke="#d7e6ee", sw=1.8)
    # mine + dashed claim line + ring waves
    s += _path("M 236 33 Q 258 17 278 21", stroke=RED, sw=2, dash="4 3")
    for dx, dy in [(0, -8), (6, -6), (8, 0), (6, 6), (0, 8), (-6, 6), (-8, 0), (-6, -6)]:
        s += _path(f"M 286 23 l {dx} {dy}", stroke=INK, sw=2.2)
    s += _c(286, 23, 5.8, INK)
    s += _c(284, 21, 1.8, "#9fb2c1")
    s += _path("M 272 40 a 15 4.4 0 0 1 30 0 M 266 45 a 21 5.6 0 0 1 42 0", stroke="#d7e6ee", sw=1.6)
    return _svg(320, 52, s)


def taiwan():
    s = _r(0, 0, 320, 52, "#8fb0c4")
    s += _path("M 18 10 q 10 -5 20 0 M 262 6 q 9 -4 18 0", stroke="#e8f0f5", sw=2.2, opacity="0.8")
    # Taipei skyline along the bottom, a needle tower among blocks
    s += _p(
        "0,52 0,42 18,42 18,36 30,36 30,44 44,44 44,34 52,34 52,44 66,44 "
        "66,38 78,38 78,52",
        "#5d7d94",
    )
    s += _p(
        "238,52 238,40 250,40 250,35 258,35 258,52 270,52 270,30 273,22 "
        "276,30 276,52 292,52 292,42 306,42 306,37 320,37 320,52",
        "#5d7d94",
    )
    s += _r(271.6, 14, 2.8, 9, "#5d7d94")
    for x, y in [(8, 46), (22, 39), (48, 38), (244, 44), (284, 46), (298, 40)]:
        s += _c(x, y, 1.3, "#f2d38a")
    for i in range(4):
        s += _r(12 + i * 82, 45 + (i % 2) * 3, 30, 2, "#c3d6e2")
    # island silhouette (stylised Taiwan), centred in the frame
    s += _p(
        "128,4 142,2 149,10 147,20 152,30 147,42 138,50 131,46 127,34 "
        "121,20 123,10",
        GREEN,
    )
    s += _p("128,4 142,2 149,10 147,20 141,24 132,16 126,9", "#57a047")
    s += _path("M 131 8 q 4 12 2 24 M 140 5 q 3 14 1 28", stroke="#2e5c29", sw=1.4, opacity="0.6")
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
    # two harbour dots under the island
    s += _c(118, 47, 1.8, "#e8f0f5") + _c(160, 48, 1.8, "#e8f0f5")
    return _svg(320, 52, s)


# ---------------------------------------------------------------- grid scenes (240x26)


def dome_vote():
    s = _r(0, 0, 240, 26, SKY)
    s += _c(208, 6, 5, "#f2d38a")
    # flanking wings + a far roofline
    s += _r(8, 15, 52, 6, FAR) + _r(180, 15, 52, 6, FAR)
    s += _p("4,15 34,10 64,15", FAR2) + _p("176,15 206,10 236,15", FAR2)
    s += _r(0, 21, 240, 5, SAND)
    s += _p("72,21 72,12 168,12 168,21", "#e8e2d2")
    s += _path("M 88 12 a 32 13 0 0 1 64 0 z", fill=NAVY)
    s += _path("M 97 10.4 a 23 9 0 0 1 46 0", stroke="#2c587f", sw=1.6)
    s += _r(118, 0, 4, 4, NAVY) + _c(120, 1.5, 2, RED)
    for i in range(5):
        s += _r(82 + i * 16, 14, 5, 7, "#b9c4cd")
        s += _r(83.4, 16, 2.2, 3, "#7d94a6")
    s += _r(72, 19.6, 96, 1.6, "#c9c2ae")
    s += _person(36, 12, 0.72, RED) + _person(198, 13, 0.72, "#20507e")
    s += _crowd([58, 176, 216], 15, 0.55, [GREEN, ORANGE, PURPLE])
    return _svg(240, 26, s)


def podiums():
    s = _r(0, 0, 240, 26, SKY2)
    # old-city wall + dome silhouette behind the talks
    s += _p("0,22 0,13 30,13 30,9 44,9 44,13 96,13 96,22", FAR)
    s += _path("M 150 13 a 12 8 0 0 1 24 0 z", fill=FAR)
    s += _r(160.8, 2.6, 2.4, 3.4, FAR)
    s += _p("196,22 196,12 240,12 240,22", FAR)
    s += _r(0, 22, 240, 4, SAND)
    s += _r(56, 2, 3, 12, GREY) + _r(181, 2, 3, 12, GREY)
    s += _r(59, 2, 22, 10, "#20507e") + _r(159, 2, 22, 10, "#dfe9f2")
    s += _r(59, 5.4, 22, 1.6, "#e8a812")
    s += _p("60,14 90,14 85,24 65,24", NAVY)
    s += _p("150,14 180,14 175,24 155,24", NAVY)
    s += _path("M 90 15 q 30 -8 60 0", stroke=RED, sw=2, dash="4 3")
    s += _person(75, 8, 0.66, INK) + _person(165, 8, 0.66, INK)
    s += _crowd([104, 118, 132], 16, 0.5, [RED, GREEN, ORANGE])
    return _svg(240, 26, s)


def school_blast():
    s = _r(0, 0, 240, 26, SKY)
    # a second, intact block behind + roofline
    s += _r(120, 6, 52, 15, FAR)
    s += _p("116,6 146,1 176,6", FAR2)
    for i in range(3):
        s += _r(126 + i * 15, 10, 8, 6, "#dfe9f2")
    s += _r(0, 21, 240, 5, SAND)
    s += _r(26, 9, 72, 13, "#e8e2d2")
    s += _p("20,9 62,1 104,9", RED)
    s += _r(56, 14, 11, 8, NAVY)
    s += _r(34, 12, 9, 6, "#9fc2d8") + _r(82, 12, 9, 6, "#9fc2d8")
    # jagged crack down the school wall
    s += _path("M 44 9 l 3 4 l -2.4 3 l 3 4", stroke=INK, sw=1.3)
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        rad = 12.5 if i % 2 == 0 else 6
        pts.append(f"{186 + rad * math.cos(ang):.0f},{12 + rad * math.sin(ang) * 0.8:.0f}")
    s += _p(" ".join(pts), ORANGE)
    s += _c(186, 12, 4.4, "#f6c453")
    # smoke rising + debris on the ground
    s += _c(196, 6, 2.6, GREY) + _c(206, 3.4, 2, GREY) + _c(186, 1.6, 1.7, GREY)
    s += _c(150, 21, 1.8, INK) + _c(160, 22.4, 1.4, INK) + _c(214, 20, 2, GREY) + _c(224, 12, 1.7, GREY)
    s += _crowd([16, 108], 14, 0.55, [RED, NAVY])
    return _svg(240, 26, s)


def wedding_strike():
    s = _r(0, 0, 240, 26, "#c4d3df")
    # village row behind the hall
    s += _r(8, 13, 30, 9, FAR) + _p("5,13 23,7 41,13", FAR2)
    s += _r(196, 14, 34, 8, FAR) + _p("193,14 213,8 233,14", FAR2)
    s += _r(0, 21, 240, 5, SAND)
    s += _r(82, 11, 76, 11, "#e8e2d2")
    s += _p("74,11 120,3 166,11", "#7a4a2b")
    s += _r(113, 15, 11, 7, NAVY)
    s += _r(90, 14.4, 8, 5, "#9fc2d8") + _r(142, 14.4, 8, 5, "#9fc2d8")
    for i in range(6):
        s += _c(88 + i * 13, 9 - (3 if i % 2 else 0), 1.9, [RED, ORANGE, GREEN][i % 3])
    s += _path("M 84 8 Q 120 2 156 8", stroke=INK, sw=0.9, opacity="0.5")
    # the drone, nearer: body, rotors, dashed path
    s += _path("M 198 1 l 24 6 l -7 4 l -5 -1.6 l -3.4 5 l -2.6 -6 l -5 -1.6 z", fill=INK)
    s += _path("M 200 2.4 h 9 M 216 9.4 l 7 2.4", stroke=INK, sw=1.4)
    s += _path("M 192 12 q -12 6 -24 7", stroke=GREY, sw=1.8, dash="3.4 2.6")
    s += _c(48, 17, 2.4, RED) + _c(34, 10, 1.9, RED) + _c(58, 20, 1.6, RED)
    s += _crowd([52, 176], 15, 0.52, [PURPLE, GREEN])
    return _svg(240, 26, s)


def funeral():
    s = _r(0, 0, 240, 26, "#c9d6de")
    # cypress trees + a low wall behind the hearses
    for x in (10, 66, 174, 228):
        s += _p(f"{x},21 {x + 3.4},6 {x + 6.8},21", "#4a6741")
    s += _r(0, 19.4, 240, 1.8, "#8a9aa4")
    s += _r(0, 21, 240, 5, "#9a8a6c")
    for bx in (30, 134):
        s += _r(bx, 7, 58, 10, "#f2efe6")
        s += _r(bx + 2, 15.4, 54, 1.6, "#c9c2ae")
        s += _r(bx + 24, 9.4, 9, 3, RED) + _r(bx + 27, 6.4, 3, 9, RED)
        s += _person(bx + 5, 15, 0.6, INK) + _person(bx + 50, 15, 0.6, INK)
    # a third coffin, smaller, carried between them
    s += _r(101, 12.4, 30, 6.4, "#e8e2d2")
    s += _r(113.4, 14.4, 5, 1.8, RED) + _r(115.2, 12.8, 1.8, 5, RED)
    s += _crowd([96, 120, 222], 15.6, 0.52, [NAVY, INK, RED])
    return _svg(240, 26, s)


def intercepts():
    s = _r(0, 0, 240, 26, "#33506e")
    s += _c(218, 5, 4, "#e8eef2")
    for x, y in [(30, 4), (88, 3), (150, 5), (196, 3)]:
        s += _c(x, y, 0.9, "#cfe0ee")
    s += _p("0,26 0,16 24,16 24,26 42,26 42,11 64,11 64,26 90,26 90,18 118,18 118,26", "#1d2f42")
    s += _p("148,26 148,13 170,13 170,26 194,26 194,19 240,19 240,26", "#1d2f42")
    # lit windows in the skyline
    for x, y in [(10, 20), (50, 15), (98, 21), (156, 17), (204, 22), (226, 21)]:
        s += _c(x, y, 1.1, "#f2d38a")
    s += _path("M 16 24 Q 62 2 112 8", stroke="#f2d38a", sw=2)
    s += _path("M 54 24 Q 96 6 138 12", stroke="#f2d38a", sw=2)
    s += _path("M 128 25 Q 168 10 206 15", stroke="#f2d38a", sw=1.7, opacity="0.8")
    for cx, cy in [(116, 8), (142, 12), (208, 15)]:
        for dx, dy in [(0, -6), (5, -4), (6, 1), (3, 5), (-4, 4), (-6, -1), (-3, -5)]:
            s += _path(f"M {cx} {cy} l {dx} {dy}", stroke=ORANGE, sw=1.8)
        s += _c(cx, cy, 2.4, "#ffd98a")
    return _svg(240, 26, s)


def drones_night():
    s = _r(0, 0, 240, 26, "#1b2f47")
    s += _c(26, 5, 4.4, "#e8eef2")
    for x, y in [(66, 4), (148, 3), (206, 6), (104, 7), (178, 8), (44, 9)]:
        s += _c(x, y, 1.1, "#cfe0ee")
    # skyline the drones fly over
    s += _p("0,26 0,19 26,19 26,15 44,15 44,26 96,26 96,17 128,17 128,26 168,26 168,14 196,14 196,26 240,26 240,20 0,20", "#122335")
    for x, y in [(12, 21.4), (56, 20), (108, 19.4), (180, 17), (222, 22)]:
        s += _c(x, y, 1, "#f2d38a")
    s += _p("204,26 224,6 240,26", "#f2d38a", opacity="0.30")
    s += _p("96,26 84,10 118,26", "#f2d38a", opacity="0.16")
    for x, y, sc in [(48, 10, 0.9), (98, 14, 0.72), (146, 9, 1.0), (188, 16, 0.66)]:
        s += _path(f"M {x - 8 * sc} {y} h {16 * sc} M {x} {y - 3.4 * sc} v {6.8 * sc}", stroke="#0d1622", sw=2.6)
        s += _c(x, y, 2.6 * sc, "#0d1622")
        s += _c(x, y + 4.4 * sc, 1.2, RED)
    s += _r(0, 23, 240, 3, "#0e1c2c")
    return _svg(240, 26, s)


def quake_city():
    s = _r(0, 0, 240, 26, SKY)
    # far towers behind the near blocks
    s += _r(112, 2, 16, 19, FAR) + _r(206, 5, 14, 16, FAR)
    s += _p("8,21 8,8 28,8 28,21 42,21 42,3 64,3 64,21 80,21 80,11 100,11 100,21", "#54626e")
    s += _p("146,21 146,7 166,7 166,21 180,21 180,13 200,13 200,21 228,21 228,21", "#6b7c89")
    # one block leaning after the shock
    s += _p("120,21 122,9 134,10 132,21", "#5d6d79")
    for x, y in [(14, 12), (50, 7), (56, 13), (88, 15), (154, 11), (188, 16)]:
        s += _c(x, y, 1.2, "#f2d38a")
    s += _r(0, 21, 240, 5, SAND)
    s += _path("M 92 23.4 l 9 -3 l 7 4 l 9 -3.4 l 7 3", stroke=INK, sw=1.8)
    s += _path("M 150 24 l 8 -2.4 l 6 2.8 l 9 -2.6", stroke=INK, sw=1.5)
    # dust hanging over the crack
    s += _c(104, 17, 1.8, GREY) + _c(114, 14.6, 1.4, GREY) + _c(96, 13.4, 1.2, GREY)
    s += _r(108, 2, 62, 20, "#ffffff")
    s += _path("M 111 12 h 10 l 3.4 -6 l 5 12 l 4 -9 l 3.4 3 h 12 l 3.4 -4.4 l 4 4.4 h 11", stroke=RED, sw=1.8)
    return _svg(240, 26, s)


def swiss_ballot():
    s = _r(0, 0, 240, 26, SKY2)
    # the Alps behind the ballot cards
    s += _p("0,22 30,8 52,16 84,5 112,15 142,7 176,16 208,9 240,18 240,22", FAR)
    s += _p("76,8 84,5 92,9 88,10 80,10", "#eef4f8")
    s += _p("200,11 208,9 216,12 212,13 204,13", "#eef4f8")
    s += _r(0, 22, 240, 4, SAND)
    s += _r(14, 3, 24, 24, RED, 2)
    s += _r(23, 8, 6, 14, "#ffffff") + _r(19, 12, 14, 6, "#ffffff")
    for i, col in enumerate(["#20507e", ORANGE, GREEN, PURPLE]):
        x = 58 + i * 34
        s += _r(x, 5, 27, 17, "#ffffff", 2)
        s += _r(x, 5, 27, 5.4, col, 2)
        s += _c(x + 13.5, 15.4, 3.6, col)
        s += _path(f"M {x + 10.4} 15.4 l 2.2 2.2 l 4 -4.4", stroke="#ffffff", sw=1.5)
    s += _person(216, 11, 0.68, NAVY)
    s += _person(48, 13, 0.6, RED)
    return _svg(240, 26, s)


def protest():
    s = _r(0, 0, 240, 26, "#c4d3df")
    # government facade behind the water cannon
    s += _r(140, 2, 92, 20, FAR)
    for i in range(4):
        s += _r(148 + i * 21, 5.4, 11, 6, "#dfe9f2")
        s += _r(148 + i * 21, 14, 11, 5, "#dfe9f2")
    s += _p("136,2 186,0 236,2 236,4 136,4", FAR2)
    s += _r(0, 21, 240, 5, "#9a8a6c")
    s += _r(152, 10, 50, 12, "#54626e", 2)
    s += _c(163, 23, 4, INK) + _c(190, 23, 4, INK)
    s += _r(196, 4, 9, 8, "#76858f")
    s += _path("M 198 6 Q 132 0 86 12", stroke="#7fb6d9", sw=3.4, opacity="0.75")
    s += _path("M 198 9 Q 142 4 98 16", stroke="#7fb6d9", sw=2.4, opacity="0.5")
    # mist where the jet lands
    s += _c(88, 13, 2.2, "#bcd9ec") + _c(80, 16, 1.7, "#bcd9ec") + _c(95, 17, 1.5, "#bcd9ec")
    for i, col in enumerate([RED, NAVY, ORANGE, GREEN, PURPLE, INK]):
        s += _person(16 + i * 12, 12, 0.66, col)
    s += _crowd([22, 46, 70], 17.4, 0.55, [INK, RED, NAVY])
    s += _r(10, 2, 2.4, 10, GREY) + _r(12.4, 1.4, 14, 7.4, RED)
    # a placard in the crowd
    s += _r(56, 3.4, 2, 7, GREY) + _r(51, 1.6, 12, 5.4, "#ffffff")
    return _svg(240, 26, s)


def tennis():
    s = _r(0, 0, 240, 26, "#7d9c6e")
    # stadium band + floodlight dots above the court
    s += _r(0, 0, 240, 4.6, "#2e4a2a")
    for i in range(12):
        s += _c(10 + i * 20, 2.3, 1.1, ["#e8e2d2", RED, "#7fb6d9"][i % 3])
    s += _p("28,23 92,7 148,7 212,23", "#3d7a37")
    s += _path("M 28 23 L 92 7 M 212 23 L 148 7 M 50 17.4 L 190 17.4", stroke="#ffffff", sw=1.3)
    # net with posts and a sagging mesh
    s += _path("M 42 19.6 L 198 19.6", stroke="#e8e2d2", sw=2.2)
    s += _path("M 42 19.6 Q 120 21.4 198 19.6", stroke="#22303c", sw=0.9, opacity="0.65")
    s += _r(40.6, 18.4, 2, 3.4, INK) + _r(197.4, 18.4, 2, 3.4, INK)
    # two players at the baselines, one mid-swing
    s += _person(64, 12.4, 0.6, "#ffffff")
    s += _path("M 68 10 l 6 -4", stroke="#ffffff", sw=1.6)
    s += _person(178, 12.8, 0.6, NAVY)
    s += _c(120, 12, 2.8, "#e8f26a")
    s += _path("M 96 15.4 q 12 -4.4 21 -2.6", stroke="#e8f26a", sw=1, dash="2.4 2.2", opacity="0.8")
    s += _path("M 208 2 h 17 v 6.4 a 8.5 7.6 0 0 1 -17 0 z", fill="#e8a812")
    s += _r(214.4, 15, 4.6, 4.6, "#e8a812") + _r(210, 19.6, 13.4, 2.8, "#c78f0a")
    return _svg(240, 26, s)


def f1():
    s = _r(0, 0, 240, 26, "#243447")
    s += _c(28, 4, 1.3, "#cfe0ee") + _c(120, 3, 1.1, "#cfe0ee") + _c(206, 5, 1.2, "#cfe0ee")
    # grandstand silhouette behind the floodlights
    s += _p("150,15 156,8 226,8 232,15", "#1a2836")
    for i in range(6):
        s += _c(166 + i * 10, 11.6, 1, "#8fb6d9")
    for x in (38, 118, 198):
        s += _r(x, 3, 2.4, 12, "#54626e")
        s += _c(x + 1.2, 3, 4, "#f2d38a")
        s += _p(f"{x - 10},15 {x + 12.4},15 {x + 6},21 {x - 4},21", "#f2d38a", opacity="0.25")
    s += _r(0, 21, 240, 5, "#171f29")
    s += _r(0, 21, 240, 2.2, RED)
    # kerb stripes at the track edge
    for i in range(8):
        s += _r(6 + i * 30, 23.4, 13, 1.6, "#e8e2d2" if i % 2 == 0 else RED)
    # a second car, smaller, up the track
    s += _path("M 176 15.6 l 3 -2.6 h 12 l 6 -3 h 20 l 8 3 h 10 l 4 2.6 z", fill="#0a121c")
    s += _c(190, 15.8, 3.4, "#05090f") + _c(226, 15.8, 3.4, "#05090f")
    # the lead car silhouette
    s += _path("M 56 20 l 5 -4.6 h 22 l 10 -5.4 h 38 l 14 5.4 h 19 l 7 4.6 z", fill="#0d1622")
    s += _r(50, 17.4, 13, 3, "#0d1622") + _r(172, 16, 12, 4, "#0d1622")
    s += _c(80, 20.4, 6.4, "#05090f") + _c(80, 20.4, 2.9, "#76858f")
    s += _c(148, 20.4, 6.4, "#05090f") + _c(148, 20.4, 2.9, "#76858f")
    s += _path("M 96 11.4 q 19 -4 38 0", stroke=RED, sw=2)
    # speed lines off the rear wing
    s += _path("M 30 15.4 h 16 M 24 18 h 20", stroke="#7fb6d9", sw=1.3, opacity="0.7")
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
