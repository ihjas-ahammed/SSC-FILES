"""Exact line figures (TikZ/pgfplots) for Week 1, Day 3 (Semester IV).

These are the figures a student may need to redraw in an exam: field sketches and paths (Griffiths
Figs 1.21-1.29), the effective potential and energy diagram (Hamill Figs 10.4 and 10.5), the conic
orbits, the velocity-addition timing device (Krane Fig. 2.14) and the Doppler source (Fig. 2.16).
A name listed in SCHEMATICS replaces an image panel. Curves and arrows are computed here.
"""
import math

COLOURS = (r"\definecolor{indigo}{HTML}{33357A}\definecolor{vermil}{HTML}{C9481C}"
           r"\definecolor{moss}{HTML}{6F7F22}\definecolor{slate}{HTML}{44454F}")


def _f(v):
    return f"{v:.3f}"


def _arrow(x, y, dx, dy, colour="indigo", width="thick"):
    return rf"\draw[->,{colour},{width}] ({_f(x)},{_f(y)})--({_f(x + dx)},{_f(y + dy)});"


def _axes(xmax, ymax, xlab="$x$", ylab="$y$", xmin=-0.3, ymin=-0.3):
    return (rf"\draw[->,slate!70,thin] ({xmin},0)--({xmax},0) node[right,font=\small]{{{xlab}}};"
            rf"\draw[->,slate!70,thin] (0,{ymin})--(0,{ymax}) node[above,font=\small]{{{ylab}}};")


def _pic(body, options="scale=1.0"):
    return r"\begin{tikzpicture}[>=stealth,thick," + options + "]" + body + r"\end{tikzpicture}"


# ---------------------------------------------------------------- second derivatives
def _second():
    box = r"\tikzset{b/.style={draw=indigo,rounded corners=2pt,fill=indigo!6,font=\small,inner sep=4pt,align=center},hi/.style={b,draw=vermil,fill=vermil!10}}"
    body = box + r"""
\node[b] (T) at (0,1.5) {scalar $T$}; \node[b] (V) at (0,-1.2) {vector $\mathbf v$};
\node[b] (G) at (2.6,1.5) {$\nabla T$\\vector}; \node[b] (D) at (2.6,0) {$\nabla\cdot\mathbf v$\\scalar}; \node[b] (C) at (2.6,-2.0) {$\nabla\times\mathbf v$\\vector};
\draw[->] (T)--(G); \draw[->] (V)--(D); \draw[->] (V)--(C);
\node[b] (L) at (6.2,2.2) {(1) $\nabla\cdot(\nabla T)=\nabla^2T$}; \node[hi] (Z) at (6.2,1.1) {(2) $\nabla\times(\nabla T)=\mathbf 0$};
\node[b] (GD) at (6.2,0) {(3) $\nabla(\nabla\cdot\mathbf v)$}; \node[hi] (DC) at (6.2,-1.3) {(4) $\nabla\cdot(\nabla\times\mathbf v)=0$};
\node[b] (CC) at (6.2,-2.6) {(5) $\nabla\times(\nabla\times\mathbf v)$};
\draw[->] (G)--(L.west); \draw[->] (G)--(Z.west); \draw[->] (D)--(GD); \draw[->] (C)--(DC.west); \draw[->] (C)--(CC.west);"""
    return _pic(body, "scale=0.92")


BEND = _pic(r"""
\begin{scope}
\draw[indigo,very thick] plot[domain=-1.3:1.3,samples=40] (\x,{0.3+0.7*\x*\x});
\fill[vermil] (0,0.3) circle (2.4pt); \fill[slate] (-1,1.0) circle (1.6pt); \fill[slate] (1,1.0) circle (1.6pt);
\draw[dashed,slate] (-1,1.0)--(1,1.0); \fill[moss] (0,1.0) circle (2pt) node[above,font=\scriptsize]{average};
\node[font=\small] at (0,-0.35) {$T''>0$};
\end{scope}
\begin{scope}[xshift=3.8cm]
\draw[indigo,very thick] plot[domain=-1.3:1.3,samples=40] (\x,{1.5-0.7*\x*\x});
\fill[vermil] (0,1.5) circle (2.4pt); \fill[slate] (-1,0.8) circle (1.6pt); \fill[slate] (1,0.8) circle (1.6pt);
\draw[dashed,slate] (-1,0.8)--(1,0.8); \fill[moss] (0,0.8) circle (2pt) node[below,font=\scriptsize]{average};
\node[font=\small] at (0,-0.35) {$T''<0$};
\end{scope}""")


def _fa():
    out = [_axes(3.0, 2.3)]
    for x in (0.6, 1.2, 1.8):
        out.append(rf"\draw[moss,dashed,thin] ({x},-0.1)--({x},2.1);")
    for x in (0.6, 1.2, 1.8):
        for y in (0.2, 0.8, 1.4):
            out.append(_arrow(x, y, 0.13 * x * x * x, 0.13 * x * x * y))
    out.append(r"\node[font=\scriptsize,moss] at (1.8,2.35) {$f$ constant}; \node[font=\scriptsize,indigo] at (2.9,1.7) {$f\mathbf A$};")
    return _pic("".join(out), "scale=1.15")


def _gradcurl():
    out = [_axes(2.3, 2.4, xmin=-2.2)]
    out.append(r"\begin{scope}\clip (-2,-0.2) rectangle (2,2.2);")
    for c in (0.3, 0.9, 1.8):
        for s in (-1, 1):
            out.append(rf"\draw[moss,thick] plot[domain={math.sqrt(c / 2.3):.3f}:2.05,samples=50] ({s}*\x,{{{c}/(\x*\x)}});")
    out.append(r"\end{scope}")
    for x, y in ((1, 0.9), (-1, 0.9), (1.3, 1.065), (-1.3, 1.065), (0.7, 1.837), (-0.7, 1.837)):
        gx, gy = 2 * x * y, x * x
        n = math.hypot(gx, gy)
        out.append(_arrow(x, y, 0.45 * gx / n, 0.45 * gy / n, "vermil"))
    out.append(r"\node[font=\scriptsize,slate] at (0,-0.65) {slice $z=0$: $T=$ const and $\nabla T$};")
    return _pic("".join(out), "scale=1.05")


def _slice_field(fn, note, scale=0.2):
    out = [_axes(1.7, 1.7, xmin=-1.6, ymin=-1.6)]
    for i in range(-2, 3):
        for j in range(-2, 3):
            x, y = i * 0.55, j * 0.55
            vx, vy = fn(x, y)
            if abs(vx) + abs(vy) < 1e-6:
                out.append(rf"\fill[slate] ({_f(x)},{_f(y)}) circle (0.9pt);")
                continue
            dx, dy = vx * scale, vy * scale
            out.append(_arrow(x - dx / 2, y - dy / 2, dx, dy))
    out.append(rf"\node[font=\scriptsize,slate] at (0,-1.95) {{{note}}};")
    return _pic("".join(out), "scale=1.1")


PATHS = _pic(_axes(3.0, 1.8) + r"""
\fill (0,0) circle (2pt) node[below left,font=\small]{$O$};
\fill (2.2,1.1) circle (2pt) node[above,font=\small]{$b\,(2,1)$};
\draw[indigo,very thick,->] (0,0)--(1.2,0); \draw[indigo,very thick] (1.2,0)--(2.2,0);
\draw[indigo,very thick,->] (2.2,0)--(2.2,0.65); \draw[indigo,very thick] (2.2,0.65)--(2.2,1.1);
\draw[vermil,very thick,->] (0,0)--(1.1,0.55); \draw[vermil,very thick] (1.1,0.55)--(2.2,1.1);
\node[indigo,font=\small] at (1.4,-0.3) {path 1}; \node[vermil,font=\small] at (0.9,0.85) {path 2};
\node[below,font=\scriptsize] at (2.2,-0.02) {2};""", "scale=1.25")

BOX = _pic(r"""
\coordinate (o) at (0,0); \coordinate (a) at (2,0); \coordinate (b) at (2,2); \coordinate (c) at (0,2);
\def\dx{0.85}\def\dy{0.6}
\fill[indigo!7] (o)--(a)--(b)--(c)--cycle;
\draw[indigo] (o)--(a)--(b)--(c)--cycle; \draw[indigo] (c)--++(\dx,\dy)--($(b)+(\dx,\dy)$)--(b); \draw[indigo] ($(b)+(\dx,\dy)$)--($(a)+(\dx,\dy)$)--(a);
\draw[indigo,dashed,thin] (o)--++(\dx,\dy)--($(c)+(\dx,\dy)$); \draw[indigo,dashed,thin] (\dx,\dy)--($(a)+(\dx,\dy)$);
\draw[->,vermil,very thick] (1.4,2.3)--++(0,0.9) node[right,font=\small]{$+\hat{\mathbf z}$ ($z=1$)};
\draw[->,vermil,very thick] (1.4,0.3)--++(0,-1.0) node[right,font=\small]{$-\hat{\mathbf z}$ ($z=0$)};
\draw[->,vermil,very thick] (2.6,1.2)--++(1.3,0) node[above,font=\small]{$+\hat{\mathbf x}$ ($x=1$)};
\draw[->,vermil,very thick] (0.1,1.2)--++(-1.6,0) node[above,font=\small]{$-\hat{\mathbf x}$ ($x=0$)};
\node[font=\small,slate] at (1.2,-1.1) {$\mathbf v=x\,\hat{\mathbf x}+2\,\hat{\mathbf z}$, side 1};""", "scale=0.95")

GRADPATHS = _pic(r"""
\foreach \r/\l in {1.0/T_1,1.7/T_2,2.4/T_3} {\draw[moss,thick] (-30:\r) arc (-30:100:\r); \node[moss,font=\scriptsize] at (103:\r+0.05) {$\l$};}
\coordinate (a) at (5:1.0); \coordinate (b) at (65:2.4);
\draw[indigo,very thick,->] (a) .. controls (10:2.3) and (30:2.7) .. (b);
\draw[vermil,very thick,->] (a) .. controls (30:0.9) and (70:1.4) .. (b);
\fill (a) circle (2.2pt) node[below right,font=\small]{$a$}; \fill (b) circle (2.2pt) node[above,font=\small]{$b$};
\node[indigo,font=\small] at (21:2.55) {1}; \node[vermil,font=\small] at (50:1.05) {2};
\draw[slate,very thick,->] (3.9,1.1) arc (0:340:0.65); \node[slate,font=\small] at (3.25,0.15) {loop: $\oint=0$};""", "scale=1.1")


def _verify():
    out = [_axes(2.0, 2.5)]
    out.append(r"\begin{scope}\clip (-0.1,-0.1) rectangle (1.8,2.3);")
    for c in (0.3, 1.0, 2.0):
        out.append(rf"\draw[moss,thin] plot[domain={math.sqrt(c / 2.4):.3f}:1.9,samples=50] (\x,{{{c}/(\x*\x)}});")
    out.append(r"\end{scope}")
    out.append(r"""\draw[indigo,very thick,->] (0,0)--(0.6,0); \draw[indigo,very thick] (0.6,0)--(1,0);
\draw[indigo,very thick,->] (1,0)--(1,1.1); \draw[indigo,very thick] (1,1.1)--(1,2);
\fill (0,0) circle (2pt) node[below left,font=\small]{$a$}; \fill (1,2) circle (2pt) node[right,font=\small]{$b\,(1,2)$};
\node[below,font=\scriptsize] at (1,0) {1}; \node[moss,font=\scriptsize] at (1.9,0.75) {$T=$ const};""")
    return _pic("".join(out), "scale=1.25")


# ---------------------------------------------------------------- central force
ORBITVEL = _pic(r"""
\fill[vermil] (0,0) circle (5pt) node[below=4pt,font=\small]{star};
\coordinate (p) at (30:2.6); \draw[slate] (0,0)--node[above left,font=\small]{$r=3$ m}(p);
\draw[moss,dashed,thin] (0:2.6) arc (0:65:2.6);
\fill[indigo] (p) circle (3.5pt);
\draw[->,indigo,very thick] (p)--++(30:1.3) node[right,font=\small]{$\dot r=4$ m/s};
\draw[->,moss,very thick] (p)--++(120:1.0) node[above,font=\small]{$r\dot\theta$, with $\dot\theta=1$ rad/s};""", "scale=1.0")

SPEED = _pic(r"""
\fill[vermil] (0,0) circle (5pt) node[below=4pt,font=\small]{centre};
\draw[slate] (0,0)--node[above,pos=.55,font=\small]{$r=1$ m}(2,0); \fill[indigo] (2,0) circle (3.5pt);
\draw[->,indigo,very thick] (2,0)--(3.2,0) node[right,font=\small]{$\dot r=\,?$};
\draw[->,moss,very thick] (2,0)--(2,1.1) node[above,font=\small]{going round: $l=2$};
\node[font=\small,slate] at (1.2,-1.0) {$m=2$ kg, $E=-2$ J, $V=-6/r$};""")

CIRCLE = _pic(r"""
\fill[vermil] (0,0) circle (4pt);
\draw[moss,thick] (0,0) circle (1.6);
\draw[slate] (0,0)--node[above left,font=\small]{$r_0=2$ m}(50:1.6); \fill[indigo] (50:1.6) circle (3.5pt);
\draw[->,indigo,very thick] (50:1.6)--++(140:1.0);
\draw[slate,thin,dashed] (0,0)--(2.2,0); \draw[->] (0.6,0) arc (0:50:0.6); \node[font=\small] at (22:0.9) {$\theta$};
\node[font=\small,slate] at (0,-2.0) {$m=2$ kg, $l=8$ kg m$^2$/s, $\theta=0$ at $t=0$};""")

_AXIS = (r"width=8.4cm,height=5.8cm,axis lines=middle,xlabel={$r$},tick label style={font=\scriptsize},"
         r"label style={font=\small},every axis plot/.append style={line width=1.4pt},clip=true,"
         r"xlabel style={anchor=west},ylabel style={anchor=south}")


def _axis(options, body):
    return r"\begin{tikzpicture}\begin{axis}[" + _AXIS + "," + options + "]" + body + r"\end{axis}\end{tikzpicture}"


VEFF = _axis(r"xmin=0,xmax=6.4,ymin=-9,ymax=9,xtick={1},xticklabels={$r_c$},ytick={-4},yticklabels={$V_{\min}$}", r"""
\addplot[moss,dashed,domain=0.62:6,samples=90] {4/x^2};
\addplot[vermil,dashed,domain=0.9:6,samples=90] {-8/x};
\addplot[indigo,line width=2.2pt,domain=0.43:6,samples=160] {4/x^2-8/x};
\addplot[slate,thin,dotted] coordinates {(1,0) (1,-4) (0,-4)};
\node[font=\scriptsize,moss,anchor=west] at (axis cs:1.05,5.2) {$+l^2/2mr^2$};
\node[font=\scriptsize,vermil,anchor=west] at (axis cs:1.35,-7.2) {$-GMm/r$};
\node[font=\scriptsize,indigo,anchor=south] at (axis cs:4.3,-4.2) {$V_{\rm eff}$ (sum)};""")

VEFFNUM = _axis(r"xmin=0,xmax=5.4,ymin=-12,ymax=12,xtick={1,2,3,4,5},ytick={-8,-4,4,8},grid=major,grid style={slate!12}", r"""
\addplot[moss,dashed,domain=0.55:5,samples=90] {4/x^2};
\addplot[vermil,dashed,domain=0.66:5,samples=90] {-8/x};
\node[font=\scriptsize,moss,anchor=west] at (axis cs:0.75,9) {$+4/r^2$};
\node[font=\scriptsize,vermil,anchor=west] at (axis cs:1.1,-9) {$-8/r$};""")

LEVELS = _axis(r"xmin=0,xmax=6.4,ymin=-5.5,ymax=6,xtick=\empty,ytick={-4,-2.5,0.04,3},yticklabels={$E_3$,$E_2$,$E_0$,$E_1$}", r"""
\addplot[indigo,line width=2.2pt,domain=0.42:6.2,samples=160] {4/x^2-8/x};
\addplot[vermil,thick] coordinates {(0,3) (6,3)};
\addplot[slate,thick,dashed] coordinates {(0,0.04) (6,0.04)};
\addplot[moss,line width=2pt] coordinates {(0.62,-2.5) (2.58,-2.5)};
\addplot[slate,thin,dotted] coordinates {(0,-2.5) (0.62,-2.5) (0.62,0)};
\addplot[slate,thin,dotted] coordinates {(2.58,-2.5) (2.58,0)};
\addplot[slate,thin,dotted] coordinates {(0,-4) (1,-4)};
\fill[vermil] (axis cs:1,-4) circle (2.4pt);\node[font=\small] at (axis cs:0.85,0.8) {$r_2$};\node[font=\small] at (axis cs:2.58,0.8) {$r_3$};""")

LEVELSNUM = _axis(r"xmin=0,xmax=6.4,ymin=-5.5,ymax=7,xtick={1,2,3,4,5,6},ytick={-4,-1.75,5},yticklabels={$-4$,$-1.75$,$+5$}", r"""
\addplot[indigo,line width=2.2pt,domain=0.38:6.2,samples=160] {4/x^2-8/x};
\addplot[vermil,thick] coordinates {(0,5) (6,5)};
\addplot[moss,thick] coordinates {(0,-1.75) (6,-1.75)};
\addplot[slate,thick,dashed] coordinates {(0,-4) (6,-4)};
\node[font=\scriptsize,indigo] at (axis cs:2.9,-3.3) {$V_{\rm eff}$};""")


def _conics():
    out = []
    for e, colour, name in ((0, "moss", "circle"), (0.5, "indigo", "ellipse"), (1.0, "vermil", "parabola"), (1.8, "slate", "hyperbola")):
        pts = []
        for i in range(-180, 181, 2):
            t = math.radians(i)
            d = 1 + e * math.cos(t)
            if d <= 0.05:
                continue
            r = (1 + e) / d
            x, y = r * math.cos(t), r * math.sin(t)
            if -3.3 <= x and abs(y) <= 2.6:
                pts.append((x, y))
        closed = " -- cycle" if e < 1 else ""
        out.append(rf"\draw[{colour},very thick] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in pts) + closed + ";")
    out.append(r"\fill[vermil] (0,0) circle (4pt); \fill (1,0) circle (1.6pt);")
    for y, colour, name in ((2.3, "moss", "circle $E=V_{\\min}$"), (1.8, "indigo", "ellipse $E<0$"),
                            (1.3, "vermil", "parabola $E=0$"), (0.8, "slate", "hyperbola $E>0$")):
        out.append(rf"\draw[{colour},very thick] (1.9,{y})--(2.35,{y}) node[right,font=\scriptsize]{{{name}}};")
    return _pic("".join(out), "scale=1.05")


def _flow():
    body = r"\tikzset{b/.style={draw=indigo,rounded corners=2pt,fill=indigo!6,font=\small,inner sep=4pt,align=center}}"
    body += r"""
\node[b] (a) at (0,0) {$\ddot r=\dfrac{l^2}{m^2r^3}-\dfrac{GM}{r^2}$};
\node[b] (b) at (0,-1.7) {$\dot r=\pm\sqrt{2(E-V_{\rm eff})/m}$};
\node[b] (c) at (0,-3.3) {$t=\displaystyle\int_{r_0}^{r}\frac{dr'}{\dot r}$};
\node[b] (d) at (0,-4.8) {$r(t)$}; \node[b] (e) at (0,-6.3) {$\theta(t)=\theta_0+\displaystyle\int_0^t\frac{l}{mr^2}\,dt'$};
\draw[->] (a)--node[right,font=\scriptsize]{integrate once}(b);
\draw[->] (b)--node[right,font=\scriptsize]{separate, integrate}(c);
\draw[->] (c)--node[right,font=\scriptsize]{invert}(d);
\draw[->] (d)--node[right,font=\scriptsize]{integrate}(e);"""
    return _pic(body, "scale=0.82")


# ---------------------------------------------------------------- relativity
DEVICE = _pic(r"""
\fill[indigo] (0,0.55) circle (3pt) node[left=3pt,font=\small]{P}; \fill[vermil] (0,-0.1) circle (3pt) node[left=3pt,font=\small]{D};
\fill[moss] (3.6,0.55) circle (4pt) node[right=3pt,font=\small]{F (flash bulb)};
\draw[->,indigo,very thick] (0.2,0.55)--node[above,font=\small]{particle, speed $v'$}(3.35,0.55);
\draw[->,vermil,very thick,dashed] (3.4,0.35)--node[below,font=\small]{light, speed $c$}(0.2,-0.1);
\draw[<->,slate,thin] (0,1.3)--node[above,font=\small]{$L_0$}(3.6,1.3);
\draw[->,very thick] (1.2,-0.95)--(2.6,-0.95) node[right,font=\small]{$u$ (relative to $O$)};""", "scale=1.1")


def _addgraph():
    return (r"\begin{tikzpicture}\begin{axis}[width=8cm,height=5.4cm,axis lines=left,xmin=0,xmax=1,ymin=0,ymax=1.55,"
            r"xlabel={$u/c$},ylabel={$v/c$},xtick={0,0.5,1},ytick={0,0.5,1,1.5},tick label style={font=\scriptsize},"
            r"label style={font=\small},every axis plot/.append style={line width=1.6pt}]"
            r"\addplot[vermil,dashed,domain=0:1] {x+0.5};\addplot[indigo,domain=0:1,samples=60] {(x+0.5)/(1+0.5*x)};"
            r"\addplot[slate,thin] coordinates {(0,1) (1,1)};"
            r"\node[font=\scriptsize,vermil,anchor=east] at (axis cs:0.8,1.38) {classical $u+0.5c$};"
            r"\node[font=\scriptsize,indigo,anchor=west] at (axis cs:0.52,0.68) {relativistic};"
            r"\end{axis}\end{tikzpicture}")


DOPPLER = _pic(r"""
\fill[indigo] (5.6,0) circle (4pt) node[above=4pt,font=\small]{$O'$ (observer)};
\fill[vermil!35] (2.0,0) circle (3.5pt); \fill[vermil] (0.4,0) circle (4pt) node[above=4pt,font=\small]{source, later};
\node[font=\scriptsize,slate] at (2.0,0.4) {at start};
\draw[->,very thick,vermil] (0.4,-0.45)--(-0.6,-0.45) node[left,font=\small]{$u$};
\draw[indigo,thick] plot[domain=2.0:5.0,samples=120] (\x,{0.2*sin((\x-2.0)*600)});
\draw[<->,slate,thin] (0.4,-0.9)--node[below,font=\small]{$u\,\Delta t'$}(2.0,-0.9);
\draw[<->,slate,thin] (2.0,-0.9)--node[below,font=\small]{$c\,\Delta t'$: first wave}(5.0,-0.9);
\node[font=\small,slate] at (2.7,-1.8) {the $N$ waves fill the length $(c+u)\,\Delta t'$};""", "scale=1.0")


def _shiftgraph():
    return (r"\begin{tikzpicture}\begin{axis}[width=8cm,height=5.4cm,axis lines=left,xmin=0,xmax=0.85,ymin=0,ymax=3.6,"
            r"xlabel={$u/c$},ylabel={$f'/f$},xtick={0,0.2,0.4,0.6,0.8},ytick={0,1,2,3},tick label style={font=\scriptsize},"
            r"label style={font=\small},every axis plot/.append style={line width=1.6pt}]"
            r"\addplot[indigo,domain=0:0.84,samples=80] {sqrt((1+x)/(1-x))};\addplot[vermil,domain=0:0.84,samples=80] {sqrt((1-x)/(1+x))};"
            r"\addplot[slate,thin,dashed] coordinates {(0,1) (0.85,1)};"
            r"\node[font=\scriptsize,indigo,anchor=east] at (axis cs:0.66,2.7) {approach: blue shift};"
            r"\node[font=\scriptsize,vermil,anchor=west] at (axis cs:0.35,0.3) {separation: red shift};"
            r"\end{axis}\end{tikzpicture}")


SCHEMATICS = {
    "t-second": _second(),
    "t-bend": BEND,
    "t-fa": _fa(),
    "t-gradcurl": _gradcurl(),
    "t-divcurl": _slice_field(lambda x, y: (x * y, y), r"slice $z=1$: the $x$, $y$ parts $xy$, $y$", 0.28),
    "t-curlcurl": _slice_field(lambda x, y: (0.0, x * x), r"$\mathbf v=x^2\,\hat{\mathbf y}$", 0.33),
    "t-paths": PATHS,
    "t-box": BOX,
    "t-gradpaths": GRADPATHS,
    "t-verify": _verify(),
    "t-orbitvel": ORBITVEL,
    "t-veff": VEFF,
    "t-veffnum": VEFFNUM,
    "t-levels": LEVELS,
    "t-levelsnum": LEVELSNUM,
    "t-conics": _conics(),
    "t-speed": SPEED,
    "t-circle": CIRCLE,
    "t-flow": _flow(),
    "t-device": DEVICE,
    "t-addgraph": _addgraph(),
    "t-doppler": DOPPLER,
    "t-shiftgraph": _shiftgraph(),
}


def tikz(name):
    return SCHEMATICS[name]
