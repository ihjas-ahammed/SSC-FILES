#!/usr/bin/env python3
"""Draws every SVG figure used by the app and the PDF.

Run:  python3 figures.py        -> writes figs/<name>.svg (light-theme preview) and figs/figures.json (raw markup)

Figures use only the classes in KIT below, so the app can recolour them for dark mode. No ids are used
(the same figure can appear twice on a page). Motion is SMIL and the resting frame is always complete.
"""
import json, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))

# Light values of the figure kit. The app has the same classes with light/dark colours.
KIT = """
.f-k{fill:none;stroke:#14161b;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.f-k1{fill:none;stroke:#14161b;stroke-width:1.3;stroke-linecap:round;stroke-linejoin:round}
.f-m{fill:none;stroke:#8a8f9c;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.f-d{fill:none;stroke:#8a8f9c;stroke-width:1.5;stroke-dasharray:4 4}
.f-h{fill:none;stroke:#e0475b;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.f-c{fill:none;stroke:#3d7fd6;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.f-o{fill:none;stroke:#e8831a;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.f-h1{fill:none;stroke:#e0475b;stroke-width:1.4;stroke-linejoin:round}.f-c1{fill:none;stroke:#3d7fd6;stroke-width:1.4;stroke-linejoin:round}
.f-fk{fill:#14161b}.f-fm{fill:#8a8f9c}.f-fh{fill:#e0475b}.f-fc{fill:#3d7fd6}.f-fo{fill:#e8831a}.f-fy{fill:#f2c230}
.f-ah{fill:#e0475b;opacity:.16}.f-ac{fill:#3d7fd6;opacity:.16}.f-ao{fill:#e8831a;opacity:.2}
.f-s{fill:#f0f1f4}.f-p{fill:#fff;stroke:#c9ccd6;stroke-width:1.5}
.f-t{font:600 13px Archivo,'Source Sans 3',sans-serif;fill:#14161b}.f-ts{font:500 12px Archivo,'Source Sans 3',sans-serif;fill:#5d6271}
.f-tb{font:800 15px Archivo,'Source Sans 3',sans-serif;fill:#14161b}.f-th{font:700 13px Archivo,'Source Sans 3',sans-serif;fill:#c02f45}
.f-tc{font:700 13px Archivo,'Source Sans 3',sans-serif;fill:#2563b8}.f-to{font:700 13px Archivo,'Source Sans 3',sans-serif;fill:#a85a08}
.f-tw{font:800 13px Archivo,'Source Sans 3',sans-serif;fill:#fff}
"""

F = {}


def n(v):
    s = f'{v:.1f}'
    return s[:-2] if s.endswith('.0') else s


def T(x, y, s, c='f-t', a='middle'):
    """Text. Use _x_ for a subscript and ^x^ for a superscript, *x* for an italic symbol."""
    import re
    s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    s = re.sub(r'\*([^*]+)\*', r'<tspan font-style="italic">\1</tspan>', s)
    s = re.sub(r'_([^_]+)_', r'<tspan dy="3.5" font-size="9.5">\1</tspan><tspan dy="-3.5">&#8203;</tspan>', s)
    s = re.sub(r'\^([^^]+)\^', r'<tspan dy="-5" font-size="9.5">\1</tspan><tspan dy="5">&#8203;</tspan>', s)
    an = f' text-anchor="{a}"' if a != 'start' else ''
    return f'<text x="{n(x)}" y="{n(y)}" class="{c}"{an}>{s}</text>'


def L(x1, y1, x2, y2, c='f-k'):
    return f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"/>'


def P(pts, c='f-k', close=False):
    return f'<path class="{c}" d="M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in pts) + ('Z' if close else '') + '"/>'


def D(d, c='f-k'):
    return f'<path class="{c}" d="{d}"/>'


def R(x, y, w, h, c='f-k', r=0):
    return f'<rect class="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"' + (f' rx="{r}"' if r else '') + '/>'


def C(x, y, r, c='f-fk', inner=''):
    return f'<circle class="{c}" cx="{n(x)}" cy="{n(y)}" r="{n(r)}"' + (f'>{inner}</circle>' if inner else '/>')


FILL = {'f-k': 'f-fk', 'f-k1': 'f-fk', 'f-m': 'f-fm', 'f-h': 'f-fh', 'f-c': 'f-fc', 'f-o': 'f-fo', 'f-h1': 'f-fh', 'f-c1': 'f-fc', 'f-d': 'f-fm'}


def A(x1, y1, x2, y2, c='f-k', s=8, both=False):
    """Arrow from (x1,y1) to (x2,y2)."""
    a = math.atan2(y2 - y1, x2 - x1)

    def head(x, y, a):
        p = [(x, y), (x - s * math.cos(a - .42), y - s * math.sin(a - .42)), (x - s * math.cos(a + .42), y - s * math.sin(a + .42))]
        return P(p, FILL[c], True)
    q = s * .8
    out = L(x1 + (q * math.cos(a) if both else 0), y1 + (q * math.sin(a) if both else 0), x2 - q * math.cos(a), y2 - q * math.sin(a), c) + head(x2, y2, a)
    return out + (head(x1, y1, a + math.pi) if both else '')


def fig(name, h, *parts, alt='', top=0):
    F[name] = {'h': h - top, 'alt': alt, 's': f'<svg viewBox="0 {top} 340 {h - top}" role="img" aria-label="{alt}">' + ''.join(parts) + '</svg>'}


def axes(x, y, w, h, xl='', yl='', c='f-k1'):
    """Axes with origin (x,y), width w to the right and height h up."""
    s = A(x, y, x + w, y, c, 7) + A(x, y, x, y - h, c, 7)
    if xl: s += T(x + w - 1, y + 14, xl, 'f-ts', 'end')
    if yl: s += T(x - 6, y - h + 9, yl, 'f-ts', 'end')
    return s


def flame(x, y, k=1.0):
    d = lambda p: ' '.join(p)
    a = f'M{n(x)} {n(y-22*k)}c{n(3*k)} {n(7*k)} {n(10*k)} {n(9*k)} {n(10*k)} {n(16*k)}a{n(10*k)} {n(9*k)} 0 0 1 {n(-20*k)} 0c0 {n(-5*k)} {n(4*k)} {n(-7*k)} {n(5*k)} {n(-10*k)}c1 {n(3*k)} {n(3*k)} {n(4*k)} {n(4*k)} {n(4*k)}c0 {n(-4*k)} {n(-1*k)} {n(-7*k)} {n(1*k)} {n(-10*k)}z'
    b = f'M{n(x)} {n(y-10*k)}c{n(2*k)} {n(3*k)} {n(4.5*k)} {n(4*k)} {n(4.5*k)} {n(6.5*k)}a{n(4.5*k)} {n(4*k)} 0 0 1 {n(-9*k)} 0c0 {n(-3*k)} {n(3.5*k)} {n(-3.5*k)} {n(4.5*k)} {n(-6.5*k)}z'
    return D(a, 'f-fo') + D(b, 'f-fy')


def dots(x, y, w, h, m, seed, c='f-fk', r=3, gap=10):
    rnd = random.Random(seed); pts = []
    for _ in range(4000):
        p = (x + r + 2 + rnd.random() * (w - 2 * r - 4), y + r + 2 + rnd.random() * (h - 2 * r - 4))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > gap * gap for q in pts): pts.append(p)
        if len(pts) == m: break
    return pts


def jig(pts, c, r=3, seed=1, amp=3.2):
    """Dots that jiggle gently (thermal motion)."""
    rnd = random.Random(seed); s = ''
    for x, y in pts:
        dx = [rnd.uniform(-amp, amp) for _ in range(3)]; dy = [rnd.uniform(-amp, amp) for _ in range(3)]
        v = ';'.join(['0 0'] + [f'{n(a)} {n(b)}' for a, b in zip(dx, dy)] + ['0 0'])
        s += C(x, y, r, c, f'<animateTransform attributeName="transform" type="translate" values="{v}" dur="{rnd.uniform(1.6,3):.1f}s" repeatCount="indefinite"/>')
    return s


def curve(f, a, b, sx, sy, m=60):
    return [(sx(a + (b - a) * i / m), sy(f(a + (b - a) * i / m))) for i in range(m + 1)]


# ───────────── a: ideal gas ─────────────
def rain(labels):
    out = ''
    rnd = random.Random(5)
    for i, (w, cap) in enumerate([(16, 'tiny roof'), (46, '100× the area'), (92, 'huge roof')]):
        x0 = 8 + i * 112; cx = x0 + 50
        if labels:
            out += P([(cx - w / 2, 46), (cx - w / 2, 34), (cx + w / 2, 34), (cx + w / 2, 46)], 'f-k')
            drops = [1, 4, 12][i]
            for j in range(drops):
                dx = cx + (0 if drops == 1 else (j / (drops - 1) - .5) * (w - 6)); dy = rnd.uniform(4, 16)
                out += f'<path class="f-c" d="M{n(dx)} {n(dy)}v7"><animateTransform attributeName="transform" type="translate" values="0 -6;0 12;0 -6" keyTimes="0;.96;1" dur="{rnd.uniform(.7,1.2):.2f}s" repeatCount="indefinite"/></path>'
        y0 = 128; H = 58; mean = 26
        out += axes(x0 + 4, y0, 98, H, '*t*' if i == 2 else '', '')
        if i == 0:
            pts = [(x0 + 5, y0)]
            for t in (9, 27, 33, 52, 60, 81):
                pts += [(x0 + 5 + t, y0), (x0 + 6 + t, y0 - 50), (x0 + 8 + t, y0)]
            pts.append((x0 + 96, y0))
        else:
            amp = [0, 11, 1.1][i]; v = 0; pts = []
            for t in range(0, 91, 2):
                v = .35 * v + rnd.gauss(0, 1); pts.append((x0 + 5 + t, y0 - mean - max(-22, min(24, amp * v))))
        out += P(pts, 'f-c1' if i < 2 else 'f-c')
        out += L(x0 + 5, y0 - mean, x0 + 96, y0 - mean, 'f-d')
        out += T(cx, 150, cap if labels else 'ABC'[i], 'f-ts' if labels else 'f-tb')
    out += T(6, 66, 'force / area', 'f-ts', 'start')
    return out


fig('rain', 156, rain(True), alt='Force per unit area against time for a tiny, a larger and a huge roof: separate spikes, then a noisy line, then an almost steady line at the same average')
fig('rainq', 156, rain(False), top=52, alt='Three traces of force per unit area against time, labelled A, B and C')


def halves(lab):
    p1 = dots(20, 34, 146, 82, 17, 3); p2 = dots(174, 34, 146, 82, 17, 8)
    s = R(16, 30, 308, 90, 'f-k', 4) + jig(p1, 'f-fc', 3, 1) + jig(p2, 'f-fc', 3, 2) + D('M170 18V134', 'f-h') + T(170, 12, 'imaginary plane', 'f-ts')
    if lab:
        s += T(93, 142, '½*V*,  ½*U*', 'f-th') + T(93, 160, 'same *p*,  same *T*', 'f-tc') + T(247, 142, '½*V*,  ½*U*', 'f-th') + T(247, 160, 'same *p*,  same *T*', 'f-tc')
    return s


fig('halves', 166, halves(True), alt='A box of gas cut by an imaginary plane. Each half has half the volume and half the internal energy but the same pressure and temperature')
fig('halvesq', 138, halves(False), alt='A box of gas cut into two equal halves by an imaginary plane')


def gaslaws():
    s = ''
    for i, (xl, yl, name, fixed, kind) in enumerate([('*V*', '*p*', 'Boyle', '*T* fixed', 'h'), ('*T*', '*V*', 'Charles', '*p* fixed', 'l'), ('*T*', '*p*', 'Gay-Lussac', '*V* fixed', 'l')]):
        x = 24 + i * 112
        s += axes(x, 92, 84, 78, xl, yl)
        if kind == 'h':
            s += P(curve(lambda v: 1 / v, .2, 1.1, lambda v: x + v * 66, lambda p: 92 - p * 14), 'f-h')
        else:
            s += P([(x, 92), (x + 20, 76)], 'f-d') + L(x + 20, 76, x + 70, 36, 'f-c')
        s += T(x + 40, 124, name, 'f-tb') + T(x + 40, 141, fixed, 'f-ts')
    return s


fig('gaslaws', 148, gaslaws(), alt='Three graphs. Boyle: p falls as 1 over V at fixed T. Charles: V is proportional to T at fixed p. Gay-Lussac: p is proportional to T at fixed V')
fig('idealfail', 196,
    axes(34, 168, 296, 156, 'density →', ''), T(28, 24, '*T*', 'f-ts', 'end'),
    R(36, 14, 286, 30, 'f-ah'), R(222, 44, 100, 74, 'f-ao'), R(36, 118, 186, 48, 'f-ac'), R(222, 118, 100, 48, 'f-ah'),
    T(178, 33, 'relativistic: speeds near *c*', 'f-th'),
    T(129, 78, 'ideal gas works', 'f-tb'), T(129, 96, 'dilute and warm', 'f-ts'),
    T(272, 76, 'dense: size', 'f-to'), T(272, 92, 'and forces', 'f-to'),
    T(129, 146, 'cold: it liquefies', 'f-tc'),
    T(272, 139, 'quantum:', 'f-th'), T(272, 155, 'waves overlap', 'f-th'),
    alt='Map of temperature against density. The ideal gas model works for dilute warm gas and fails when the gas is relativistic, dense, cold or quantum')


def approaches():
    s = ''
    for i, (nm, sub) in enumerate([('Thermodynamics', 'bulk quantities'), ('Kinetic theory', 'moving molecules'), ('Statistical mech.', 'microstates')]):
        x = 10 + i * 112
        s += R(x, 10, 96, 76, 'f-p', 8) + T(x + 48, 106, nm, 'f-t') + T(x + 48, 122, sub, 'f-ts')
    s += D('M30 62a28 28 0 0 1 56 0', 'f-k') + A(58, 62, 74, 42, 'f-h', 7) + C(58, 62, 3) + T(58, 79, '*p*  *V*  *T*', 'f-t')
    for (x, y), (dx, dy) in zip([(140, 28), (172, 34), (204, 26), (146, 62), (178, 68), (204, 58)], [(12, 8), (-6, 14), (-12, 10), (14, -6), (12, -12), (-14, 6)]):
        s += C(x, y, 4, 'f-fc') + A(x, y, x + dx, y + dy, 'f-c1', 5)
    rnd = random.Random(4)
    for r in range(4):
        for c in range(5):
            on = rnd.random() < .5
            s += R(243 + c * 16, 17 + r * 16, 12, 12, 'f-fo' if on else 'f-s', 2)
    return s


fig('approaches', 128, approaches(), alt='Three approaches: thermodynamics uses bulk quantities, kinetic theory uses moving molecules, statistical mechanics uses microstates')


def counting():
    X = lambda lg: 20 + (lg + .3) / 10.8 * 304
    s = A(14, 70, 332, 70, 'f-k', 8)
    for lg, a in [(0, '1 yr'), (4, '10^4^ yr')]:
        s += L(X(lg), 64, X(lg), 76, 'f-k') + T(X(lg), 92, a, 'f-ts')
    s += R(X(-.3), 63, X(8.3) - X(-.3), 14, 'f-ah') + C(X(8.32), 70, 6, 'f-fh') + L(X(8.32), 62, X(8.32), 42, 'f-h') + T(X(8.32), 18, '2 × 10^8^ years', 'f-th') + T(X(8.32), 34, 'just to count 1 kg', 'f-ts')
    s += C(X(10.14), 70, 5, 'f-fc') + T(332, 94, 'Universe', 'f-tc', 'end') + T(332, 109, '1.4 × 10^10^ yr', 'f-ts', 'end') + T(14, 112, 'log scale of time', 'f-ts', 'start')
    return s


fig('counting', 118, counting(), alt='Log scale of time: counting the molecules in 1 kg of nitrogen takes about 2 times 10 to the 8 years, not far below the age of the Universe')


# ───────────── b: heat ─────────────
def hands():
    s = R(8, 62, 82, 46, 'f-c', 12) + T(49, 82, 'cold hands', 'f-tc') + T(49, 98, 'at *T*_i_', 'f-ts')
    s += R(250, 62, 82, 46, 'f-h', 12) + T(291, 82, 'warm hands', 'f-th') + T(291, 98, 'at *T*_f_', 'f-ts')
    s += D('M62 58C84 18 118 22 134 22', 'f-o') + A(206, 22, 272, 56, 'f-o') + flame(170, 34, .95) + T(170, 54, '*Q* > 0,  *W* = 0', 'f-to')
    s += D('M62 112C84 148 118 146 132 146', 'f-k') + A(208, 146, 272, 114, 'f-k')
    s += f'<g><path class="f-k" d="M142 141h46"/><animateTransform attributeName="transform" type="translate" values="-4 0;4 0;-4 0" dur=".7s" repeatCount="indefinite"/></g><g><path class="f-k" d="M152 151h46"/><animateTransform attributeName="transform" type="translate" values="4 0;-4 0;4 0" dur=".7s" repeatCount="indefinite"/></g>'
    s += T(170, 128, '*Q* = 0,  *W* > 0', 'f-t') + T(170, 172, 'rubbing', 'f-ts') + T(214, 14, 'fire', 'f-ts')
    return s


fig('hands', 178, hands(), alt='Two routes from cold hands to warm hands: a fire supplies heat and no work, rubbing supplies work and no heat')


def capladder():
    s = ''
    for i, (h1, sym, unit, ex, sub) in enumerate([('whole body', '*C*', 'J K^−1^', '523', '0.125 kg'), ('per kg', '*c* = *C*/*m*', 'J K^−1^ kg^−1^', '4184', '1 kg'), ('per mole', '*C*_m_ = *cM*', 'J K^−1^ mol^−1^', '75.3', '18 g')]):
        x = 8 + i * 112; cx = x + 50
        s += R(x, 8, 100, 118, 'f-p', 10) + T(cx, 26, h1, 'f-ts') + T(cx, 46, sym, 'f-tb') + T(cx, 63, unit, 'f-ts')
        h = [20, 30, 9][i]
        s += R(cx - 17, 112 - h, 34, h, 'f-ac') + P([(cx - 17, 80), (cx - 17, 112), (cx + 17, 112), (cx + 17, 80)], 'f-c1') + T(cx, 142, ex, 'f-tc') + T(cx, 157, sub + ' water' if i != 1 else '1 kg water', 'f-ts')
    return s


fig('capladder', 164, capladder(), alt='Heat capacity C of a whole body, specific heat capacity c per kilogram, molar heat capacity per mole, with values for water 523, 4184 and 75.3')


def cvcp():
    s = ''
    for i in (0, 1):
        x = 30 + i * 172; top = 48 if i == 0 else 30
        s += P([(x, 16), (x, 104), (x + 84, 104), (x + 84, 16)], 'f-k')
        d = dots(x + 3, 62 if i else 52, 78, 38 if i else 48, 11, 5 + i); s += jig(d, 'f-fc', 3, 3 + i)
        mv = '<animateTransform attributeName="transform" type="translate" values="0 8;0 -4;0 8" dur="4s" repeatCount="indefinite"/>' if i else ''
        s += f'<g>{R(x + 2, top, 80, 8, "f-fk", 2)}' + (R(x + 30, top - 14, 24, 14, 'f-fm', 2) if i else C(x + 1, 52, 4, 'f-fh') + C(x + 83, 52, 4, 'f-fh')) + mv + '</g>'
        s += flame(x + 42, 136, .9)
        s += T(x + 42, 157, '*V* fixed' if i == 0 else '*p* fixed', 'f-tb') + T(x + 42, 174, 'all heat raises *U*' if i == 0 else 'heat raises *U* and does work', 'f-ts')
    s += A(300, 58, 300, 20, 'f-h', 8) + T(308, 44, '*W*', 'f-th', 'start')
    return s


fig('cvcp', 180, cvcp(), alt='Left: gas heated at fixed volume, all the heat goes into internal energy. Right: gas heated at fixed pressure lifts the piston, so the heat pays for internal energy and work')


# ───────────── c: equilibrium ─────────────
def thermalize():
    X = lambda t: 40 + t * 54; Y = lambda T_: 122 - T_ * 1.05
    hot = curve(lambda t: 45 + 45 * math.exp(-t), 0, 4.8, X, Y); cold = curve(lambda t: 45 - 30 * math.exp(-t), 0, 4.8, X, Y)
    s = axes(40, 122, 290, 112, 'time', '*T*') + L(40, Y(45), 316, Y(45), 'f-d') + P(hot, 'f-h') + P(cold, 'f-c')
    s += T(80, 30, 'hot body', 'f-th', 'start') + T(80, 112, 'cold body', 'f-tc', 'start') + T(312, Y(45) - 8, '*T*_f_', 'f-t', 'end')
    s += A(60, 150, 314, 150, 'f-k', 9) + T(187, 168, 'arrow of time: never the other way', 'f-ts')
    return s


fig('thermalize', 174, thermalize(), alt='Temperature against time: the hot body cools and the cold body warms until both reach the final temperature, never the reverse')
fig('zeroth', 160,
    R(132, 8, 76, 40, 'f-p', 10), T(170, 25, 'thermometer', 'f-ts'), T(170, 41, 'C', 'f-tb'),
    R(18, 104, 76, 44, 'f-h', 10), T(56, 131, 'A', 'f-tb'), R(246, 104, 76, 44, 'f-c', 10), T(284, 131, 'B', 'f-tb'),
    A(76, 98, 136, 54, 'f-k', 8, True), A(264, 98, 204, 54, 'f-k', 8, True),
    f'<path class="f-d" d="M100 126H240"/>', T(62, 68, 'in equilibrium', 'f-ts'), T(278, 68, 'in equilibrium', 'f-ts'), T(170, 118, 'so A and B are in', 'f-ts'), T(170, 144, 'equilibrium too', 'f-ts'),
    alt='Zeroth law: A is in equilibrium with thermometer C and B is in equilibrium with C, so A and B are in equilibrium with each other')


def lever():
    X = lambda t: 40 + t * 2.6  # T from 0 to 100
    t1, t2, tf = 20, 80, 35
    s = A(20, 128, 330, 128, 'f-k1', 7) + T(330, 146, 'temperature', 'f-ts', 'end')
    s += L(X(t1) - 14, 72, X(t2) + 14, 72, 'f-k')
    s += P([(X(tf), 74), (X(tf) - 11, 100), (X(tf) + 11, 100)], 'f-fo', True) + D(f'M{n(X(tf))} 100V128', 'f-d')
    s += R(X(t1) - 24, 26, 48, 44, 'f-fc', 5) + T(X(t1), 53, 'C1'.replace('1', '_1_'), 'f-tw')
    s += R(X(t2) - 13, 48, 26, 22, 'f-fh', 4) + T(X(t2) + 0, 64, 'C_2_', 'f-tw')
    for t, l, c in ((t1, '*T*_1_', 'f-tc'), (t2, '*T*_2_', 'f-th'), (tf, '*T*_f_', 'f-to')):
        s += L(X(t), 124, X(t), 132, 'f-k1') + T(X(t), 146, l, c)
    s += T(170, 16, '*T*_f_ is the balance point: nearer the bigger *C*', 'f-ts')
    return s


fig('lever', 152, lever(), alt='A seesaw on a temperature axis: a large heat capacity C1 at T1 and a small one C2 at T2 balance at the final temperature, which lies nearer the larger heat capacity')


# ───────────── d: states ─────────────
fig('system', 160,
    f'<rect class="f-d" x="10" y="10" width="320" height="140" rx="14"/>', T(24, 30, 'surroundings', 'f-ts', 'start'),
    R(116, 42, 108, 76, 'f-k', 8), T(170, 76, 'system', 'f-tb'), T(170, 95, '*p*, *V*, *T*, *U*', 'f-ts'),
    A(46, 80, 112, 80, 'f-o', 9), T(76, 70, 'heat', 'f-to'), A(294, 80, 228, 80, 'f-h', 9), T(264, 70, 'work', 'f-th'),
    alt='The system inside a boundary, with the surroundings outside exchanging heat and work with it')


def hill():
    s = D('M10 150C70 150 92 132 118 96S170 26 206 26S262 90 330 150Z', 'f-s') + D('M10 150C70 150 92 132 118 96S170 26 206 26S262 90 330 150', 'f-m')
    s += C(34, 148, 5, 'f-fc') + C(206, 26, 5, 'f-fh') + T(30, 136, 'state 1', 'f-ts') + T(206, 14, 'state 2', 'f-ts')
    s += D('M34 148C90 140 112 116 130 88S176 36 206 26', 'f-c') + D('M34 148H180C214 148 210 122 176 122S146 98 178 94S226 84 198 68S186 40 206 26', 'f-h')
    s += A(322, 148, 322, 28, 'f-k1', 7, True) + L(212, 26, 326, 26, 'f-d') + T(316, 84, 'same', 'f-t', 'end') + T(316, 100, 'Δ*U*', 'f-t', 'end') + T(82, 96, 'route 1', 'f-tc') + T(222, 140, 'route 2', 'f-th', 'start')
    return s


fig('hill', 158, hill(), alt='Two routes up a hill from state 1 to state 2. The height gained is the same for both routes, like the change in internal energy; the length walked is not, like heat and work')


def paths(labels=True):
    X = lambda x: 60 + x * 130; Y = lambda y: 150 - y * 124
    s = axes(60, 150, 176, 146, '*x*', '*y*')
    s += P([(X(0), Y(0)), (X(1), Y(1)), (X(1), Y(0))], 'f-ac', True)
    s += A(X(0), Y(0), X(1) - 3, Y(1) + 3, 'f-c', 10) + A(X(0), Y(0), X(1) - 2, Y(0), 'f-h', 10) + A(X(1), Y(0), X(1), Y(1) + 6, 'f-h', 10)
    s += C(X(0), Y(0), 4) + C(X(1), Y(1), 4) + T(X(0) - 5, Y(0) + 15, '(0,0)', 'f-ts', 'middle') + T(X(1) + 8, Y(1) + 2, '(1,1)', 'f-ts', 'start') + T(X(1) + 2, Y(0) + 15, '(1,0)', 'f-ts')
    s += T(X(.45) - 6, Y(.5) - 8, '*y* = *x*', 'f-tc', 'end') + T(X(1) + 10, Y(.5), 'corner', 'f-th', 'start') + T(X(1) + 10, Y(.5) + 15, 'path', 'f-th', 'start')
    return s


fig('paths', 172, paths(), alt='The x-y plane with two paths from (0,0) to (1,1): the straight line y = x, and a corner path through (1,0)')


def paths2():
    x1, x2, y1, y2 = 96, 246, 132, 38
    s = axes(56, 156, 250, 146, '*x*', '*y*')
    s += A(x1, y1, x2 - 3, y1, 'f-h', 10) + A(x2, y1, x2, y2 + 6, 'f-h', 10) + A(x1, y1, x1, y2 + 3, 'f-c', 10) + A(x1, y2, x2 - 6, y2, 'f-c', 10)
    s += C(x1, y1, 4) + C(x2, y2, 4) + T(x1 - 6, y1 + 15, '(*x*_1_, *y*_1_)', 'f-ts') + T(x2 + 6, y2 - 9, '(*x*_2_, *y*_2_)', 'f-ts')
    s += T((x1 + x2) / 2, y1 - 8, 'path I', 'f-th') + T((x1 + x2) / 2, y2 + 17, 'path II', 'f-tc')
    return s


fig('paths2', 176, paths2(), alt='Two paths made of straight segments between (x1,y1) and (x2,y2): path I goes along x then y, path II along y then x')

# ───────────── e: first law ─────────────
fig('firstlaw', 156,
    R(112, 30, 116, 92, 'f-k', 10), R(114, 62, 112, 58, 'f-ah'), T(170, 82, '*U*', 'f-tb'), T(170, 102, 'internal energy', 'f-ts'),
    A(30, 58, 106, 58, 'f-o', 10), T(66, 48, 'heat in', 'f-ts'), T(66, 78, '*Q* > 0', 'f-to'),
    A(310, 58, 234, 58, 'f-h', 10), T(274, 48, 'work done on it', 'f-ts'), T(274, 78, '*W* > 0', 'f-th'),
    A(106, 106, 30, 106, 'f-m', 8), T(54, 124, 'heat out: *Q* < 0', 'f-ts'), A(234, 106, 310, 106, 'f-m', 8), T(286, 124, 'work out: *W* < 0', 'f-ts'),
    T(170, 146, 'Δ*U* = *Q* + *W*', 'f-tb'),
    alt='Energy accounting: heat supplied to the system and work done on the system both raise its internal energy')


def piston():
    s = P([(292, 34), (30, 34), (30, 112), (292, 112)], 'f-k') + jig(dots(34, 38, 150, 70, 20, 12), 'f-fc', 3, 9)
    s += T(112, 28, 'gas at pressure *p*', 'f-ts')
    s += '<g><rect class="f-fk" x="200" y="37" width="12" height="72" rx="2"/>' + L(212, 73, 262, 73, 'f-k') + '<animateTransform attributeName="transform" type="translate" values="0 0;-9 0;0 0" dur="4s" repeatCount="indefinite"/></g>'
    s += A(326, 73, 270, 73, 'f-h', 10) + T(312, 62, '*F*', 'f-th')
    s += L(206, 118, 206, 130, 'f-k1') + L(180, 118, 180, 130, 'f-k1') + A(206, 126, 180, 126, 'f-k1', 6) + T(193, 146, 'd*x*', 'f-t') + D('M180 40V106', 'f-d') + T(236, 100, 'area *A*', 'f-ts')
    return s


fig('piston', 152, piston(), alt='A gas at pressure p in a cylinder. A force F pushes a piston of area A inwards by a small distance dx')


def paddle():
    s = P([(112, 66), (112, 146), (228, 146), (228, 66)], 'f-k') + P([(106, 60), (106, 152), (234, 152), (234, 60)], 'f-m') + R(114, 80, 112, 64, 'f-ac')
    s += L(170, 26, 170, 134, 'f-k') + R(158, 26, 24, 14, 'f-fo', 3)
    blades = ''.join(R(170 + dx, y, w, 12, 'f-fk', 1) for y in (92, 112) for dx, w in ((-30, 28), (2, 28)))
    s += f'<g transform="translate(170 0)"><g>{blades.replace("x=", "x=")}<animateTransform attributeName="transform" type="scale" values="1 1;.1 1;1 1" dur="1.4s" repeatCount="indefinite"/></g></g>'.replace(blades, ''.join(R(dx, y, w, 12, 'f-fk', 1) for y in (92, 112) for dx, w in ((-30, 28), (2, 28))))
    for sx in (-1, 1):
        px = 170 + sx * 118
        s += L(170 + sx * 12, 33, px, 33, 'f-k1') + C(px, 40, 7, 'f-s') + f'<circle class="f-k1" cx="{px}" cy="40" r="7"/>'
        s += f'<g><path class="f-k1" d="M{px+sx*7} 40V84"/>' + R(px + sx * 7 - 11, 84, 22, 24, 'f-fh', 3) + '<animateTransform attributeName="transform" type="translate" values="0 0;0 26;0 0" keyTimes="0;.9;1" dur="5s" repeatCount="indefinite"/></g>'
    s += A(22, 86, 22, 140, 'f-h', 8) + T(14, 118, '*h*', 'f-th') + T(302, 152, 'weights', 'f-ts') + T(302, 166, 'fall', 'f-ts')
    s += L(206, 50, 206, 122, 'f-h') + C(206, 125, 5, 'f-fh') + T(213, 54, '*T* rises', 'f-th', 'start') + T(170, 168, 'insulated water', 'f-ts')
    return s


fig('paddle', 174, paddle(), alt='Falling weights turn a paddle wheel in an insulated container of water while a thermometer shows the temperature rising')


def timeline():
    s = A(14, 62, 330, 62, 'f-k', 9)
    for x, yr, nm, a, b, c, tc in ((46, '1780s', 'Lavoisier', 'caloric:', 'heat is a fluid', 'f-fm', 'f-t'), (128, '1798', 'Rumford', 'friction heat', 'never runs out', 'f-fo', 'f-to'), (212, '1842', 'Mayer', 'heat and work', 'equivalent', 'f-fc', 'f-tc'), (292, '1840s', 'Joule', 'paddle wheel:', '4.2 J per cal', 'f-fh', 'f-th')):
        s += C(x, 62, 7, c) + T(x, 44, yr, 'f-ts') + T(x, 26, nm, tc) + T(x, 86, a, 'f-ts') + T(x, 101, b, 'f-ts')
    return s + T(170, 128, 'd*U* = đ*Q* + đ*W*', 'f-tb')


fig('timeline', 136, timeline(), alt='Timeline: Lavoisier and caloric in the 1780s, Rumford in 1798, Mayer in 1842, Joule in the 1840s, leading to the first law')


# ───────────── f: heat capacities ─────────────
def realgas():
    s = ''
    for i, nm in enumerate(('ideal gas', 'real gas')):
        x = 10 + i * 172
        s += R(x, 26, 148, 86, 'f-k', 5) + T(x + 74, 16, nm, 'f-tb')
        p = dots(x + 4, 30, 140, 78, 9, 21 + i, gap=30)
        if i:
            for a in range(len(p)):
                for b in sorted(range(len(p)), key=lambda q: (p[a][0] - p[q][0]) ** 2 + (p[a][1] - p[q][1]) ** 2)[1:3]:
                    s += L(*p[a], *p[b], 'f-h1')
        s += ''.join(C(px, py, 5, 'f-fc') for px, py in p)
        s += T(x + 74, 130, 'no forces: *U* depends' if i == 0 else 'attraction: spreading', 'f-ts') + T(x + 74, 146, 'on *T* only' if i == 0 else 'them apart costs energy', 'f-ts')
    return s


fig('realgas', 152, realgas(), alt='In an ideal gas there are no forces, so U depends only on T. In a real gas the molecules attract, so U also depends on V')


def ladder():
    s = ''
    for r, (k, extra, nm) in enumerate(((3, 0, '*C*_V_ = ³⁄₂*R*'), (3, 2, '*C*_p_ = ⁵⁄₂*R*'))):
        y = 22 + r * 50
        for j in range(k + extra):
            s += R(14 + j * 38, y, 34, 32, 'f-fc' if j < k else 'f-fh', 5) + T(31 + j * 38, y + 21, '½*R*', 'f-tw')
        s += T(222 if extra else 146, y + 21, nm, 'f-t', 'start')
    s += T(70, 14, 'raises *U*', 'f-tc') + T(168, 122, 'extra *R*: work', 'f-th') + T(14, 146, 'γ = 5 blocks ÷ 3 blocks = 5/3 ≈ 1.67', 'f-tb', 'start')
    return s


fig('ladder', 154, ladder(), alt='Monatomic ideal gas: C_V is three blocks of half R, C_p is five blocks, so gamma is five thirds')


# ───────────── g: processes ─────────────
def quasi():
    s = ''
    for i, (nm, sub) in enumerate((('slow', 'uniform: can be reversed'), ('fast', 'squeezed at the piston'))):
        x = 10 + i * 172
        s += P([(x + 146, 26), (x, 26), (x, 96), (x + 146, 96)], 'f-k') + T(x + 74, 16, nm, 'f-tb')
        s += R(x + 112, 28, 9, 66, 'f-fk', 2) + (A(x + 146, 61, x + 124, 61, 'f-c', 8) if i == 0 else A(x + 158, 61, x + 124, 61, 'f-h', 11))
        if i == 0:
            s += ''.join(C(x + 14 + c * 19, 38 + r * 16, 3.2, 'f-fc') for r in range(4) for c in range(5))
        else:
            for c, m in enumerate((2, 2, 3, 5, 7)):
                s += ''.join(C(x + 16 + [0, 24, 46, 66, 84][c] + (r % 2) * 4, 34 + (r + .5) * 56 / m, 3.2, 'f-fh') for r in range(m))
            for q in (70, 60, 50):
                s += D(f'M{x+q} 34q6 27 0 54', 'f-m')
        s += T(x + 74, 116, sub, 'f-ts')
    return s


fig('quasi', 122, quasi(), alt='Slow compression keeps the gas uniform and can be reversed. Fast compression squeezes the gas near the piston and cannot')
fig('three', 162,
    '<circle class="f-ac" cx="84" cy="70" r="66"/><circle class="f-ah" cx="170" cy="70" r="66"/><circle class="f-c" cx="84" cy="70" r="66"/><circle class="f-h" cx="170" cy="70" r="66"/>',
    T(62, 66, 'adiathermal', 'f-tc'), T(62, 83, '*Q* = 0', 'f-ts'), T(194, 66, 'reversible', 'f-th'), T(192, 83, 'slow, no', 'f-ts'), T(192, 97, 'friction', 'f-ts'),
    A(127, 154, 127, 92, 'f-k1', 7), T(134, 156, 'adiabatic = both', 'f-tb', 'start'),
    R(250, 34, 84, 62, 'f-p', 8), T(292, 60, 'isothermal', 'f-t'), T(292, 79, 'Δ*T* = 0', 'f-ts'),
    alt='Adiabatic is the overlap of adiathermal (no heat flow) and reversible. Isothermal means constant temperature')

VX = lambda v: 44 + (v - .4) * 92          # V axis from 0.4 to 3.4
PY = lambda p: 158 - p * 52                # p axis


def pv(h=172):
    return axes(44, 158, 288, 148, '*V*', '*p*')


def isotherm(lab):
    f = lambda v: 1.9 / v
    area = [(VX(1), 158)] + curve(f, 1, 2.4, VX, PY) + [(VX(2.4), 158)]
    s = P(area, 'f-ac', True) + pv() + P(curve(f, .72, 3.3, VX, PY), 'f-c') + L(VX(1), PY(f(1)), VX(1), 158, 'f-k1') + L(VX(2.4), PY(f(2.4)), VX(2.4), 158, 'f-k1')
    s += C(VX(1), PY(f(1)), 4.5) + C(VX(2.4), PY(f(2.4)), 4.5) + T(VX(1), 173, '*V*_1_', 'f-t') + T(VX(2.4), 173, '*V*_2_', 'f-t')
    if lab: s += T(VX(1.2), 44, 'isotherm: *p* = *RT*/*V*', 'f-tc', 'start') + T(VX(1.62), 134, 'area = *W* = *Q*', 'f-t')
    else: s += T(VX(1.62), 134, 'area = ?', 'f-tb')
    return s


fig('isotherm', 178, isotherm(True), alt='An isotherm on a p-V diagram. The shaded area between V1 and V2 is the work done by the gas, equal to the heat absorbed')
fig('areaq', 178, isotherm(False), alt='A curve on a p-V diagram with the area under it between V1 and V2 shaded')

G = 5 / 3


def adiabats():
    s = pv()
    for c, lab in ((1.05, ''), (1.75, ''), (2.55, '')):
        a = max(.44, c / 2.75); s += P(curve(lambda v, c=c: c / v, a, 3.3, VX, PY), 'f-c')
    for k in (1.0, 2.25):
        lo = max(.5, (k / 2.75) ** (1 / G)); hi = min(3.3, (k / .16) ** (1 / G)); s += P(curve(lambda v, k=k: k / v ** G, lo, hi, VX, PY), 'f-h')
    s += T(VX(3.3) + 2, 95, 'isotherms', 'f-tc', 'end') + T(VX(1.36), 24, 'adiabats: steeper', 'f-th', 'start')
    return s


fig('adiabats', 176, adiabats(), alt='Isotherms and adiabats on a p-V diagram. The adiabats cut across the isotherms and fall more steeply')


def slopes(q):
    v0, p0 = 1.35, 1.45
    iso = lambda v: p0 * v0 / v; ad = lambda v: p0 * (v0 / v) ** G
    s = pv() + P(curve(iso, .75, 3.2, VX, PY), 'f-k' if q else 'f-c') + P(curve(ad, .93, 3.0, VX, PY), 'f-k' if q else 'f-h') + C(VX(v0), PY(p0), 5)
    if q:
        s += T(VX(3.2) + 2, PY(iso(3.2)) - 9, 'A', 'f-tb') + T(VX(2.72), PY(ad(2.72)) + 19, 'B', 'f-tb')
    else:
        s += T(VX(3.25), PY(iso(3.2)) - 10, 'isotherm', 'f-tc', 'end') + T(VX(2.05), PY(ad(2.05)) + 26, 'adiabat', 'f-th', 'end')
        s += T(VX(1.62), 36, 'slope −*p*/*V*', 'f-tc', 'start') + T(VX(1.62), 54, 'slope −γ*p*/*V*', 'f-th', 'start')
    return s


fig('slopes', 176, slopes(False), alt='An isotherm and an adiabat through the same point. The adiabat is steeper by the factor gamma')
fig('whichad', 176, slopes(True), alt='Two curves A and B through the same point on a p-V diagram. B falls more steeply')


def compare():
    v1, p1, v2 = 1, 2.4, 2
    iso = lambda v: p1 * v1 / v; ad = lambda v: p1 * (v1 / v) ** G
    s = P([(VX(v1), 158)] + curve(ad, v1, v2, VX, PY) + [(VX(v2), 158)], 'f-ah', True) + P(curve(iso, v1, v2, VX, PY) + curve(ad, v2, v1, VX, PY), 'f-ac', True) + pv()
    s += P(curve(iso, v1, v2, VX, PY), 'f-c') + P(curve(ad, v1, v2, VX, PY), 'f-h') + L(VX(v1), PY(p1), VX(v1), 158, 'f-k1') + L(VX(v2), PY(iso(v2)), VX(v2), 158, 'f-k1')
    s += C(VX(v1), PY(p1), 4.5) + C(VX(v2), PY(iso(v2)), 4, 'f-fc') + C(VX(v2), PY(ad(v2)), 4, 'f-fh') + T(VX(v1), 173, '*V*_1_', 'f-t') + T(VX(v2), 173, '*V*_2_ = 2*V*_1_', 'f-t')
    s += T(VX(v2) + 9, PY(iso(v2)) + 3, 'isothermal: *T* stays', 'f-tc', 'start') + T(VX(v2) + 9, PY(ad(v2)) + 6, 'adiabatic: *T* falls', 'f-th', 'start') + T(VX(1.42), 32, 'isothermal does more work', 'f-t', 'start')
    return s


fig('compare', 180, compare(), alt='From the same start to twice the volume, the isotherm lies above the adiabat, so the isothermal expansion does more work')

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'figs'), exist_ok=True)
    for k, v in F.items():
        s = v['s'].replace('<svg ', f'<svg xmlns="http://www.w3.org/2000/svg" width="340" height="{v["h"]}" ', 1).replace('>', f'><style>{KIT}</style>', 1)
        open(os.path.join(HERE, 'figs', k + '.svg'), 'w', encoding='utf-8').write(s)
    json.dump({k: v['s'] for k, v in F.items()}, open(os.path.join(HERE, 'figs', 'figures.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(len(F), 'figures,', sum(len(v['s']) for v in F.values()) // 1024, 'KB')
