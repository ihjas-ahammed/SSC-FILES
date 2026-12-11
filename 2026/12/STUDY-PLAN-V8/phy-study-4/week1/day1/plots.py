"""Exact line figures (TikZ) for Week 1, Day 1 (Semester IV).

These are the figures a student may need to redraw in an exam: vector addition, dot and cross
products, the parallelepiped, the separation vector, the orbit plane, ellipses and equal areas,
frames of reference, the river race and the Michelson interferometer.
A name listed in SCHEMATICS replaces an image panel. Orbit curves are computed here.
"""
import math

COLOURS = (r"\definecolor{cobalt}{HTML}{1F4E9E}\definecolor{coral}{HTML}{D2553A}"
           r"\definecolor{ochre}{HTML}{C08A1E}\definecolor{graphite}{HTML}{3D4148}")


def _pts(points):
    return " -- ".join(f"({x:.3f},{y:.3f})" for x, y in points)


def _proj(x, y, z):
    """Oblique view used by Griffiths: x out of the page (down and left), y right, z up."""
    return (y - 0.55 * x, z - 0.45 * x)


ADD = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.05]
\coordinate (O) at (0,0); \coordinate (A) at (2.4,0.6); \coordinate (B) at (0.8,1.6); \coordinate (S) at (3.2,2.2);
\draw[->,ochre,dashed] (O)--node[left]{$\mathbf B$}(B);
\draw[->,ochre,dashed] (B)--node[above]{$\mathbf A$}(S);
\draw[->,cobalt] (O)--node[below right]{$\mathbf A$}(A);
\draw[->,cobalt] (A)--node[right]{$\mathbf B$}(S);
\draw[->,coral,very thick] (O)--node[pos=.42,above,sloped]{$\mathbf A+\mathbf B$}(S);
\node[font=\small,graphite] at (1.6,-0.7) {addition};
\begin{scope}[xshift=5.2cm,yshift=0.9cm]
\draw[->,cobalt] (0,0)--node[above]{$\mathbf A$}(2.4,0.6);
\draw[->,ochre] (2.4,0.6)--node[right]{$-\mathbf B$}(1.6,-1.0);
\draw[->,coral,very thick] (0,0)--node[below left]{$\mathbf A-\mathbf B$}(1.6,-1.0);
\node[font=\small,graphite] at (1.3,-1.6) {subtraction};
\end{scope}
\end{tikzpicture}"""

DOTCROSS = r"""
\begin{tikzpicture}[>=stealth,thick]
\draw[->,cobalt] (0,0)--(3,0) node[below]{$\mathbf A$};
\draw[->,ochre] (0,0)--(50:2.2) node[above]{$\mathbf B$};
\draw[thin] (0.6,0) arc (0:50:0.6); \node at (25:0.85) {$\theta$};
\draw[dashed,graphite,thin] (50:2.2)--({2.2*cos(50)},0);
\draw[coral,very thick] (0,-0.35)--({2.2*cos(50)},-0.35) node[midway,below]{$B\cos\theta$};
\node[font=\small,graphite] at (1.5,-1.2) {dot product};
\begin{scope}[xshift=5.2cm]
\fill[ochre!22] (0,0)--(3,0)--({3+2.2*cos(50)},{2.2*sin(50)})--(50:2.2)--cycle;
\draw[->,cobalt] (0,0)--(3,0) node[below]{$\mathbf A$};
\draw[->,ochre] (0,0)--(50:2.2) node[left]{$\mathbf B$};
\draw[thin] (0.6,0) arc (0:50:0.6); \node at (25:0.85) {$\theta$};
\draw[dashed,graphite,thin] (50:2.2)--({2.2*cos(50)},0) node[pos=.45,right,font=\small]{$B\sin\theta$};
\node[coral,font=\large] at (2.55,0.85) {$\odot$};
\node[coral,font=\small,align=center] at (3.3,2.25) {$\mathbf A\times\mathbf B$ out of page};
\node[font=\small,graphite] at (1.5,-1.2) {cross product};
\end{scope}
\end{tikzpicture}"""


def _abex():
    origin = _proj(0, 0, 0)
    a, b = _proj(1, 2, 2), _proj(2, 2, 1)
    af, bf = _proj(1, 2, 0), _proj(2, 2, 0)
    s = 1.25
    sc = lambda p: f"({p[0] * s:.3f},{p[1] * s:.3f})"
    return (r"\begin{tikzpicture}[>=stealth,thick]"
            + rf"\draw[->,graphite,thin] {sc(origin)}--{sc(_proj(2.9, 0, 0))} node[below left]{{$x$}};"
            + rf"\draw[->,graphite,thin] {sc(origin)}--{sc(_proj(0, 3, 0))} node[right]{{$y$}};"
            + rf"\draw[->,graphite,thin] {sc(origin)}--{sc(_proj(0, 0, 2.7))} node[above]{{$z$}};"
            + rf"\draw[dashed,graphite!70,thin] {sc(a)}--{sc(af)} {sc(b)}--{sc(bf)};"
            + rf"\fill[graphite!70] {sc(af)} circle (1.2pt) {sc(bf)} circle (1.2pt);"
            + rf"\draw[->,cobalt] {sc(origin)}--{sc(a)} node[above]{{$\mathbf A=(1,2,2)$}};"
            + rf"\draw[->,coral] {sc(origin)}--{sc(b)} node[right]{{$\mathbf B=(2,2,1)$}};"
            + r"\end{tikzpicture}")


PPIPED = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.05]
\coordinate (O) at (0,0); \coordinate (B) at (3,0); \coordinate (C) at (1.3,0.9); \coordinate (A) at (0.9,2.1);
\fill[ochre!20] (O)--(B)--($(B)+(C)$)--(C)--cycle;
\draw[graphite,thin] (A)--($(A)+(B)$)--($(A)+(B)+(C)$)--($(A)+(C)$)--cycle;
\draw[graphite,thin] (B)--($(B)+(A)$) ($(B)+(C)$)--($(B)+(C)+(A)$);
\draw[graphite,thin,dashed] (C)--($(C)+(A)$);
\draw[graphite,thin,dashed] (C)--($(B)+(C)$);
\draw[graphite,thin] (B)--($(B)+(C)$);
\draw[->,cobalt] (O)--node[below]{$\mathbf B$}(B);
\draw[->,cobalt] (O)--node[pos=.75,below right]{$\mathbf C$}(C);
\draw[->,coral] (O)--node[pos=.6,left=2pt]{$\mathbf A$}(A);
\draw[->,ochre!80!black] (O)--(0,1.35) node[above left]{$\hat{\mathbf n}$};
\draw[thin] (0,0.55) arc (90:67:0.55); \node[font=\small] at (0.22,0.78) {$\theta$};
\draw[dashed,coral,thin] (A)--node[pos=.45,right,font=\small]{$h$}(0.9,0.3);
\end{tikzpicture}"""

SEP = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.1]
\coordinate (O) at (0,0); \coordinate (S) at (0.8,2.0); \coordinate (F) at (3.6,1.2);
\fill (O) circle (1.5pt) node[below left]{O};
\fill[ochre!80!black] (S) circle (2.4pt) node[above left]{source point};
\fill[cobalt] (F) circle (2.4pt) node[right]{field point};
\draw[->,graphite] (O)--node[left]{$\mathbf r'$}(S);
\draw[->,graphite] (O)--node[below right]{$\mathbf r$}(F);
\draw[->,coral,very thick] (S)--node[above right]{$\boldsymbol{\mathscr R}=\mathbf r-\mathbf r'$}(F);
\end{tikzpicture}"""

LPLANE = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.05]
\fill[cobalt!8] (-1.6,-0.9)--(3.4,-0.9)--(4.4,1.1)--(-0.6,1.1)--cycle;
\draw[cobalt!40,thin] (-1.6,-0.9)--(3.4,-0.9)--(4.4,1.1)--(-0.6,1.1)--cycle;
\draw[cobalt,thin] (-0.8,0.6) .. controls (0.6,0.9) and (2.6,0.6) .. (3.4,-0.3);
\fill (0,0) circle (1.5pt) node[below left]{O};
\draw[->,graphite] (0,0)--node[below]{$\mathbf r$}(2.1,0.6);
\fill[cobalt] (2.1,0.6) circle (2pt);
\draw[->,ochre!80!black] (2.1,0.6)--node[pos=.9,above]{$\mathbf v$}(3.1,0.2);
\draw[->,coral,very thick] (0,0)--(0,2.0) node[above]{$\mathbf l=\mathbf r\times m\mathbf v$};
\draw[thin,coral] (0,0.3)--(0.27,0.38)--(0.27,0.08);
\node[font=\small,cobalt] at (3.3,0.95) {fixed plane};
\end{tikzpicture}"""

CIRC = r"""
\begin{tikzpicture}[>=stealth,thick,scale=1.05]
\draw[cobalt!60] (0,0) circle (1.6);
\fill[ochre] (0,0) circle (3pt) node[below left]{$M$};
\draw[graphite,thin] (0,0)--node[below,font=\small]{$r_0$}(40:1.6);
\fill[cobalt] (40:1.6) circle (2.4pt) node[right=2pt]{$m$};
\draw[->,coral] (40:1.6)--(40:0.75) node[pos=.75,above left]{$f(r_0)$};
\draw[->,ochre!80!black] (40:1.6)--++(130:1.1) node[above]{$\mathbf v$};
\end{tikzpicture}"""


def _ellipse_points(a, b, n=180, t0=0.0, t1=2 * math.pi):
    return [(a * math.cos(t0 + (t1 - t0) * k / n), b * math.sin(t0 + (t1 - t0) * k / n)) for k in range(n + 1)]


def _ellipse():
    a, b = 3.0, 2.0
    c = math.sqrt(a * a - b * b)
    t = math.radians(115)
    p = (a * math.cos(t), b * math.sin(t))
    return (r"\begin{tikzpicture}[>=stealth,thick,scale=0.95]"
            + rf"\draw[cobalt] {_pts(_ellipse_points(a, b))};"
            + rf"\draw[graphite,thin,dashed] ({-a},0)--({a},0) (0,{-b})--(0,{b});"
            + rf"\draw[<->,coral,thin] (0,-0.25)--node[below,font=\small]{{$a$}}({a},-0.25);"
            + rf"\draw[<->,coral,thin] (-0.25,0)--node[left,font=\small]{{$b$}}(-0.25,{b});"
            + rf"\fill[ochre] ({c:.3f},0) circle (4pt); \node[font=\small,below right] at ({c:.3f},-0.3) {{Sun (F)}};"
            + rf"\fill[graphite] ({-c:.3f},0) circle (1.6pt); \node[font=\small,below] at ({-c:.3f},-0.05) {{F$'$}};"
            + rf"\draw[graphite] ({c:.3f},0)--node[pos=.5,above right,font=\small]{{$r_1$}}({p[0]:.3f},{p[1]:.3f})"
            + rf"--node[pos=.5,left,font=\small]{{$r_2$}}({-c:.3f},0);"
            + rf"\fill[cobalt] ({p[0]:.3f},{p[1]:.3f}) circle (2.2pt) node[above]{{P}};"
            + rf"\node[font=\small,anchor=west] at ({a + 0.2},{b - 0.3}) {{$r_1+r_2=2a$}};"
            + r"\end{tikzpicture}")


def _sweep():
    r, t0, dt = 3.2, 25, 14
    p0 = (r * math.cos(math.radians(t0)), r * math.sin(math.radians(t0)))
    p1 = (r * math.cos(math.radians(t0 + dt)), r * math.sin(math.radians(t0 + dt)))
    return (r"\begin{tikzpicture}[>=stealth,thick]"
            + rf"\fill[ochre!35] (0,0)--({p0[0]:.3f},{p0[1]:.3f}) arc ({t0}:{t0 + dt}:{r})--cycle;"
            + rf"\draw[cobalt] ({r * math.cos(math.radians(5)):.3f},{r * math.sin(math.radians(5)):.3f}) arc (5:62:{r});"
            + r"\fill[ochre] (0,0) circle (4pt) node[below left]{Sun};"
            + rf"\draw[graphite] (0,0)--node[below right,font=\small]{{$r$}}({p0[0]:.3f},{p0[1]:.3f});"
            + rf"\draw[graphite] (0,0)--({p1[0]:.3f},{p1[1]:.3f});"
            + rf"\draw[thin] ({math.cos(math.radians(t0)):.3f},{math.sin(math.radians(t0)):.3f}) arc ({t0}:{t0 + dt}:1);"
            + rf"\node[font=\small] at ({t0 + dt / 2}:1.35) {{$d\theta$}};"
            + rf"\node[font=\small,coral] at ({t0 + dt / 2}:2.35) {{$dA$}};"
            + rf"\fill[cobalt] ({p0[0]:.3f},{p0[1]:.3f}) circle (2pt) node[right]{{P}};"
            + rf"\fill[cobalt] ({p1[0]:.3f},{p1[1]:.3f}) circle (2pt) node[above right]{{P$'$}};"
            + rf"\node[font=\small,anchor=west] at ({t0 + dt / 2}:{r + 0.15}) {{arc $r\,d\theta$}};"
            + r"\end{tikzpicture}")


def _kepler_e(m, e):
    big = m
    for _ in range(60):
        big -= (big - e * math.sin(big) - m) / (1 - e * math.cos(big))
    return big


def _areas():
    a, e = 3.0, 0.6
    b = a * math.sqrt(1 - e * e)
    focus = (a * e, 0.0)

    def sector(m0, m1):
        pts = [focus]
        for k in range(41):
            big = _kepler_e(m0 + (m1 - m0) * k / 40, e)
            pts.append((a * math.cos(big), b * math.sin(big)))
        return _pts(pts) + " -- cycle"

    w = 0.32
    near, far = sector(-w, w), sector(math.pi - w, math.pi + w)
    return (r"\begin{tikzpicture}[>=stealth,thick,scale=0.95]"
            + rf"\fill[coral!30] {near}; \fill[coral!30] {far};"
            + rf"\draw[cobalt] {_pts(_ellipse_points(a, b))};"
            + rf"\fill[ochre] ({focus[0]:.3f},0) circle (4pt) node[below=3pt,font=\small]{{Sun}};"
            + rf"\node[font=\small,align=center] at ({a + 0.85},0) {{fast\\ near}};"
            + rf"\node[font=\small,align=center] at ({-a - 0.85},0) {{slow\\ far}};"
            + rf"\node[font=\small,coral!70!black] at (0.3,{b + 0.35}) {{equal shaded areas, equal times}};"
            + r"\end{tikzpicture}")


EARTH = r"""
\begin{tikzpicture}[>=stealth,thick]
\fill[coral!25] (0,0)--(1.7,0) arc (0:90:1.7)--cycle;
\draw[cobalt] (0,0) circle (1.7);
\fill[ochre] (0,0) circle (4pt) node[below left]{Sun};
\draw[graphite,thin] (0,0)--node[below,font=\small]{$a$}(1.7,0);
\fill[cobalt] (90:1.7) circle (2.4pt) node[above]{Earth};
\node[font=\small,coral!70!black] at (45:0.95) {$\tfrac14$ year};
\end{tikzpicture}"""

FRAMES = r"""
\begin{tikzpicture}[>=stealth,thick]
\draw[->,graphite] (0,0)--(6.4,0) node[right]{$x$};
\draw[->,graphite] (0,0)--(0,2.4) node[above]{$y$};
\node[below left] at (0,0) {O};
\begin{scope}[yshift=-0.05cm]
\draw[->,cobalt] (2.2,0.05)--(2.2,2.2) node[above]{$y'$};
\node[below,cobalt] at (2.2,0) {O$'$};
\end{scope}
\draw[->,cobalt,very thick] (2.4,1.9)--(3.3,1.9) node[right]{$u$};
\fill[coral] (4.9,1.2) circle (2.6pt) node[above right]{P};
\draw[dashed,thin,graphite] (4.9,1.2)--(4.9,0);
\draw[<->,ochre!80!black] (0,-0.55)--node[below]{$ut$}(2.2,-0.55);
\draw[<->,cobalt] (2.2,-0.55)--node[below]{$x'$}(4.9,-0.55);
\draw[<->,coral] (0,-1.25)--node[below]{$x=x'+ut$}(4.9,-1.25);
\end{tikzpicture}"""

CARS = r"""
\begin{tikzpicture}[>=stealth,thick]
\fill[graphite!15] (-0.5,-0.2) rectangle (7.5,1.6);
\draw[white,dashed,line width=1.2pt] (-0.5,0.7)--(7.5,0.7);
\filldraw[fill=coral!70,draw=coral!60!black,rounded corners=2pt] (0.5,1.0) rectangle (1.6,1.4); \node[font=\small] at (1.05,1.2) {A};
\draw[->,coral] (1.7,1.2)--(3.5,1.2) node[right,font=\small]{80 km/h};
\filldraw[fill=cobalt!60,draw=cobalt,rounded corners=2pt] (3.0,0.0) rectangle (4.1,0.4); \node[font=\small,white] at (3.55,0.2) {B};
\draw[->,cobalt] (4.2,0.2)--(5.3,0.2) node[right,font=\small]{50 km/h};
\node[font=\small,graphite] at (3.5,-0.55) {ground frame O};
\end{tikzpicture}"""

WIND = r"""
\begin{tikzpicture}[>=stealth,thick]
\draw[->,cobalt] (0,0)--node[below]{400 km/h east (air)}(5.0,0);
\draw[->,ochre!80!black] (5.0,0)--node[right,align=left]{60 km/h\\ north (wind)}(5.0,1.5);
\draw[->,coral,very thick] (0,0)--node[above,sloped]{relative to ground}(5.0,1.5);
\draw[thin] (1.4,0) arc (0:16.7:1.4); \node[font=\small] at (1.75,0.25) {$\phi$};
\node[font=\footnotesize,graphite] at (2.5,-0.75) {(north arrow drawn twice its scale)};
\draw[->,thin,graphite] (-0.6,0.2)--(-0.6,0.9) node[above,font=\small]{N};
\end{tikzpicture}"""

SWIM = r"""
\begin{tikzpicture}[>=stealth,thick]
\fill[cobalt!10] (0,0) rectangle (4.2,2.4);
\draw[ochre!70!black,line width=1.5pt] (0,0)--(4.2,0) (0,2.4)--(4.2,2.4);
\draw[->,cobalt] (1.6,1.2)--(2.6,1.2) node[right]{$u$};
\draw[<-,coral] (0.2,1.9)--(1.8,1.9) node[right,font=\small]{$c-u$ upstream};
\draw[->,coral] (0.2,0.5)--(1.8,0.5) node[right,font=\small]{$c+u$ downstream};
\node[font=\small] at (2.1,-0.35) {(a)};
\begin{scope}[xshift=5.2cm]
\fill[cobalt!10] (0,0) rectangle (3.4,2.4);
\draw[ochre!70!black,line width=1.5pt] (0,0)--(3.4,0) (0,2.4)--(3.4,2.4);
\draw[->,ochre!80!black] (1.9,0.15)--node[left,pos=.6]{$c$}(1.1,2.25);
\draw[->,cobalt] (1.1,2.25)--node[above]{$u$}(1.9,2.25);
\draw[->,coral,very thick] (1.9,0.15)--node[right]{$\sqrt{c^2-u^2}$}(1.9,2.25);
\draw[<->,graphite,thin] (3.2,0)--node[right]{$L$}(3.2,2.4);
\node[font=\small] at (1.7,-0.35) {(b)};
\end{scope}
\end{tikzpicture}"""

MM = r"""
\begin{tikzpicture}[>=stealth,thick]
\fill[ochre] (-0.6,0) circle (5pt) node[below=4pt]{S};
\draw[->,coral] (-0.35,0)--(1.2,0);
\draw[graphite,line width=2pt] (1.75,-0.55)--(2.85,0.55); \node[below right] at (2.5,-0.25) {A};
\draw[coral] (1.2,0)--(2.3,0);
\draw[->,coral] (2.3,0.08)--(5.35,0.08); \draw[->,coral] (5.35,-0.08)--(2.4,-0.08);
\draw[graphite,line width=3pt] (5.5,-0.6)--(5.5,0.6); \node[right] at (5.6,0) {B};
\draw[->,cobalt] (2.22,0.1)--(2.22,2.95); \draw[->,cobalt] (2.38,2.95)--(2.38,0.2);
\draw[graphite,line width=3pt] (1.7,3.1)--(2.9,3.1); \node[above] at (2.3,3.15) {C};
\draw[->,graphite] (2.3,-0.2)--(2.3,-1.4); \node[below] at (2.3,-1.4) {T};
\draw[<->,thin,graphite] (2.3,-0.85)--node[below,font=\small]{$L$}(5.5,-0.85);
\draw[<->,thin,graphite] (0.9,0.3)--node[left,font=\small]{$L$}(0.9,3.1);
\draw[->,ochre!80!black,very thick] (3.6,1.6)--(5.1,1.6); \node[font=\small,ochre!70!black,above] at (4.35,1.65) {ether wind $u$};
\end{tikzpicture}"""

TRANSVERSE = r"""
\begin{tikzpicture}[>=stealth,thick]
\draw[graphite,line width=2pt] (-0.4,0)--(0.4,0); \node[below] at (0,-0.05) {A at $t=0$};
\draw[graphite,line width=2pt] (3.6,0)--(4.4,0); \node[below] at (4,-0.05) {A at $t_{AC}$};
\draw[graphite,line width=2pt] (1.6,2.5)--(2.4,2.5); \node[above] at (2,2.55) {C at $t_{AC}/2$};
\draw[->,coral] (0,0.05)--node[left]{$c\,t_{AC}/2$}(1.95,2.45);
\draw[->,coral] (2.05,2.45)--node[right]{$c\,t_{AC}/2$}(4,0.05);
\draw[dashed,graphite] (2,2.45)--node[right,pos=.45]{$L$}(2,0);
\draw[<->,cobalt] (0,-0.75)--node[below]{$u\,t_{AC}$}(4,-0.75);
\draw[->,ochre!80!black] (5.0,1.2)--(6.0,1.2) node[right]{$u$};
\node[font=\small,graphite,align=left,anchor=west] at (4.8,0.6) {apparatus moves\\ through the ether};
\end{tikzpicture}"""

SCHEMATICS = {
    "t-add": ADD,
    "t-dotcross": DOTCROSS,
    "t-abex": _abex(),
    "t-ppiped": PPIPED,
    "t-sep": SEP,
    "t-lplane": LPLANE,
    "t-circ": CIRC,
    "t-ellipse": _ellipse(),
    "t-sweep": _sweep(),
    "t-areas": _areas(),
    "t-earth": EARTH,
    "t-frames": FRAMES,
    "t-cars": CARS,
    "t-wind": WIND,
    "t-swim": SWIM,
    "t-mm": MM,
    "t-transverse": TRANSVERSE,
}


def tikz(name):
    return SCHEMATICS[name]
