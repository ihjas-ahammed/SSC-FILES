"""Exact line figures (TikZ/pgfplots) for Week 1, Day 2 (Semester IV).

These are the figures a student may need to redraw in an exam: slopes (Griffiths Fig. 1.17),
contour maps with gradient arrows, the vector functions of Figs 1.18 and 1.19, the two-body
geometry (Kleppner Fig. 9.1), polar unit vectors, the light clocks of Krane Figs 2.8-2.10,
contracted shapes (Fig. 2.11), the tilted rod and the Lorentz factor.
A name listed in SCHEMATICS replaces an image panel. Contours and arrows are computed here.
"""
import math

COLOURS = (r"\definecolor{teal}{HTML}{0E5F63}\definecolor{rasp}{HTML}{B8336A}"
           r"\definecolor{saff}{HTML}{D99A16}\definecolor{slate}{HTML}{3E4A56}")


def _f(v):
    return f"{v:.3f}"


def _arrow(x, y, dx, dy, colour="rasp", width="thick"):
    return rf"\draw[->,{colour},{width}] ({_f(x)},{_f(y)})--({_f(x + dx)},{_f(y + dy)});"


SLOPES = r"""
\begin{tikzpicture}[>=stealth,thick]
\begin{scope}
\draw[->,slate,thin] (0,0)--(3.4,0) node[below]{$x$}; \draw[->,slate,thin] (0,0)--(0,2.2) node[left]{$f$};
\draw[teal,very thick] plot[domain=0:3.2,samples=40] (\x,{0.8+0.18*\x});
\node[font=\small,slate] at (1.6,-0.55) {(a) slowly varying};
\end{scope}
\begin{scope}[xshift=4.6cm]
\draw[->,slate,thin] (0,0)--(3.4,0) node[below]{$x$}; \draw[->,slate,thin] (0,0)--(0,2.2) node[left]{$f$};
\draw[rasp,very thick] plot[domain=0:3.2,samples=40] (\x,{0.15+0.19*\x*\x});
\draw[saff,thin] (2.0,0.91)--(3.0,2.43); \fill[saff] (2.5,1.34) circle (1.6pt);
\node[font=\small,slate] at (1.6,-0.55) {(b) rapidly varying};
\end{scope}
\end{tikzpicture}"""


def _contours():
    out = [r"\begin{tikzpicture}[>=stealth,scale=0.95]"]
    rings = [(0.45 * k, -0.16 * k) for k in range(1, 6)]  # radius, centre shift: crowded on the right
    for radius, shift in rings:
        out.append(rf"\draw[teal!70,thick] ({_f(shift)},0) circle ({_f(radius)});")
    out.append(r"\fill[saff] (0,0) circle (2pt) node[above=2pt,fill=white,inner sep=1pt,font=\small]{top};")
    for angle in (0, 60, 120, 180, 240, 300):
        radius, shift = rings[3]
        x = shift + radius * math.cos(math.radians(angle))
        y = radius * math.sin(math.radians(angle))
        r_in, s_in = rings[2]
        # spacing to the next ring inward along this direction sets the arrow length (steeper = longer)
        gap = math.hypot(x - s_in, y) - r_in
        length = 0.24 / max(gap, 0.05)
        ux, uy = (shift - x) / radius, (0 - y) / radius
        out.append(_arrow(x, y, ux * length, uy * length, "rasp", "very thick"))
    out.append(r"\node[font=\small,slate,align=center] at (-0.4,-2.75) {contours crowded on the right: steeper there};")
    out.append(r"\end{tikzpicture}")
    return "".join(out)


def _hillex():
    """Contours of h = 5(xy - x^2 - y^2 + 6x + 3y + 10): ellipses about (5,4), axes along the diagonals."""
    s = 0.42
    out = [r"\begin{tikzpicture}[>=stealth,x=" + f"{s}cm,y={s}cm" + "]"]
    out.append(r"\draw[step=1,slate!15,thin] (-1,-1) grid (10,9);")
    out.append(r"\draw[->,slate] (-1,0)--(10.4,0) node[right,font=\small]{$x$ (mi, east)};")
    out.append(r"\draw[->,slate] (0,-1)--(0,9.4) node[above,font=\small]{$y$ (mi, north)};")
    for t in range(0, 10, 2):
        out.append(rf"\node[below,font=\scriptsize,slate] at ({t},0) {{{t}}};")
    for t in range(2, 10, 2):
        out.append(rf"\node[left,font=\scriptsize,slate] at (0,{t}) {{{t}}};")
    out.append(r"\begin{scope}\clip (-1,-1) rectangle (10,9);")
    for q, label in ((1, "150"), (4, "135"), (9, "110"), (16, "75")):
        a, b = math.sqrt(2 * q), math.sqrt(2 * q / 3)
        pts = []
        for i in range(73):
            t = 2 * math.pi * i / 72
            p, qq = a * math.cos(t), b * math.sin(t)
            pts.append((5 + (p - qq) / math.sqrt(2), 4 + (p + qq) / math.sqrt(2)))
        out.append(r"\draw[teal,thick] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in pts) + ";")
        lx, ly = 5 - a / math.sqrt(2), 4 - a / math.sqrt(2)
        out.append(rf"\node[fill=white,inner sep=0.5pt,font=\scriptsize,text=rasp] at ({_f(lx)},{_f(ly)}) {{{label}}};")
    out.append(r"\end{scope}")
    out.append(r"\fill[slate] (0,0) circle (3pt) node[left=2pt,font=\scriptsize]{village};")
    out.append(r"\node[font=\scriptsize,slate,anchor=west] at (6.0,8.4) {heights in ft};")
    out.append(r"\end{tikzpicture}")
    return "".join(out)


RADIAL = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.0]
\fill[teal!8] (0,0) circle (1.55); \draw[teal,thick] (0,0) circle (1.55);
\draw[teal!60,thin,dashed] (-1.55,0) arc (180:360:1.55 and 0.45);
\draw[teal!60,thin] (-1.55,0) arc (180:0:1.55 and 0.45);
\fill[slate] (0,0) circle (1.6pt) node[below left]{O};
\foreach \a in {20,90,160,235,305} {\draw[->,rasp,thick] (\a:1.55)--(\a:2.25);}
\draw[->,slate] (0,0)--(53:1.55); \fill[saff] (53:1.55) circle (2.4pt);
\node[saff!70!black,font=\small] at (53:1.85) {P};
\node[slate,font=\small] at (40:0.75) {$\mathbf r$};
\node[rasp,font=\small] at (2.55,0.95) {$\nabla f$};
\node[teal,font=\small] at (-1.05,-1.75) {$r=$ const};
\end{tikzpicture}"""


def _field_panel(kind):
    out = []
    pts = [(x * 0.55, y * 0.55) for x in range(-2, 3) for y in range(-2, 3)]
    for x, y in pts:
        if kind == "a":
            dx, dy = 0.42 * x, 0.42 * y
        elif kind == "b":
            dx, dy = 0, 0.42
        elif kind == "c":
            dx, dy = 0, 0.38 * y
        elif kind == "swirl":
            dx, dy = -0.42 * y, 0.42 * x
        elif kind == "shear":
            dx, dy = 0, 0.42 * x
        if abs(dx) + abs(dy) < 1e-6:
            out.append(rf"\fill[slate] ({_f(x)},{_f(y)}) circle (0.9pt);")
            continue
        out.append(_arrow(x - dx / 2, y - dy / 2, dx, dy, "teal", "thick"))
    return "".join(out)


def _fields(kinds, captions, vertical):
    out = [r"\begin{tikzpicture}[>=stealth]"]
    for i, (kind, caption) in enumerate(zip(kinds, captions)):
        out.append(rf"\begin{{scope}}[xshift={i * 3.6}cm]")
        out.append(r"\draw[->,slate!60,thin] (-1.5,0)--(1.55,0) node[right,font=\scriptsize]{" + ("$x$" if not vertical else "$x$") + "};")
        out.append(r"\draw[->,slate!60,thin] (0,-1.5)--(0,1.55) node[above,font=\scriptsize]{" + ("$z$" if vertical else "$y$") + "};")
        out.append(_field_panel(kind))
        out.append(rf"\node[font=\small,slate] at (0,-1.95) {{{caption}}};")
        out.append(r"\end{scope}")
    out.append(r"\end{tikzpicture}")
    return "".join(out)


def _quiver():
    out = [r"\begin{tikzpicture}[>=stealth,scale=1.25]"]
    out.append(r"\draw[->,slate!60,thin] (-1.45,0)--(1.5,0) node[right,font=\scriptsize]{$x$};")
    out.append(r"\draw[->,slate!60,thin] (0,-1.45)--(0,1.5) node[above,font=\scriptsize]{$y$};")
    for i in range(-2, 3):
        for j in range(-2, 3):
            x, y = i * 0.5, j * 0.5
            vx, vy = 3 * x * x, -2 * x * y
            size = math.hypot(vx, vy)
            if size < 1e-9:
                out.append(rf"\fill[slate] ({_f(x)},{_f(y)}) circle (0.9pt);")
                continue
            scale = 0.13 * min(size, 3) / size
            out.append(_arrow(x - vx * scale / 2, y - vy * scale / 2, vx * scale, vy * scale, "teal", "thick"))
    out.append(r"\node[font=\scriptsize,slate] at (0,-1.75) {slice $z=0$; arrow length grows with $|\mathbf v|$};")
    out.append(r"\end{tikzpicture}")
    return "".join(out)


TWOBODY = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.1]
\coordinate (O) at (0,0); \coordinate (B) at (1.2,2.3); \coordinate (A) at (4.4,1.1);
\coordinate (C) at ($(B)!0.25!(A)$);
\fill[slate] (O) circle (1.5pt) node[below left]{O};
\fill[teal] (B) circle (5pt); \node[teal,above left] at (B) {$m_2$};
\fill[saff] (A) circle (3pt); \node[saff!70!black,right=2pt] at (A) {$m_1$};
\draw[->,slate] (O)--node[left]{$\mathbf r_2$}(B);
\draw[->,slate] (O)--node[below right]{$\mathbf r_1$}(A);
\draw[->,rasp,very thick] (B)--node[above right,pos=.68]{$\mathbf r=\mathbf r_1-\mathbf r_2$}(A);
\draw[->,teal!70,dashed] (O)--node[pos=.72,below,font=\small]{$\mathbf R$}(C);
\fill[white] (C) circle (2.6pt); \draw[slate,thick] (C) circle (2.6pt); \node[slate,below=3pt,font=\small] at (C) {C};
\end{tikzpicture}"""

CMORBITS = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.0]
\coordinate (C) at (0,0);
\draw[teal!60,thin] (C) circle (0.6); \draw[saff,thin] (C) circle (1.8);
\fill[white] (C) circle (2.4pt); \draw[slate] (C) circle (2.4pt); \node[slate,font=\small] at (0.05,-0.32) {C};
\fill[teal] (150:0.6) circle (5pt); \node[teal] at (150:1.05) {$m_1$};
\fill[saff] (-30:1.8) circle (3pt); \node[saff!70!black] at (-30:2.25) {$m_2$};
\draw[->,rasp] (-30:1.8)--(150:0.6) node[pos=.35,above right,font=\small]{$\mathbf r$};
\node[font=\small,slate,align=left,anchor=west] at (2.3,0.5) {heavier body:\\ smaller circle};
\end{tikzpicture}"""

POLAR = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.1]
\draw[->,slate!70,thin] (-0.3,0)--(3.6,0) node[right]{$x$}; \draw[->,slate!70,thin] (0,-0.3)--(0,2.9) node[above]{$y$};
\coordinate (P) at (35:2.6);
\draw[slate] (0,0)--node[above left,pos=.55]{$r$}(P); \fill[rasp] (P) circle (2.4pt) node[below right]{P};
\draw[thin] (0.7,0) arc (0:35:0.7); \node at (17:0.95) {$\theta$};
\draw[->,teal,very thick] (P)--++(35:0.9) node[right]{$\hat{\mathbf r}$};
\draw[->,saff!85!black,very thick] (P)--++(125:0.9) node[above]{$\hat{\boldsymbol\theta}$};
\draw[slate!50,thin,dashed] (2.6,0) arc (0:70:2.6);
\end{tikzpicture}"""

TWOR = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.0]
\fill[slate] (0,0) circle (2.5pt) node[below,font=\small]{centre};
\draw[teal!50,thin,dashed] (0,0) circle (1.0); \draw[teal!50,thin,dashed] (0,0) circle (2.0);
\draw[slate] (0,0)--(40:2.0); \fill[rasp] (40:2.0) circle (2.6pt);
\node[font=\small,anchor=west] at (40:2.15) {$r=2.0$ m, $\dot\theta=3.0$ rad/s};
\draw[slate] (0,0)--(150:1.0); \fill[rasp] (150:1.0) circle (2.6pt);
\node[font=\small,anchor=east] at (150:1.15) {$r=1.0$ m, $\dot\theta=\;?$};
\end{tikzpicture}"""

LIGHTCLOCK = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.0]
\draw[slate,line width=2pt] (-0.6,2.6)--(0.6,2.6); \node[right] at (0.6,2.6) {M (mirror)};
\fill[saff] (0,0) circle (3pt); \node[right] at (0.15,-0.05) {S (source and detector)};
\draw[->,saff!85!black] (-0.12,0.15)--(-0.12,2.5); \draw[->,saff!85!black] (0.12,2.5)--(0.12,0.15);
\draw[<->,slate,thin] (-0.85,0)--node[left]{$L_0$}(-0.85,2.6);
\end{tikzpicture}"""


def _zigzag(numbers=False):
    l0 = "$L_0=0.30$ m" if numbers else "$L_0$"
    u = "$u=0.60c$" if numbers else "$u$"
    return (r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.0]
\foreach \x/\n in {0/A,2.2/B,4.4/C} {\draw[slate,line width=2pt] (\x-0.4,2.4)--(\x+0.4,2.4); \fill[saff] (\x,0) circle (2.6pt); \node[below] at (\x,-0.1) {\n};}
\draw[->,saff!85!black] (0,0)--node[left,pos=.55]{$L$}(2.2,2.35);
\draw[->,saff!85!black] (2.2,2.35)--node[right,pos=.45]{$L$}(4.4,0);
\draw[dashed,slate,thin] (2.2,0)--node[fill=white,inner sep=1pt,pos=.3]{""" + l0 + r"""}(2.2,2.4);
\draw[<->,teal] (0,-0.75)--node[below]{$u\,\Delta t$}(4.4,-0.75);
\draw[->,teal] (5.0,1.2)--(5.9,1.2) node[right]{""" + u + r"""};
\end{tikzpicture}""")


SIDECLOCK = r"""
\begin{tikzpicture}[>=stealth,thick,scale=0.95]
\tikzset{clock/.style={slate,thick}}
\begin{scope}
\draw[clock] (0,0)--(3,0); \fill[saff] (0,0) circle (2.5pt); \draw[slate,line width=2pt] (3,-0.3)--(3,0.3);
\node[left] at (-0.2,0) {A}; \node[above,font=\small] at (1.5,0.05) {$L$};
\end{scope}
\begin{scope}[yshift=-1.3cm]
\draw[clock] (1.2,0)--(4.2,0); \draw[slate,line width=2pt] (4.2,-0.3)--(4.2,0.3);
\draw[->,saff!85!black] (0,-0.12)--(4.1,-0.12); \node[below,font=\small] at (2.1,-0.15) {$L+u\,\Delta t_1$};
\node[left] at (-0.2,0) {B};
\end{scope}
\begin{scope}[yshift=-2.9cm]
\draw[clock] (2.0,0)--(5.0,0); \fill[saff] (2.0,0) circle (2.5pt); \draw[slate,line width=2pt] (5.0,-0.3)--(5.0,0.3);
\draw[->,saff!85!black] (4.2,-0.12)--(2.1,-0.12); \node[below,font=\small] at (3.15,-0.15) {$L-u\,\Delta t_2$};
\draw[slate!40,thin,dashed] (4.2,-0.4)--(4.2,0.35);
\node[left] at (-0.2,0) {C};
\end{scope}
\draw[->,teal] (5.6,-1.2)--(6.5,-1.2) node[right]{$u$};
\end{tikzpicture}"""

SHAPES = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.0]
\draw[teal,fill=teal!12] (0,0) rectangle (1.4,1.4); \node[font=\small,slate] at (0.7,-0.35) {at rest};
\draw[teal,fill=teal!12] (2.3,0) rectangle (2.3+0.84,1.4); \node[font=\small,slate] at (2.72,-0.35) {moving};
\draw[rasp,fill=rasp!12] (4.7,0.7) circle (0.7); \node[font=\small,slate] at (4.7,-0.35) {at rest};
\draw[rasp,fill=rasp!12] (6.6,0.7) ellipse (0.42 and 0.7); \node[font=\small,slate] at (6.6,-0.35) {moving};
\draw[->,teal] (7.4,0.7)--(8.2,0.7) node[right]{$u$};
\draw[<->,slate,thin] (-0.25,0)--node[left,font=\small]{$h$}(-0.25,1.4);
\draw[<->,slate,thin] (2.05,0)--node[left,font=\small]{$h$}(2.05,1.4);
\end{tikzpicture}"""


def _rod(numbers=False):
    if numbers:
        rest = r"\node[font=\small,slate] at (1.1,-0.95) {rest frame: $L_0=2.0$ m, $\theta_0=30^\circ$};"
        ang, length, k = 30, 2.4, 0.8
        moving = r"\node[font=\small,slate] at (1.1,-0.95) {moving at $0.60c$ along $x$};"
    else:
        rest = r"\node[font=\small,slate] at (1.1,-0.95) {rest frame};"
        ang, length, k = 50, 2.2, 0.55
        moving = r"\node[font=\small,slate] at (1.1,-0.95) {moving at $u$ along $x$};"
    ax, ay = length * math.cos(math.radians(ang)), length * math.sin(math.radians(ang))
    out = [r"\begin{tikzpicture}[>=stealth,thick,scale=1.25]"]
    out.append(r"\draw[->,slate!60,thin] (-0.2,0)--(2.6,0) node[right,font=\small]{$x$};")
    out.append(rf"\draw[teal,line width=2.2pt] (0,0)--({_f(ax)},{_f(ay)});")
    out.append(r"\draw[thin] (0.55,0) arc (0:" + str(ang) + r":0.55); \node[font=\small] at (" + _f(0.85 * math.cos(math.radians(ang / 2))) + "," + _f(0.85 * math.sin(math.radians(ang / 2))) + r") {$\theta_0$};")
    if not numbers:
        out.append(rf"\draw[dashed,slate,thin] ({_f(ax)},{_f(ay)})--({_f(ax)},0);")
        out.append(rf"\node[below,font=\small] at ({_f(ax / 2 + 0.25)},-0.02) {{$L_0\cos\theta_0$}};")
        out.append(rf"\node[right,font=\small] at ({_f(ax)},{_f(ay / 2)}) {{$L_0\sin\theta_0$}};")
    out.append(rest)
    bx = ax * k
    out.append(r"\begin{scope}[xshift=4.2cm]")
    out.append(r"\draw[->,slate!60,thin] (-0.2,0)--(2.6,0) node[right,font=\small]{$x$};")
    out.append(rf"\draw[rasp,line width=2.2pt] (0,0)--({_f(bx)},{_f(ay)});")
    t = math.degrees(math.atan2(ay, bx))
    out.append(r"\draw[thin] (0.55,0) arc (0:" + _f(t) + r":0.55); \node[font=\small] at (" + _f(0.62 * math.cos(math.radians(t / 2)) + 0.32) + "," + _f(0.62 * math.sin(math.radians(t / 2))) + r") {$\theta$};")
    if not numbers:
        out.append(rf"\draw[dashed,slate,thin] ({_f(bx)},{_f(ay)})--({_f(bx)},0);")
        out.append(rf"\node[right,font=\small] at ({_f(bx)},{_f(ay / 2)}) {{same $L_y$}};")
        out.append(rf"\node[below,font=\small] at ({_f(bx / 2 + 0.25)},-0.02) {{$L_x$}};")
    out.append(r"\draw[->,teal] (2.2,1.3)--(3.0,1.3) node[right]{$u$};")
    out.append(moving)
    out.append(r"\end{scope}\end{tikzpicture}")
    return "".join(out)


GAMMA = r"""
\begin{tikzpicture}
\begin{axis}[width=5.6cm,height=4.6cm,xmin=0,xmax=1,ymin=0,ymax=8,xlabel={$u/c$},ylabel={$\gamma$},
 xtick={0,0.5,1},ytick={1,4,7},axis lines=left,tick label style={font=\scriptsize},label style={font=\small},
 every axis plot/.append style={line width=1.6pt}]
\addplot[teal,domain=0:0.991,samples=120] {1/sqrt(1-x^2)};
\addplot[rasp,dashed,thin] coordinates {(1,0) (1,8)};
\end{axis}
\end{tikzpicture}"""

SCHEMATICS = {
    "t-slopes": SLOPES,
    "t-contours": _contours(),
    "t-hillex": _hillex(),
    "t-radial": RADIAL,
    "t-fields18": _fields(["a", "b", "c"], [r"(a) $\mathbf v_a=\mathbf r$", r"(b) $\mathbf v_b=\hat{\mathbf z}$", r"(c) $\mathbf v_c=z\hat{\mathbf z}$"], True),
    "t-fields19": _fields(["swirl", "shear"], [r"(a) $\mathbf v_a=-3y\hat{\mathbf x}+3x\hat{\mathbf y}$", r"(b) $\mathbf v_b=2x\hat{\mathbf y}$"], False),
    "t-quiver": _quiver(),
    "t-twobody": TWOBODY,
    "t-cmorbits": CMORBITS,
    "t-polar": POLAR,
    "t-twor": TWOR,
    "t-lightclock": LIGHTCLOCK,
    "t-zigzag": _zigzag(),
    "t-zigzag2": _zigzag(True),
    "t-sideclock": SIDECLOCK,
    "t-shapes": SHAPES,
    "t-rod": _rod(),
    "t-rodex": _rod(True),
    "c-gamma": GAMMA,
}


def tikz(name):
    return SCHEMATICS[name]
