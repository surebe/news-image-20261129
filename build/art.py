# SV scene engine — written from zero for the SUPER VERSION.
# Every scene: layered SVG, viewBox 320xH, slice-fit. Gradients/glows, no filters.
# Art direction: editorial newspaper illustration — believable light, soft
# falloff, muted warm palette. Glints only where light would really catch.
import math

def _defs(uid, stops, x1=0, y1=0, x2=0, y2=1):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{uid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'

def _glow(cx, cy, rx, ry, color, op=0.3, steps=3):
    # Soft light falloff built from layered ellipses (no filters).
    out = []
    for i in range(steps, 0, -1):
        f = 1 + 0.55 * (i - 1)
        out.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx * f:.1f}" ry="{ry * f:.1f}" fill="{color}" opacity="{op / steps:.3f}"/>')
    return ''.join(out)

def _streaks(cx, y0, span, color, wmax, n=7):
    # Broken horizontal reflection streaks under a light source on water.
    out = []
    m = max(n - 1, 1)
    for i in range(n):
        t = i / m
        y = y0 + span * t
        ww = wmax * (1 - 0.55 * t) * (0.7 + 0.3 * math.sin(i * 2.7 + cx))
        off = math.sin(i * 1.9 + cx * 0.1) * 3
        out.append(f'<line x1="{cx + off - ww / 2:.1f}" y1="{y:.1f}" x2="{cx + off + ww / 2:.1f}" y2="{y:.1f}" stroke="{color}" stroke-width="1.3" opacity="{0.5 - 0.3 * t:.2f}"/>')
    return ''.join(out)

def scene(name, w=320, h=104):
    return SCENES[name](w, h)

def arc(w, h):
    parties = [("PP·UPN", 134, "#20507e"), ("PSOE", 116, "#c02718"), ("Vox", 52, "#3d7a37"), ("Others", 48, "#a2987f")]
    total = sum(n for _, n, _ in parties)
    cx, cy = w / 2, h + 18
    rows, r_in, r_out = 7, 50, h + 10
    radii = [r_in + (r_out - r_in) * i / (rows - 1) for i in range(rows)]
    sw = sum(radii)
    counts = [round(total * x / sw) for x in radii]
    counts[-1] += total - sum(counts)
    pos = []
    for r, cnt in zip(radii, counts):
        for k in range(cnt):
            ang = math.pi * (1 - (k + 0.5) / cnt)
            pos.append((ang, cx + r * math.cos(ang), cy - r * math.sin(ang)))
    pos.sort(key=lambda t: -t[0])
    seats = []
    for nm, n, c in parties:
        seats += [c] * n
    # Stepped chamber tiers behind the seats, alternating warm cream shades.
    bands = ''.join(
        f'<path d="M{cx - r:.1f} {cy:.1f} A {r:.1f} {r:.1f} 0 0 1 {cx + r:.1f} {cy:.1f}" stroke="{"#eee0ba" if i % 2 == 0 else "#e5d1a0"}" stroke-width="7.6" fill="none"/>'
        for i, r in enumerate(radii))
    # Chamber floor + rostrum the majority line points down to.
    floor = (f'<ellipse cx="{cx}" cy="{cy + 2}" rx="{r_out + 18}" ry="26" fill="#e3d0a2" opacity="0.55"/>'
             + _glow(cx, h - 12, 26, 10, "#ffedb8", 0.35)
             + f'<ellipse cx="{cx}" cy="{h - 1}" rx="18" ry="2.5" fill="#7a6238" opacity="0.35"/>'
             + f'<path d="M{cx - 14} {h} L{cx - 10} {h - 18} L{cx + 10} {h - 18} L{cx + 14} {h} Z" fill="#a68d5c"/>'
             + f'<rect x="{cx - 12}" y="{h - 20}" width="24" height="4" fill="#8f774e"/>')
    shadow = ''.join(f'<circle cx="{x:.1f}" cy="{y + 0.9:.1f}" r="3.1" fill="#4a3812" opacity="0.10"/>' for (a, x, y) in pos[:total])
    dots = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.1" fill="{seats[i]}"/>' for i, (a, x, y) in enumerate(pos[:total]))
    bx, by = cx, cy - (h + 16)
    legend = ''.join(
        f'<circle cx="{10 + i * 78}" cy="9" r="3.4" fill="{c}"/><text x="{16 + i * 78}" y="12" font-family="sans-serif" font-size="8" font-weight="700" fill="#22303c">{nm} {n}</text>'
        for i, (nm, n, c) in enumerate(parties))
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">'
            f'<defs>{_defs("arcbg", [(0, "#f6efdb"), (1, "#e9dcba")])}</defs>'
            f'<rect width="{w}" height="{h}" fill="url(#arcbg)"/>'
            f'{bands}{floor}{shadow}{dots}'
            f'<line x1="{cx}" y1="{cy - 52}" x2="{bx}" y2="{by}" stroke="#b3231b" stroke-width="1.2" stroke-dasharray="4 3"/>'
            f'{legend}</svg>')

def tanker(w, h):
    p = [f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">'
         f'<defs>{_defs("tksky", [(0, "#24334e"), (0.38, "#4c4258"), (0.62, "#8a5a44"), (0.82, "#cf7f3e"), (1, "#eaa558")])}'
         f'{_defs("tksea", [(0, "#31435f"), (1, "#101b2b")])}</defs>'
         f'<rect width="{w}" height="{h * 0.72:.0f}" fill="url(#tksky)"/>'
         # Thin dusk cloud bands.
         f'<ellipse cx="{w * 0.24}" cy="{h * 0.16}" rx="{w * 0.30}" ry="{h * 0.045}" fill="#5a4a56" opacity="0.35"/>'
         f'<ellipse cx="{w * 0.78}" cy="{h * 0.30}" rx="{w * 0.26}" ry="{h * 0.04}" fill="#6b4a44" opacity="0.30"/>'
         f'<ellipse cx="{w * 0.45}" cy="{h * 0.44}" rx="{w * 0.34}" ry="{h * 0.035}" fill="#7a5240" opacity="0.28"/>'
         # Low sun sitting on the horizon.
         + _glow(w * 0.68, h * 0.715, 64, 8, "#f4b266", 0.55)
         + f'<ellipse cx="{w * 0.68}" cy="{h * 0.715}" rx="26" ry="4.5" fill="#f8cd8d" opacity="0.55"/>'
         # A second vessel, small and distant on the left horizon.
         f'<g opacity="0.85"><path d="M{w * 0.045} {h * 0.715} h34 l-5 5 h-24 Z" fill="#232f42"/>'
         f'<rect x="{w * 0.075}" y="{h * 0.665}" width="10" height="{h * 0.05}" fill="#232f42"/>'
         f'<rect x="{w * 0.088}" y="{h * 0.615}" width="1.8" height="{h * 0.055}" fill="#232f42"/>'
         f'<circle cx="{w * 0.089}" cy="{h * 0.61}" r="1.3" fill="#ffd9a0"/></g>'
         f'<rect y="{h * 0.72:.0f}" width="{w}" height="{h * 0.28:.0f}" fill="url(#tksea)"/>'
         # Reflections first, hull over them.
         + _streaks(w * 0.68, h * 0.75, h * 0.22, "#e8a558", 46)
         + _streaks(w * 0.435, h * 0.75, h * 0.13, "#ffd9a0", 10, 5)
         + _streaks(w * 0.315, h * 0.75, h * 0.11, "#ffd9a0", 8, 5)
         + _streaks(w * 0.615, h * 0.75, h * 0.16, "#ec8a30", 16, 6)
         + _streaks(w * 0.16, h * 0.75, h * 0.09, "#f6d9a0", 7, 4)
         + f'<path d="M{w * 0.30} {h * 0.845} h150 l-10 6 h-130 Z" fill="#0c1420" opacity="0.4"/>'
         # Hull, lit waterline, deckhouse with lit windows.
         f'<path d="M{w * 0.30} {h * 0.70} h150 l-14 12 h-122 Z" fill="#1d2733"/>'
         f'<path d="M{w * 0.30} {h * 0.70} h150" stroke="#e8a558" stroke-width="1" opacity="0.45"/>'
         f'<rect x="{w * 0.34}" y="{h * 0.60}" width="120" height="{h * 0.10}" fill="#27333f"/>'
         + ''.join(f'<rect x="{w * 0.36 + i * w * 0.028:.1f}" y="{h * 0.635}" width="3.4" height="2.6" fill="#ffd9a0" opacity="0.9"/>' for i in range(6))
         + f'<rect x="{w * 0.40}" y="{h * 0.52}" width="16" height="{h * 0.09}" fill="#1d2733"/>'
         # Masthead and stern lamps, soft halos.
         + _glow(w * 0.435, h * 0.50, 7, 5, "#ffd9a0", 0.75)
         + f'<circle cx="{w * 0.435}" cy="{h * 0.50}" r="1.8" fill="#ffe9c4"/>'
         + _glow(w * 0.315, h * 0.665, 6, 4.4, "#ffd9a0", 0.7)
         + f'<circle cx="{w * 0.315}" cy="{h * 0.665}" r="1.6" fill="#ffe9c4"/>'
         # Firelight wash on the deck, then layered flames.
         + _glow(w * 0.615, h * 0.60, 20, 7, "#ec8a30", 0.35)
         + f'<path d="M{w * 0.595} {h * 0.605} q8 -30 3 -44 q16 12 11 28 q13 -5 9 16 Z" fill="#d6541e"/>'
         f'<path d="M{w * 0.608} {h * 0.605} q5 -20 2 -30 q10 8 7 19 q8 -3 5 11 Z" fill="#ec8a30"/>'
         f'<path d="M{w * 0.615} {h * 0.605} q3 -12 1 -18 q6 5 4 11 q5 -1 3 7 Z" fill="#f6c56b"/>'
         # Smoke with soft edges, drifting up and away.
         + ''.join(f'<ellipse cx="{w * 0.635 + dx}" cy="{h * 0.42 + dy}" rx="{rx}" ry="{ry}" fill="#4c4650" opacity="{op}"/>'
                   for dx, dy, rx, ry, op in [(0, 0, 10, 6, 0.30), (10, -8, 14, 8, 0.26), (22, -15, 18, 10, 0.22), (36, -21, 23, 12, 0.18), (52, -26, 28, 14, 0.14)])
         # The mine, with its own small halo.
         + f'<circle cx="{w * 0.16}" cy="{h * 0.66}" r="4" fill="#f6d9a0"/><circle cx="{w * 0.16}" cy="{h * 0.66}" r="8" fill="#f6d9a0" opacity="0.3"/>'
         f'<path d="M{w * 0.16} {h * 0.66} l-3 8 M{w * 0.16} {h * 0.66} l3 8 M{w * 0.16} {h * 0.66} l-7 3 M{w * 0.16} {h * 0.66} l7 3" stroke="#f6d9a0" stroke-width="1.6"/>'
         f'<text x="{w * 0.055}" y="{h * 0.60}" font-family="sans-serif" font-size="8" font-weight="700" fill="#ffe9c4">MINE</text>'
         f'<text x="{w * 0.545}" y="{h * 0.44}" font-family="sans-serif" font-size="8" font-weight="700" fill="#ffe9c4">FIRE</text>'
         '</svg>']
    return ''.join(p)

def tally(w, h):
    bars = [("KMT", 11, "#20507e"), ("DPP", 10, "#3d7a37")]
    rows = ''
    for i, (nm, n, c) in enumerate(bars):
        y = h * 0.30 + i * h * 0.26
        rows += (f'<text x="{w * 0.30}" y="{y + 4}" font-family="sans-serif" font-size="10" font-weight="800" fill="#22303c">{nm}</text>'
                 f'<rect x="{w * 0.42}" y="{y - 6}" width="{n * 11}" height="11" fill="{c}"/>'
                 f'<text x="{w * 0.42 + n * 11 + 6}" y="{y + 4}" font-family="sans-serif" font-size="10" font-weight="800" fill="#22303c">{n}</text>')
    island = (f'<g transform="translate({w * 0.02} {-h * 0.04}) scale(0.82)"><path d="M{w * 0.13} {h * 0.14} q14 4 12 16 q-2 8 3 14 q6 8 1 16 q-4 7 -11 4 q-8 -3 -7 -12 q1 -8 -3 -15 q-3 -9 5 -23 Z" fill="#7a8b6f"/></g>')
    lx = w * 0.58
    lamp = (f'<line x1="{lx}" y1="0" x2="{lx}" y2="7" stroke="#8a7c5c" stroke-width="1.4"/>'
            f'<path d="M{lx - 7} 14 L{lx + 7} 14 L{lx + 4.5} 7 L{lx - 4.5} 7 Z" fill="#b3231b"/>'
            + _glow(lx, 19, 26, 9, "#ffd9a0", 0.4))
    back = ''.join(f'<circle cx="{w * fx}" cy="{h - 10}" r="2.6" fill="#22303c" opacity="0.45"/>'
                   for fx in [0.10, 0.19, 0.29, 0.40, 0.50, 0.61, 0.71])
    front = ''.join(f'<circle cx="{w * fx}" cy="{h - 4.5}" r="3.4" fill="#22303c" opacity="0.8"/>'
                    f'<ellipse cx="{w * fx}" cy="{h + 1}" rx="5.4" ry="3.4" fill="#22303c" opacity="0.8"/>'
                    for fx in [0.06, 0.135, 0.215, 0.30, 0.375, 0.46, 0.545, 0.635, 0.715, 0.775])
    box = (f'<g><rect x="{w * 0.845}" y="{h * 0.76}" width="{w * 0.115}" height="{h * 0.17}" rx="2" fill="#e8e2d2"/>'
           f'<rect x="{w * 0.845}" y="{h * 0.76}" width="{w * 0.115}" height="5" fill="#b3231b"/>'
           f'<rect x="{w * 0.878}" y="{h * 0.845}" width="{w * 0.05}" height="2.6" fill="#22303c"/>'
           f'<rect x="{w * 0.885}" y="{h * 0.715}" width="{w * 0.036}" height="{h * 0.075}" rx="1" fill="#f4efdd" transform="rotate(6 {w * 0.90} {h * 0.75})"/></g>')
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">'
            f'<defs>{_defs("tlbg", [(0, "#f6efdb"), (1, "#eee1c2")])}</defs>'
            f'<rect width="{w}" height="{h}" fill="url(#tlbg)"/>'
            + _glow(w * 0.58, h * 0.36, 120, 30, "#f2c14e", 0.20)
            + f'{island}{lamp}{back}{box}{rows}{front}'
            f'</svg>')

def _mini(w, h, draw, bg0="#31435f", bg1="#1a2637"):
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">'
            f'<defs>{_defs("mbg", [(0, bg0), (1, bg1)])}</defs>'
            f'<rect width="{w}" height="{h}" fill="url(#mbg)"/>{draw}</svg>')

def trophy(w, h):
    cx = w / 2
    d = (f'<path d="M{w * 0.06} 0 L{cx - 6} {h * 0.62} L{cx - 20} {h * 0.62} L{w * 0.30} 0 Z" fill="#ffe9a8" opacity="0.07"/>'
         f'<path d="M{w * 0.94} 0 L{cx + 6} {h * 0.62} L{cx + 20} {h * 0.62} L{w * 0.70} 0 Z" fill="#ffe9a8" opacity="0.07"/>'
         f'<path d="M{cx - 12} {h * 0.24} h24 v8 a12 11 0 0 1 -24 0 Z" fill="#e8b64c"/>'
         f'<path d="M{cx - 12} {h * 0.30} a9 7 0 1 1 3 -11 M{cx + 12} {h * 0.30} a9 7 0 1 0 -3 -11" stroke="#e8b64c" stroke-width="2.6" fill="none"/>'
         f'<rect x="{cx - 2.6}" y="{h * 0.56}" width="5.2" height="{h * 0.13}" fill="#c99b38"/>'
         f'<rect x="{cx - 10}" y="{h * 0.71}" width="20" height="{h * 0.11}" fill="#8a6a24"/>'
         f'<ellipse cx="{cx}" cy="{h * 0.36}" rx="27" ry="8" fill="#ffe9a8" opacity="0.25"/>'
         f'<ellipse cx="{cx}" cy="{h * 0.86}" rx="26" ry="3.5" fill="#000000" opacity="0.25"/>')
    return _mini(w, h, d, "#5a4632", "#2e2119")

def f1(w, h):
    mast = lambda x: (f'<rect x="{x - 1}" y="0" width="2" height="{h * 0.30}" fill="#0d1420"/>'
                      f'<rect x="{x - 6}" y="0" width="12" height="3.4" fill="#0d1420"/>'
                      + _glow(x, 6, 15, 5.5, "#ffe9c4", 0.5)
                      + f'<path d="M{x - 5} 4 L{x + 5} 4 L{x + 15} {h * 0.62} L{x - 15} {h * 0.62} Z" fill="#ffe9c4" opacity="0.06"/>')
    crowd = ''.join(f'<circle cx="{6 + i * 7.3:.0f}" cy="{h * (0.46 if i % 2 == 0 else 0.52)}" r="1.15" fill="#93a5ba" opacity="0.5"/>' for i in range(42))
    d = (mast(w * 0.09) + mast(w * 0.91)
         + f'<rect y="{h * 0.40}" width="{w}" height="{h * 0.20}" fill="#0d1420" opacity="0.55"/>{crowd}'
         f'<rect y="{h * 0.72}" width="{w}" height="{h * 0.28}" fill="#10151d"/>'
         f'<ellipse cx="{w * 0.42}" cy="{h * 0.80}" rx="{w * 0.30}" ry="3" fill="#ffd9a0" opacity="0.10"/>'
         f'<path d="M{w * 0.18} {h * 0.66} q30 -14 62 -12 l26 8 q4 4 -2 6 l-84 4 q-10 -2 -4 -6Z" fill="#c02718"/>'
         f'<circle cx="{w * 0.30}" cy="{h * 0.72}" r="{h * 0.13}" fill="#0a0d12"/><circle cx="{w * 0.62}" cy="{h * 0.72}" r="{h * 0.13}" fill="#0a0d12"/>'
         f'<rect x="{w * 0.60}" y="{h * 0.40}" width="{w * 0.20}" height="4" fill="#7a1620"/>'
         f'<circle cx="{w * 0.85}" cy="{h * 0.30}" r="3" fill="#ffd9a0"/><circle cx="{w * 0.70}" cy="{h * 0.20}" r="2.4" fill="#ffd9a0"/>')
    return _mini(w, h, d, "#26355c", "#131f31")

def mine(w, h):
    lamp = lambda x, y: _glow(x, y, 4.6, 3.4, "#ffd9a0", 0.65) + f'<circle cx="{x}" cy="{y}" r="1.25" fill="#ffe9c4"/>'
    d = (f'<path d="M0 {h * 0.85} L{w * 0.3} {h * 0.45} L{w * 0.55} {h * 0.85} Z" fill="#241d16"/>'
         f'<path d="M{w * 0.45} {h * 0.85} L{w * 0.72} {h * 0.38} L{w} {h * 0.85} Z" fill="#2e251b"/>'
         f'<ellipse cx="{w * 0.52}" cy="{h * 0.88}" rx="9" ry="4.5" fill="#05070a"/>'
         + _glow(w * 0.52, h * 0.86, 10, 5, "#ffd9a0", 0.4)
         + lamp(w * 0.52, h * 0.845) + lamp(w * 0.30, h * 0.52) + lamp(w * 0.66, h * 0.46)
         + f'<path d="M{w * 0.10} {h * 0.30} l3 6 M{w * 0.16} {h * 0.24} l2 5" stroke="#e8e2d2" stroke-width="1.6"/>')
    return _mini(w, h, d, "#6b5a41", "#3a2f22")

def drone(w, h):
    cx, cy = w * 0.5, h * 0.44
    roofs = ''.join(f'<rect x="{x}" y="{h * 0.88 - rh}" width="{rw}" height="{rh + h * 0.12}" fill="#141f2e"/>'
                    for x, rw, rh in [(0, 38, 5), (44, 30, 9), (80, 42, 4), (128, 34, 8), (168, 40, 5), (214, 30, 10), (250, 36, 4), (292, 28, 7)])
    wins = ''.join(f'<rect x="{x}" y="{y}" width="2.2" height="2.6" fill="#ffd9a0" opacity="0.8"/>'
                   for x, y in [(52, h * 0.82), (140, h * 0.84), (224, h * 0.80), (262, h * 0.86)])
    d = (f'<g stroke="#dfe6ee" stroke-width="2.4"><path d="M{cx - 26} {cy - 10} L{cx + 26} {cy + 10} M{cx + 26} {cy - 10} L{cx - 26} {cy + 10}"/></g>'
         f'<circle cx="{cx - 28}" cy="{cy - 12}" r="6" fill="none" stroke="#dfe6ee" stroke-width="2"/><circle cx="{cx + 28}" cy="{cy - 12}" r="6" fill="none" stroke="#dfe6ee" stroke-width="2"/>'
         f'<circle cx="{cx - 28}" cy="{cy + 12}" r="6" fill="none" stroke="#dfe6ee" stroke-width="2"/><circle cx="{cx + 28}" cy="{cy + 12}" r="6" fill="none" stroke="#dfe6ee" stroke-width="2"/>'
         f'<rect x="{cx - 9}" y="{cy - 5}" width="18" height="10" rx="3" fill="#e8edf2"/>'
         f'{roofs}{wins}'
         f'<path d="M0 {h * 0.92} h{w}" stroke="#7d8ea3" stroke-width="1.4" stroke-dasharray="5 4"/>')
    return _mini(w, h, d, "#3c4f6e", "#1c2a3f")

def boat(w, h):
    shore = (f'<path d="M0 {h * 0.60} q30 -7 62 -3 l10 3 v4 H0 Z" fill="#2c4258"/>'
             + ''.join(f'<circle cx="{x}" cy="{h * 0.575}" r="1.3" fill="#ffd9a0"/>' for x in [w * 0.06, w * 0.115, w * 0.165])
             + _streaks(w * 0.11, h * 0.68, h * 0.16, "#ffd9a0", 9, 4))
    d = (f'{shore}'
         f'<rect y="{h * 0.62}" width="{w}" height="{h * 0.38}" fill="#22405c"/>'
         f'<path d="M{w * 0.30} {h * 0.62} h90 l-12 10 h-66 Z" fill="#31424f"/>'
         f'<rect x="{w * 0.44}" y="{h * 0.44}" width="26" height="{h * 0.18}" fill="#46586a"/>'
         f'<circle cx="{w * 0.52}" cy="{h * 0.55}" r="2.6" fill="#ffd9a0"/><circle cx="{w * 0.60}" cy="{h * 0.55}" r="2.6" fill="#ffd9a0"/><circle cx="{w * 0.68}" cy="{h * 0.55}" r="2.6" fill="#ffd9a0"/>'
         f'<path d="M0 {h * 0.80} q20 -5 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" stroke="#5b7b99" stroke-width="1.6" fill="none"/>')
    return _mini(w, h, d, "#7d94ad", "#42597a")

def plane(w, h):
    rain = ''.join(f'<line x1="{x}" y1="{y}" x2="{x - 4}" y2="{y + 9}" stroke="#cfd8e2" stroke-width="1" opacity="0.22"/>'
                   for x, y in [(30, 6), (80, 16), (130, 4), (185, 14), (235, 6), (285, 16), (60, 30), (160, 28), (260, 30)])
    bolt = (f'<path d="M{w * 0.815} {h * 0.05} l-9 13 h6 l-8 13 15 -15 h-6.5 l8 -11 Z" fill="#f2e3b3" opacity="0.8"/>')
    d = (f'<ellipse cx="{w * 0.30}" cy="{h * 0.02}" rx="{w * 0.42}" ry="{h * 0.13}" fill="#22314a" opacity="0.55"/>'
         f'<ellipse cx="{w * 0.82}" cy="{h * 0.05}" rx="{w * 0.30}" ry="{h * 0.12}" fill="#22314a" opacity="0.5"/>'
         + _glow(w * 0.83, h * 0.17, 15, 9, "#f2e3b3", 0.22) + bolt + rain
         + f'<path d="M{w * 0.16} {h * 0.58} q60 -26 130 -22 l34 -14 q8 -2 6 4 l-16 16 q40 2 52 10 q3 3 -3 4 l-58 4 -30 12 q-4 1 -5 -3 l-2 -10 -44 8 q-26 3 -60 -2 q-10 -2 -4 -6Z" fill="#dfe6ee"/>'
         f'<path d="M0 {h * 0.30} h{w * 0.2} M{w * 0.06} {h * 0.44} h{w * 0.16}" stroke="#aebfd2" stroke-width="2"/>'
         f'<circle cx="{w * 0.80}" cy="{h * 0.26}" r="3" fill="#ffd9a0"/>')
    return _mini(w, h, d, "#54687f", "#2c3a4f")

def ballot(w, h):
    cx = w * 0.5
    d = (_glow(cx, h * 0.52, 62, 17, "#f2c14e", 0.22)
         + f'<rect x="{cx - 26}" y="{h * 0.38}" width="52" height="{h * 0.44}" rx="3" fill="#e8e2d2"/>'
         f'<rect x="{cx - 26}" y="{h * 0.38}" width="52" height="7" fill="#b3231b"/>'
         f'<rect x="{cx - 17}" y="{h * 0.20}" width="34" height="{h * 0.30}" rx="2" fill="#f4efdd" transform="rotate(-8 {cx} {h * 0.35})"/>'
         f'<path d="M{cx - 10} {h * 0.30} l6 7 l12 -13" stroke="#20507e" stroke-width="3.4" fill="none" transform="rotate(-8 {cx} {h * 0.35})"/>')
    return _mini(w, h, d, "#77683f", "#4a3f27")

def rocket(w, h):
    cx = w * 0.52
    d = (f'<path d="M{cx} {h * 0.06} q9 12 8 26 l-8 4 l-8 -4 q-1 -14 8 -26Z" fill="#e8edf2"/>'
         f'<path d="M{cx - 8} {h * 0.34} l-9 12 h9 M{cx + 8} {h * 0.34} l9 12 h-9" fill="#c02718"/>'
         f'<rect x="{cx + 17}" y="{h * 0.30}" width="3" height="{h * 0.56}" fill="#31424f"/>'
         f'<rect x="{cx - 34}" y="{h * 0.86}" width="76" height="{h * 0.14}" fill="#0c1420"/>'
         + _glow(cx, h * 0.86, 36, 5.5, "#f6c56b", 0.35)
         + _glow(cx, h * 0.60, 13, h * 0.17, "#f2a03c", 0.5)
         + f'<ellipse cx="{cx}" cy="{h * 0.60}" rx="5.5" ry="{h * 0.13}" fill="#f8dc9a" opacity="0.75"/>'
         f'<path d="M{cx - 4} {h * 0.38} q0 12 -3 20 M{cx + 4} {h * 0.38} q0 12 3 20" stroke="#f2a03c" stroke-width="3" fill="none"/>'
         f'<circle cx="{w * 0.2}" cy="{h * 0.2}" r="1.8" fill="#fff"/><circle cx="{w * 0.8}" cy="{h * 0.3}" r="1.8" fill="#fff"/><circle cx="{w * 0.68}" cy="{h * 0.12}" r="1.4" fill="#fff"/>')
    return _mini(w, h, d, "#232f4a", "#0f1626")

def capsule(w, h):
    d = (_glow(w * 0.20, h * 0.78, 52, 9, "#e8a558", 0.35)
         + f'<path d="M{w * 0.34} {h * 0.55} q40 -34 84 -30 l-6 16 q-36 0 -72 8 Z" fill="#c8cfd6"/>'
         f'<path d="M{w * 0.40} {h * 0.30} q-4 -14 4 -20 M{w * 0.52} {h * 0.26} q-2 -12 4 -18" stroke="#e8edf2" stroke-width="1.8" fill="none"/>'
         f'<rect y="{h * 0.80}" width="{w}" height="{h * 0.20}" fill="#2c3a2a"/>'
         f'<path d="M0 {h * 0.80} h{w}" stroke="#5b7b99" stroke-width="1.6" stroke-dasharray="6 4"/>'
         f'<circle cx="{w * 0.78}" cy="{h * 0.24}" r="2.2" fill="#ffd9a0"/>')
    return _mini(w, h, d, "#4a5f7d", "#24344d")

def medal(w, h):
    cx = w * 0.5
    d = (_glow(cx, h * 0.58, 42, h * 0.30, "#f2c14e", 0.25)
         + f'<path d="M{cx - 12} 0 l10 20 M{cx + 12} 0 l-10 20" stroke="#20507e" stroke-width="7"/>'
         f'<path d="M{cx - 12} 0 l10 20 M{cx + 12} 0 l-10 20" stroke="#c02718" stroke-width="2.4"/>'
         f'<circle cx="{cx}" cy="{h * 0.58}" r="{h * 0.26}" fill="#e8b64c"/>'
         f'<circle cx="{cx}" cy="{h * 0.58}" r="{h * 0.19}" fill="none" stroke="#a37c26" stroke-width="2"/>'
         f'<path d="M{cx} {h * 0.44} l3.4 {h * 0.075} l{h * 0.10} 1 l-6.4 5.4 l1.8 {h * 0.09} l-8.2 -5 l-8.2 5 l1.8 -{h * 0.09} l-6.4 -5.4 l{h * 0.10} -1 Z" fill="#a37c26"/>')
    return _mini(w, h, d, "#5d5142", "#33291d")

def heli(w, h):
    d = (_glow(w * 0.74, h * 0.36, 58, 10, "#d6541e", 0.4)
         + f'<path d="M{w * 0.60} {h * 0.30} q-40 -26 -78 -16 q30 2 44 12 q-34 2 -52 16 q36 -6 86 6 Z" fill="#8a4a2a" opacity="0.85"/>'
         f'<ellipse cx="{w * 0.62}" cy="{h * 0.26}" rx="{w * 0.20}" ry="{h * 0.13}" fill="#6e5136" opacity="0.35"/>'
         + ''.join(f'<circle cx="{x}" cy="{y}" r="1.2" fill="#ec8a30" opacity="0.8"/>' for x, y in [(w * 0.70, h * 0.44), (w * 0.78, h * 0.40), (w * 0.84, h * 0.47)])
         + f'<ellipse cx="{w * 0.30}" cy="{h * 0.55}" rx="20" ry="{h * 0.16}" fill="#31424f"/>'
         f'<rect x="{w * 0.30}" y="{h * 0.50}" width="{w * 0.30}" height="3.4" fill="#31424f"/>'
         f'<path d="M{w * 0.16} {h * 0.42} h{w * 0.30}" stroke="#dfe6ee" stroke-width="2.2"/>'
         f'<rect x="{w * 0.56}" y="{h * 0.62}" width="2.6" height="{h * 0.20}" fill="#31424f"/>'
         f'<rect x="{w * 0.50}" y="{h * 0.82}" width="14" height="4" fill="#5b7b99"/>'
         f'<path d="M0 {h * 0.94} q26 -6 52 0 t52 0 t52 0 t52 0" stroke="#7d94ad" stroke-width="1.6" fill="none"/>')
    return _mini(w, h, d, "#6e5136", "#3c2d1e")

def drones(w, h):
    one = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})" stroke="#dfe6ee" stroke-width="2.2">'
                           f'<path d="M-14 -6 L14 6 M14 -6 L-14 6"/></g>'
                           f'<circle cx="{x - 15}" cy="{y - 7}" r="4.6" fill="none" stroke="#dfe6ee" stroke-width="1.8"/>'
                           f'<circle cx="{x + 15}" cy="{y - 7}" r="4.6" fill="none" stroke="#dfe6ee" stroke-width="1.8"/>'
                           f'<rect x="{x - 5}" y="{y - 3}" width="10" height="6" rx="2" fill="#e8edf2"/>')
    town = ''.join(f'<rect x="{x}" y="{h * 0.90 - rh}" width="{rw}" height="{rh + h * 0.10}" fill="#101825"/>'
                   for x, rw, rh in [(0, 44, 4), (50, 34, 8), (90, 48, 3), (144, 36, 7), (186, 42, 4), (234, 32, 9), (272, 48, 5)])
    wins = ''.join(f'<circle cx="{x}" cy="{y}" r="1.1" fill="#ffd9a0" opacity="0.75"/>'
                   for x, y in [(24, h * 0.90), (66, h * 0.885), (160, h * 0.90), (205, h * 0.905), (252, h * 0.875), (296, h * 0.895)])
    d = (one(w * 0.30, h * 0.40, 1.0) + one(w * 0.62, h * 0.58, 0.8) + one(w * 0.82, h * 0.28, 0.66)
         + town + wins)
    return _mini(w, h, d, "#3c4f6e", "#1c2a3f")

SCENES = {"arc": arc, "tanker": tanker, "tally": tally, "trophy": trophy, "f1": f1, "mine": mine,
          "drone": drone, "boat": boat, "plane": plane, "ballot": ballot, "rocket": rocket,
          "capsule": capsule, "medal": medal, "heli": heli, "drones": drones}
