# SV scene engine — written from zero for the SUPER VERSION.
# Every scene: layered SVG, viewBox 320xH, slice-fit. Gradients/glows, no filters.
import math

def _defs(uid, stops, x1=0, y1=0, x2=0, y2=1):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{uid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'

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
    dots = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.1" fill="{seats[i]}"/>' for i, (a, x, y) in enumerate(pos[:total]))
    bx, by = cx, cy - (h + 16)
    legend = ''.join(
        f'<circle cx="{10 + i * 78}" cy="9" r="3.4" fill="{c}"/><text x="{16 + i * 78}" y="12" font-family="sans-serif" font-size="8" font-weight="700" fill="#22303c">{nm} {n}</text>'
        for i, (nm, n, c) in enumerate(parties))
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">'
            f'<defs>{_defs("arcbg", [(0, "#f6efdb"), (1, "#e9dcba")])}</defs>'
            f'<rect width="{w}" height="{h}" fill="url(#arcbg)"/>'
            f'{dots}'
            f'<line x1="{cx}" y1="{cy - 52}" x2="{bx}" y2="{by}" stroke="#b3231b" stroke-width="1.2" stroke-dasharray="4 3"/>'
            f'{legend}</svg>')

def tanker(w, h):
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">'
            f'<defs>{_defs("tk sky", [(0, "#2c3e63"), (0.55, "#8a5a44"), (0.78, "#d98a4a"), (1, "#e8a558")])}'
            f'{_defs("tksea", [(0, "#31435f"), (1, "#131f31")])}</defs>'
            f'<rect width="{w}" height="{h * 0.72:.0f}" fill="url(#tk sky)"/>'
            f'<rect y="{h * 0.72:.0f}" width="{w}" height="{h * 0.28:.0f}" fill="url(#tksea)"/>'
            f'<ellipse cx="{w * 0.68}" cy="{h * 0.70}" rx="70" ry="7" fill="#f4b266" opacity="0.5"/>'
            f'<path d="M{ w * 0.30} {h * 0.70} h150 l-14 12 h-122 Z" fill="#1d2733"/>'
            f'<rect x="{w * 0.34}" y="{h * 0.60}" width="120" height="{h * 0.10}" fill="#27333f"/>'
            f'<rect x="{w * 0.40}" y="{h * 0.52}" width="16" height="{h * 0.09}" fill="#1d2733"/>'
            f'<path d="M{w * 0.60} {h * 0.60} q6 -26 2 -38 q14 10 10 24 q12 -4 8 14 Z" fill="#e06426"/>'
            f'<path d="M{w * 0.615} {h * 0.60} q3 -16 1 -24 q8 7 5 16 q7 -2 4 8 Z" fill="#f2a03c"/>'
            f'<path d="M{w * 0.63} {h * 0.50} q10 -14 4 -26" stroke="#4a4a52" stroke-width="5" fill="none" opacity="0.55" stroke-linecap="round"/>'
            f'<circle cx="{w * 0.16}" cy="{h * 0.66}" r="4" fill="#f6d9a0"/><circle cx="{w * 0.16}" cy="{h * 0.66}" r="8" fill="#f6d9a0" opacity="0.3"/>'
            f'<path d="M{w * 0.16} {h * 0.66} l-3 8 M{w * 0.16} {h * 0.66} l3 8 M{w * 0.16} {h * 0.66} l-7 3 M{w * 0.16} {h * 0.66} l7 3" stroke="#f6d9a0" stroke-width="1.6"/>'
            f'<text x="{w * 0.055}" y="{h * 0.60}" font-family="sans-serif" font-size="8" font-weight="700" fill="#ffe9c4">MINE</text>'
            f'<text x="{w * 0.565}" y="{h * 0.44}" font-family="sans-serif" font-size="8" font-weight="700" fill="#ffe9c4">FIRE</text>'
            f'</svg>').replace('tk sky', 'tksky').replace('tksea', 'tksea')

def tally(w, h):
    bars = [("KMT", 11, "#20507e"), ("DPP", 10, "#3d7a37")]
    rows = ''
    for i, (nm, n, c) in enumerate(bars):
        y = h * 0.30 + i * h * 0.26
        rows += (f'<text x="{w * 0.30}" y="{y + 4}" font-family="sans-serif" font-size="10" font-weight="800" fill="#22303c">{nm}</text>'
                 f'<rect x="{w * 0.42}" y="{y - 6}" width="{n * 11}" height="11" fill="{c}"/>'
                 f'<text x="{w * 0.42 + n * 11 + 6}" y="{y + 4}" font-family="sans-serif" font-size="10" font-weight="800" fill="#22303c">{n}</text>')
    island = (f'<g transform="translate({w * 0.02} {-h * 0.04}) scale(0.82)"><path d="M{w * 0.13} {h * 0.14} q14 4 12 16 q-2 8 3 14 q6 8 1 16 q-4 7 -11 4 q-8 -3 -7 -12 q1 -8 -3 -15 q-3 -9 5 -23 Z" fill="#7a8b6f"/></g>')
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">'
            f'<defs>{_defs("tlbg", [(0, "#f6efdb"), (1, "#eee1c2")])}</defs>'
            f'<rect width="{w}" height="{h}" fill="url(#tlbg)"/>'
            f'{island}'
            f'{rows}'
            f'</svg>')

def _mini(w, h, draw, bg0="#31435f", bg1="#1a2637"):
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">'
            f'<defs>{_defs("mbg", [(0, bg0), (1, bg1)])}</defs>'
            f'<rect width="{w}" height="{h}" fill="url(#mbg)"/>{draw}</svg>')

def trophy(w, h):
    cx = w / 2
    d = (f'<path d="M{cx - 12} {h * 0.24} h24 v8 a12 11 0 0 1 -24 0 Z" fill="#e8b64c"/>'
         f'<path d="M{cx - 12} {h * 0.30} a9 7 0 1 1 3 -11 M{cx + 12} {h * 0.30} a9 7 0 1 0 -3 -11" stroke="#e8b64c" stroke-width="2.6" fill="none"/>'
         f'<rect x="{cx - 2.6}" y="{h * 0.56}" width="5.2" height="{h * 0.13}" fill="#c99b38"/>'
         f'<rect x="{cx - 10}" y="{h * 0.71}" width="20" height="{h * 0.11}" fill="#8a6a24"/>'
         f'<ellipse cx="{cx}" cy="{h * 0.36}" rx="27" ry="8" fill="#ffe9a8" opacity="0.25"/>')
    return _mini(w, h, d, "#5a4632", "#2e2119")

def f1(w, h):
    d = (f'<rect y="{h * 0.72}" width="{w}" height="{h * 0.28}" fill="#10151d"/>'
         f'<path d="M{w * 0.18} {h * 0.66} q30 -14 62 -12 l26 8 q4 4 -2 6 l-84 4 q-10 -2 -4 -6Z" fill="#c02718"/>'
         f'<circle cx="{w * 0.30}" cy="{h * 0.72}" r="{h * 0.13}" fill="#0a0d12"/><circle cx="{w * 0.62}" cy="{h * 0.72}" r="{h * 0.13}" fill="#0a0d12"/>'
         f'<rect x="{w * 0.60}" y="{h * 0.40}" width="{w * 0.20}" height="4" fill="#7a1620"/>'
         f'<circle cx="{w * 0.85}" cy="{h * 0.30}" r="3" fill="#ffd9a0"/><circle cx="{w * 0.70}" cy="{h * 0.20}" r="2.4" fill="#ffd9a0"/>')
    return _mini(w, h, d, "#26355c", "#131f31")

def mine(w, h):
    d = (f'<path d="M0 {h * 0.85} L{w * 0.3} {h * 0.45} L{w * 0.55} {h * 0.85} Z" fill="#241d16"/>'
         f'<path d="M{w * 0.45} {h * 0.85} L{w * 0.72} {h * 0.38} L{w} {h * 0.85} Z" fill="#2e251b"/>'
         f'<ellipse cx="{w * 0.52}" cy="{h * 0.88}" rx="9" ry="4.5" fill="#05070a"/>'
         f'<path d="M{w * 0.10} {h * 0.30} l3 6 M{w * 0.16} {h * 0.24} l2 5" stroke="#e8e2d2" stroke-width="1.6"/>')
    return _mini(w, h, d, "#6b5a41", "#3a2f22")

def drone(w, h):
    cx, cy = w * 0.5, h * 0.44
    d = (f'<g stroke="#dfe6ee" stroke-width="2.4"><path d="M{cx - 26} {cy - 10} L{cx + 26} {cy + 10} M{cx + 26} {cy - 10} L{cx - 26} {cy + 10}"/></g>'
         f'<circle cx="{cx - 28}" cy="{cy - 12}" r="6" fill="none" stroke="#dfe6ee" stroke-width="2"/><circle cx="{cx + 28}" cy="{cy - 12}" r="6" fill="none" stroke="#dfe6ee" stroke-width="2"/>'
         f'<circle cx="{cx - 28}" cy="{cy + 12}" r="6" fill="none" stroke="#dfe6ee" stroke-width="2"/><circle cx="{cx + 28}" cy="{cy + 12}" r="6" fill="none" stroke="#dfe6ee" stroke-width="2"/>'
         f'<rect x="{cx - 9}" y="{cy - 5}" width="18" height="10" rx="3" fill="#e8edf2"/>'
         f'<path d="M0 {h * 0.92} h{w}" stroke="#7d8ea3" stroke-width="1.4" stroke-dasharray="5 4"/>')
    return _mini(w, h, d, "#3c4f6e", "#1c2a3f")

def boat(w, h):
    d = (f'<rect y="{h * 0.62}" width="{w}" height="{h * 0.38}" fill="#22405c"/>'
         f'<path d="M{w * 0.30} {h * 0.62} h90 l-12 10 h-66 Z" fill="#31424f"/>'
         f'<rect x="{w * 0.44}" y="{h * 0.44}" width="26" height="{h * 0.18}" fill="#46586a"/>'
         f'<circle cx="{w * 0.52}" cy="{h * 0.55}" r="2.6" fill="#ffd9a0"/><circle cx="{w * 0.60}" cy="{h * 0.55}" r="2.6" fill="#ffd9a0"/><circle cx="{w * 0.68}" cy="{h * 0.55}" r="2.6" fill="#ffd9a0"/>'
         f'<path d="M0 {h * 0.80} q20 -5 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" stroke="#5b7b99" stroke-width="1.6" fill="none"/>')
    return _mini(w, h, d, "#7d94ad", "#42597a")

def plane(w, h):
    d = (f'<path d="M{w * 0.16} {h * 0.58} q60 -26 130 -22 l34 -14 q8 -2 6 4 l-16 16 q40 2 52 10 q3 3 -3 4 l-58 4 -30 12 q-4 1 -5 -3 l-2 -10 -44 8 q-26 3 -60 -2 q-10 -2 -4 -6Z" fill="#dfe6ee"/>'
         f'<path d="M0 {h * 0.30} h{w * 0.2} M{w * 0.06} {h * 0.44} h{w * 0.16}" stroke="#aebfd2" stroke-width="2"/>'
         f'<circle cx="{w * 0.80}" cy="{h * 0.26}" r="3" fill="#ffd9a0"/>')
    return _mini(w, h, d, "#54687f", "#2c3a4f")

def ballot(w, h):
    cx = w * 0.5
    d = (f'<rect x="{cx - 26}" y="{h * 0.38}" width="52" height="{h * 0.44}" rx="3" fill="#e8e2d2"/>'
         f'<rect x="{cx - 26}" y="{h * 0.38}" width="52" height="7" fill="#b3231b"/>'
         f'<rect x="{cx - 17}" y="{h * 0.20}" width="34" height="{h * 0.30}" rx="2" fill="#f4efdd" transform="rotate(-8 {cx} {h * 0.35})"/>'
         f'<path d="M{cx - 10} {h * 0.30} l6 7 l12 -13" stroke="#20507e" stroke-width="3.4" fill="none" transform="rotate(-8 {cx} {h * 0.35})"/>')
    return _mini(w, h, d, "#77683f", "#4a3f27")

def rocket(w, h):
    cx = w * 0.52
    d = (f'<path d="M{cx} {h * 0.06} q9 12 8 26 l-8 4 l-8 -4 q-1 -14 8 -26Z" fill="#e8edf2"/>'
         f'<path d="M{cx - 8} {h * 0.34} l-9 12 h9 M{cx + 8} {h * 0.34} l9 12 h-9" fill="#c02718"/>'
         f'<path d="M{cx - 4} {h * 0.38} q0 12 -3 20 M{cx + 4} {h * 0.38} q0 12 3 20" stroke="#f2a03c" stroke-width="3" fill="none"/>'
         f'<ellipse cx="{cx}" cy="{h * 0.66}" rx="7" ry="{h * 0.16}" fill="#f6c56b" opacity="0.8"/>'
         f'<circle cx="{w * 0.2}" cy="{h * 0.2}" r="1.8" fill="#fff"/><circle cx="{w * 0.8}" cy="{h * 0.3}" r="1.8" fill="#fff"/><circle cx="{w * 0.68}" cy="{h * 0.12}" r="1.4" fill="#fff"/>')
    return _mini(w, h, d, "#232f4a", "#0f1626")

def capsule(w, h):
    d = (f'<path d="M{w * 0.34} {h * 0.55} q40 -34 84 -30 l-6 16 q-36 0 -72 8 Z" fill="#c8cfd6"/>'
         f'<path d="M{w * 0.40} {h * 0.30} q-4 -14 4 -20 M{w * 0.52} {h * 0.26} q-2 -12 4 -18" stroke="#e8edf2" stroke-width="1.8" fill="none"/>'
         f'<path d="M0 {h * 0.80} h{w}" stroke="#5b7b99" stroke-width="1.6" stroke-dasharray="6 4"/>'
         f'<circle cx="{w * 0.78}" cy="{h * 0.24}" r="2.2" fill="#ffd9a0"/>')
    return _mini(w, h, d, "#4a5f7d", "#24344d")

def medal(w, h):
    cx = w * 0.5
    d = (f'<path d="M{cx - 12} 0 l10 20 M{cx + 12} 0 l-10 20" stroke="#20507e" stroke-width="7"/>'
         f'<path d="M{cx - 12} 0 l10 20 M{cx + 12} 0 l-10 20" stroke="#c02718" stroke-width="2.4"/>'
         f'<circle cx="{cx}" cy="{h * 0.58}" r="{h * 0.26}" fill="#e8b64c"/>'
         f'<circle cx="{cx}" cy="{h * 0.58}" r="{h * 0.19}" fill="none" stroke="#a37c26" stroke-width="2"/>'
         f'<path d="M{cx} {h * 0.44} l3.4 {h * 0.075} l{h * 0.10} 1 l-6.4 5.4 l1.8 {h * 0.09} l-8.2 -5 l-8.2 5 l1.8 -{h * 0.09} l-6.4 -5.4 l{h * 0.10} -1 Z" fill="#a37c26"/>')
    return _mini(w, h, d, "#5d5142", "#33291d")

def heli(w, h):
    d = (f'<path d="M{w * 0.60} {h * 0.30} q-40 -26 -78 -16 q30 2 44 12 q-34 2 -52 16 q36 -6 86 6 Z" fill="#8a4a2a" opacity="0.85"/>'
         f'<ellipse cx="{w * 0.30}" cy="{h * 0.55}" rx="20" ry="{h * 0.16}" fill="#31424f"/>'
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
    d = (one(w * 0.30, h * 0.40, 1.0) + one(w * 0.62, h * 0.58, 0.8) + one(w * 0.82, h * 0.28, 0.66)
)
    return _mini(w, h, d, "#3c4f6e", "#1c2a3f")

SCENES = {"arc": arc, "tanker": tanker, "tally": tally, "trophy": trophy, "f1": f1, "mine": mine,
          "drone": drone, "boat": boat, "plane": plane, "ballot": ballot, "rocket": rocket,
          "capsule": capsule, "medal": medal, "heli": heli, "drones": drones}
