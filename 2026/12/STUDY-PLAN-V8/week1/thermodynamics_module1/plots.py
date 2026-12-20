"""Exact line figures (TikZ/pgfplots) for the Thermodynamics Module 1 book.

These are the figures a student may need to redraw in an exam: p-V (indicator) diagrams,
isobaric, isochoric, isothermal and adiabatic paths, the slopes of isotherms and adiabats,
the gas-thermometer lines, the thermalization curves, the multiplicity bars and the two
integration paths. A name listed in SCHEMATICS replaces an image panel. Curves are computed
here (pV = const, pV^gamma = const) so their shapes are exact.
Colours: crimson (cr), mustard (mu), olive (ol), defined in the standalone preamble.
"""
import math

import numpy as np

GAMMA = 1.4


def _coords(xs, ys):
    return " ".join(f"({x:.3f},{y:.3f})" for x, y in zip(xs, ys))


def _iso(k, v0, v1, n=60):
    v = np.linspace(v0, v1, n)
    return _coords(v, k / v)


def _adi(k, v0, v1, g=GAMMA, n=60):
    v = np.linspace(v0, v1, n)
    return _coords(v, k / v ** g)


PV = (r"axis lines=left,xmin=0,ymin=0,xtick=\empty,ytick=\empty,width=7.2cm,height=5.4cm,"
      r"xlabel={$V$},ylabel={$p$},xlabel style={at={(1,0)},anchor=north east},"
      r"ylabel style={at={(0,1)},anchor=north east,rotate=-90},every axis plot/.style={very thick,no marks},clip=false")


def _axis(body, extra=""):
    return (r"\begin{tikzpicture}[>=stealth]\begin{axis}[" + PV + extra + "]" + body
            + r"\end{axis}\end{tikzpicture}")


THERMALIZE = r"""
\begin{tikzpicture}[>=stealth]\begin{axis}[axis lines=left,xmin=0,xmax=10,ymin=0,ymax=1.1,xtick=\empty,ytick=\empty,
width=7.2cm,height=5cm,xlabel={time $t$},ylabel={$T$},xlabel style={at={(1,0)},anchor=north east},
ylabel style={at={(0,1)},anchor=north east,rotate=-90},every axis plot/.style={very thick,no marks,samples=80,domain=0:10},clip=false]
\addplot[cr] {0.5+0.42*exp(-x/1.8)}; \addplot[ol] {0.5-0.36*exp(-x/1.8)};
\addplot[densely dashed,thin,gray] coordinates {(0,0.5) (10,0.5)};
\node[cr,anchor=west,font=\small] at (axis cs:0.2,0.97) {hot body};
\node[ol,anchor=west,font=\small] at (axis cs:0.2,0.08) {cold body};
\node[anchor=west,font=\small] at (axis cs:10,0.5) {$T_f$};
\node[font=\small,align=center] at (axis cs:7.2,0.75) {equilibrium:\\nothing changes};
\end{axis}\end{tikzpicture}"""

GAST = r"""
\begin{tikzpicture}[>=stealth]\begin{axis}[axis lines=middle,xmin=-300,xmax=130,ymin=0,ytick=\empty,
xtick={-273.15,0,100},xticklabels={$-273.15$,$0$,$100$},tick label style={font=\scriptsize},
width=7.6cm,height=5cm,ymax=1.7,xlabel={$t/^\circ$C},ylabel={$p$},xlabel style={at={(1,0)},anchor=north west},
ylabel style={anchor=south},every axis plot/.style={very thick,no marks},clip=false]
\addplot[cr,domain=-40:120] {0.0040*(x+273.15)}; \addplot[cr,densely dashed,thin,domain=-273.15:-40] {0.0040*(x+273.15)};
\addplot[mu,domain=-40:120] {0.0028*(x+273.15)}; \addplot[mu,densely dashed,thin,domain=-273.15:-40] {0.0028*(x+273.15)};
\addplot[ol,domain=-40:120] {0.0016*(x+273.15)}; \addplot[ol,densely dashed,thin,domain=-273.15:-40] {0.0016*(x+273.15)};
\fill (axis cs:-273.15,0) circle (2pt);
\node[font=\scriptsize,align=center,anchor=south] at (axis cs:-230,0.55) {all lines meet\\at $p=0$};
\draw[->,thin] (axis cs:-230,0.52) -- (axis cs:-268,0.06);
\node[font=\scriptsize,anchor=west] at (axis cs:120,1.56) {more gas};
\node[font=\scriptsize,anchor=west] at (axis cs:120,0.63) {less gas};
\end{axis}\end{tikzpicture}"""


def _multiplicity():
    vals = [math.comb(10, k) for k in range(11)]
    pts = " ".join(f"({k},{v})" for k, v in enumerate(vals))
    return (r"""
\begin{tikzpicture}\begin{axis}[ybar,bar width=9pt,axis lines=left,ymin=0,ymax=280,xmin=-0.8,xmax=10.8,
xtick={0,...,10},ytick={0,100,200,252},tick label style={font=\scriptsize},width=7.6cm,height=5cm,
xlabel={number of heads $n$},ylabel={$\Omega(n)$},label style={font=\small},clip=false]
\addplot[fill=mu!70,draw=mu!60!black] coordinates {""" + pts + r"""};
\end{axis}\end{tikzpicture}""")


TWOPATH = r"""
\begin{tikzpicture}[>=stealth,scale=2.6]
\draw[->] (0,0) -- (1.35,0) node[right] {$x$}; \draw[->] (0,0) -- (0,1.3) node[above] {$y$};
\draw[very thick,cr,->] (0,0) -- (0.98,0.98); \node[cr,font=\small] at (0.38,0.6) {(a) $y=x$};
\draw[very thick,ol,->] (0,0.02) -- (0.97,0.02); \draw[very thick,ol,->] (1,0.02) -- (1,0.97);
\node[ol,font=\small,anchor=west] at (1.03,0.45) {(b)};
\fill (0,0) circle (0.7pt) node[below left,font=\small] {$(0,0)$};
\fill (1,1) circle (0.7pt) node[above right,font=\small] {$(1,1)$};
\fill (1,0) circle (0.7pt) node[below,font=\small] {$(1,0)$};
\end{tikzpicture}"""

PISTON = r"""
\begin{tikzpicture}[>=stealth]
\draw[very thick] (0,1.2) -- (4.2,1.2); \draw[very thick] (0,-1.2) -- (4.2,-1.2); \draw[very thick] (0,-1.2) -- (0,1.2);
\fill[mu!25] (0.05,-1.15) rectangle (2.4,1.15);
\foreach \x/\y in {0.5/0.6,1.2/-0.5,1.8/0.3,0.9/-0.1,2.0/-0.8,0.4/-0.7,1.5/0.85} \fill[ol] (\x,\y) circle (0.07);
\node[font=\small] at (1.2,0) {gas, $p$};
\fill[cr!75] (2.4,-1.15) rectangle (2.7,1.15); \draw[thick,cr!60!black] (2.4,-1.15) rectangle (2.7,1.15);
\fill[cr!75] (2.7,-0.12) rectangle (4.6,0.12);
\draw[dashed,cr!70!black] (3.2,-1.15) rectangle (3.5,1.15);
\draw[->,very thick] (2.75,0.55) -- (3.9,0.55) node[right] {$F=pA$};
\draw[<->] (2.55,-1.45) -- node[below,font=\small] {$dx$} (3.35,-1.45);
\node[font=\small,anchor=north] at (2.55,-1.75) {piston, area $A$};
\node[font=\small,align=center] at (5.6,-0.6) {$dV=A\,dx$\\[1pt]$\text{đ}W_{\rm by}=p\,dV$};
\end{tikzpicture}"""

INDICATOR = _axis(
    r"\addplot[cr,name path=c] coordinates {" + _iso(6, 1.2, 4.8) + r"};"
    r"\addplot[draw=none,name path=b] coordinates {(1.2,0) (4.8,0)};"
    r"\addplot[mu!35] fill between[of=c and b];"
    r"\addplot[cr,->] coordinates {(2.4,2.5) (2.6,2.3077)};"
    r"\fill (axis cs:1.2,5) circle (2pt) node[above right] {$i$}; \fill (axis cs:4.8,1.25) circle (2pt) node[above right] {$f$};"
    r"\draw[dashed,thin] (axis cs:1.2,0) -- (axis cs:1.2,5); \draw[dashed,thin] (axis cs:4.8,0) -- (axis cs:4.8,1.25);"
    r"\node[below] at (axis cs:1.2,0) {$V_i$}; \node[below] at (axis cs:4.8,0) {$V_f$};"
    r"\node[align=center,font=\small] at (axis cs:2.9,0.8) {area $=\int p\,dV$};",
    ",xmax=5.6,ymax=6")

CYCLE = _axis(
    r"\addplot[cr,fill=mu!35,thick] coordinates {(1.2,4.6) (4.4,4.6) (4.4,1.4) (1.2,1.4) (1.2,4.6)};"
    r"\draw[->,very thick,cr] (axis cs:2.6,4.6) -- (axis cs:3.0,4.6); \draw[->,very thick,cr] (axis cs:4.4,3.2) -- (axis cs:4.4,2.8);"
    r"\draw[->,very thick,cr] (axis cs:3.0,1.4) -- (axis cs:2.6,1.4); \draw[->,very thick,cr] (axis cs:1.2,2.8) -- (axis cs:1.2,3.2);"
    r"\node[align=center,font=\small] at (axis cs:2.8,3.0) {net work done\\by the gas};"
    r"\node[font=\small,anchor=south] at (axis cs:2.8,4.65) {expansion};"
    r"\node[font=\small,anchor=north] at (axis cs:2.8,1.35) {compression};",
    ",xmax=5.6,ymax=5.6")

PATHS = _axis(
    r"\addplot[draw=none,name path=top] coordinates {(1.2,4.5) (4.5,4.5)};"
    r"\addplot[draw=none,name path=bot] coordinates {(1.2,1.5) (4.5,1.5)};"
    r"\addplot[draw=none,name path=zero] coordinates {(1.2,0) (4.5,0)};"
    r"\addplot[mu!25] fill between[of=top and bot]; \addplot[ol!25] fill between[of=bot and zero];"
    r"\addplot[cr] coordinates {(1.2,4.5) (4.5,4.5) (4.5,1.5)}; \addplot[ol] coordinates {(1.2,4.5) (1.2,1.5) (4.5,1.5)};"
    r"\draw[->,very thick,cr] (axis cs:2.7,4.5) -- (axis cs:3.0,4.5); \draw[->,very thick,cr] (axis cs:4.5,3.2) -- (axis cs:4.5,2.9);"
    r"\draw[->,very thick,ol] (axis cs:1.2,3.2) -- (axis cs:1.2,2.9); \draw[->,very thick,ol] (axis cs:2.7,1.5) -- (axis cs:3.0,1.5);"
    r"\fill (axis cs:1.2,4.5) circle (2pt) node[above left] {$i$}; \fill (axis cs:4.5,1.5) circle (2pt) node[below right] {$f$};"
    r"\node[above right] at (axis cs:4.5,4.5) {$a$}; \node[below left] at (axis cs:1.2,1.5) {$b$};"
    r"\node[left] at (axis cs:0,4.5) {$p_i$}; \node[left] at (axis cs:0,1.5) {$p_f$};"
    r"\node[below] at (axis cs:1.2,0) {$V_i$}; \node[below] at (axis cs:4.5,0) {$V_f$};"
    r"\node[font=\small] at (axis cs:2.85,0.75) {$W_{ibf}$}; \node[font=\small,align=center] at (axis cs:2.85,3.0) {extra work\\along $iaf$};",
    ",xmax=5.6,ymax=5.6")

ISOBARIC = _axis(
    r"\addplot[cr,fill=mu!35] coordinates {(1.3,3) (4.3,3) (4.3,0) (1.3,0) (1.3,3)};"
    r"\addplot[cr,line width=2pt] coordinates {(1.3,3) (4.3,3)}; \draw[->,very thick,cr] (axis cs:2.6,3) -- (axis cs:3.0,3);"
    r"\node[left] at (axis cs:0,3) {$p$}; \draw[dashed,thin] (axis cs:0,3) -- (axis cs:1.3,3);"
    r"\node[below] at (axis cs:1.3,0) {$V_1$}; \node[below] at (axis cs:4.3,0) {$V_2$};"
    r"\node[font=\small] at (axis cs:2.8,1.5) {$W_{\rm by}=p(V_2-V_1)$};",
    ",xmax=5.4,ymax=4.5")

ISOCHORIC = _axis(
    r"\addplot[cr,line width=2pt] coordinates {(2.6,1.2) (2.6,4.0)}; \draw[->,very thick,cr] (axis cs:2.6,2.4) -- (axis cs:2.6,2.8);"
    r"\fill (axis cs:2.6,1.2) circle (2pt); \fill (axis cs:2.6,4.0) circle (2pt);"
    r"\node[left] at (axis cs:0,1.2) {$p_1$}; \node[left] at (axis cs:0,4.0) {$p_2$};"
    r"\draw[dashed,thin] (axis cs:0,1.2) -- (axis cs:2.6,1.2); \draw[dashed,thin] (axis cs:0,4.0) -- (axis cs:2.6,4.0);"
    r"\draw[dashed,thin] (axis cs:2.6,0) -- (axis cs:2.6,1.2); \node[below] at (axis cs:2.6,0) {$V$};"
    r"\node[font=\small,anchor=west,align=left] at (axis cs:2.8,2.6) {heated at\\constant $V$:\\$W=0$};",
    ",xmax=5.4,ymax=4.8")


def _fourproc():
    v0, p0 = 2.6, 3.0
    k = p0 * v0
    ka = p0 * v0 ** GAMMA
    return _axis(
        r"\addplot[cr] coordinates {(2.6,3) (4.4,3)}; \addplot[cr] coordinates {(2.6,3) (0.9,3)};"
        r"\addplot[ol] coordinates {(2.6,3) (2.6,4.8)}; \addplot[ol] coordinates {(2.6,3) (2.6,1.1)};"
        r"\addplot[mu,densely dashed] coordinates {" + _iso(k, 2.6, 5.2) + r"};"
        r"\addplot[gray!70!black,densely dotted] coordinates {" + _adi(ka, 2.6, 5.2) + r"};"
        r"\draw[->,very thick,cr] (axis cs:3.8,3) -- (axis cs:4.3,3); \draw[->,very thick,cr] (axis cs:1.6,3) -- (axis cs:1.0,3);"
        r"\draw[->,very thick,ol] (axis cs:2.6,4.2) -- (axis cs:2.6,4.7); \draw[->,very thick,ol] (axis cs:2.6,1.8) -- (axis cs:2.6,1.2);"
        r"\fill (axis cs:2.6,3) circle (2.2pt) node[above left] {$A$};"
        r"\node[cr,font=\scriptsize,anchor=south] at (axis cs:4.0,3.05) {isobaric expansion};"
        r"\node[cr,font=\scriptsize,anchor=south] at (axis cs:1.3,3.05) {isobaric compression};"
        r"\node[ol,font=\scriptsize,anchor=west] at (axis cs:2.65,4.6) {isochoric heating};"
        r"\node[ol,font=\scriptsize,anchor=west] at (axis cs:2.65,1.3) {isochoric cooling};"
        r"\node[mu!70!black,font=\scriptsize,anchor=west] at (axis cs:5.2,1.5) {isothermal};"
        r"\node[gray!40!black,font=\scriptsize,anchor=west] at (axis cs:5.2,1.06) {adiabatic};",
        ",xmax=5.6,ymax=5.2")


def _isotherms():
    body = ""
    for k, name, col in [(3, "T_1", "ol"), (6, "T_2", "mu!80!black"), (10, "T_3", "cr")]:
        body += r"\addplot[" + col + "] coordinates {" + _iso(k, max(0.55, k / 5.6), 5.4) + r"};"
        body += r"\node[" + col + r",anchor=west,font=\small] at (axis cs:5.4," + f"{k / 5.4:.3f}" + r") {$" + name + "$};"
    body += r"\node[font=\small,align=center] at (axis cs:3.9,4.4) {$T_1<T_2<T_3$\\$pV=nRT$};"
    return _axis(body, ",xmax=6,ymax=5.8")


def _isoarea():
    return _axis(
        r"\addplot[cr,name path=c] coordinates {" + _iso(5, 1.0, 5.2) + r"};"
        r"\addplot[draw=none,name path=c2] coordinates {" + _iso(5, 1.6, 4.4) + r"};"
        r"\addplot[draw=none,name path=b] coordinates {(1.6,0) (4.4,0)};"
        r"\addplot[mu!35] fill between[of=c2 and b];"
        r"\draw[dashed,thin] (axis cs:1.6,0) -- (axis cs:1.6,3.125); \draw[dashed,thin] (axis cs:4.4,0) -- (axis cs:4.4,1.136);"
        r"\node[below] at (axis cs:1.6,0) {$V_1$}; \node[below] at (axis cs:4.4,0) {$V_2$};"
        r"\node[font=\small,align=center] at (axis cs:3.0,0.75) {$nRT\ln\dfrac{V_2}{V_1}$};"
        r"\node[cr,anchor=west,font=\small] at (axis cs:5.2,0.96) {$T$};",
        ",xmax=6,ymax=5.4")


def _adiabat():
    body = ""
    for k, name in [(2.5, "T_1"), (5, "T_2"), (8.5, "T_3")]:
        body += r"\addplot[mu!80!black,thick,densely dashed] coordinates {" + _iso(k, max(0.6, k / 5.6), 5.4) + r"};"
        body += r"\node[mu!70!black,anchor=west,font=\scriptsize] at (axis cs:5.4," + f"{k / 5.4:.3f}" + r") {$" + name + "$};"
    ka = 8.5 * 1.55 ** (GAMMA - 1)
    body += r"\addplot[cr,line width=1.8pt] coordinates {" + _adi(ka, 1.55, 5.4) + r"};"
    body += r"\draw[->,very thick,cr] (axis cs:2.4,3.6) -- (axis cs:2.05,4.55);"
    body += r"\node[cr,font=\scriptsize,align=left,anchor=west] at (axis cs:2.5,4.5) {adiabatic\\compression:\\to hotter isotherms};"
    return _axis(body, ",xmax=6.2,ymax=5.8")


def _fourwork():
    v1, p1, v2 = 1.5, 4.0, 3.0
    k, ka = p1 * v1, p1 * v1 ** GAMMA
    return _axis(
        r"\addplot[cr] coordinates {(1.5,4) (3,4)}; \addplot[mu!85!black] coordinates {" + _iso(k, v1, v2) + r"};"
        r"\addplot[ol] coordinates {" + _adi(ka, v1, v2) + r"};"
        r"\addplot[gray!60!black,densely dashed] coordinates {(1.5,4) (1.5,0.7)};"
        r"\draw[dashed,thin] (axis cs:3,0) -- (axis cs:3,4);"
        r"\fill (axis cs:1.5,4) circle (2pt) node[above left] {$A$};"
        r"\node[below] at (axis cs:1.5,0) {$V_1$}; \node[below] at (axis cs:3,0) {$V_2$};"
        r"\node[cr,font=\scriptsize,anchor=west] at (axis cs:3.05,4) {isobaric};"
        r"\node[mu!70!black,font=\scriptsize,anchor=west] at (axis cs:3.05," + f"{k / v2:.3f}" + r") {isothermal};"
        r"\node[ol,font=\scriptsize,anchor=west] at (axis cs:3.05," + f"{ka / v2 ** GAMMA:.3f}" + r") {adiabatic};"
        r"\node[gray!40!black,font=\scriptsize,anchor=east] at (axis cs:1.45,0.9) {isochoric};",
        ",xmax=4.6,ymax=4.8")


def _slopes():
    v0, p0 = 2.5, 2.4
    k, ka = p0 * v0, p0 * v0 ** GAMMA
    s_t, s_a = -p0 / v0, -GAMMA * p0 / v0
    vt0, va0 = k / 5.2, (ka / 5.2) ** (1 / GAMMA)
    return _axis(
        r"\addplot[mu!85!black] coordinates {" + _iso(k, vt0, 5.6) + r"};"
        r"\addplot[cr] coordinates {" + _adi(ka, va0, 5.6) + r"};"
        rf"\addplot[mu!85!black,thin,densely dashed] coordinates {{({v0 - 0.9},{p0 - 0.9 * s_t}) ({v0 + 0.9},{p0 + 0.9 * s_t})}};"
        rf"\addplot[cr,thin,densely dashed] coordinates {{({v0 - 0.75},{p0 - 0.75 * s_a}) ({v0 + 0.75},{p0 + 0.75 * s_a})}};"
        rf"\fill (axis cs:{v0},{p0}) circle (2.2pt) node[above right] {{$P$}};"
        r"\node[mu!70!black,font=\scriptsize,anchor=south west] at (axis cs:3.9," + f"{k / 3.9 + 0.12:.3f}" + r") {isotherm, slope $-p/V$};"
        r"\node[cr,font=\scriptsize,anchor=north east] at (axis cs:3.4," + f"{ka / 3.4 ** GAMMA - 0.15:.3f}" + r") {adiabat, slope $-\gamma p/V$};",
        ",xmax=5.8,ymax=5.4")


TANGENT = _axis(
    r"\addplot[cr] coordinates {" + _iso(5, 1.1, 5.0) + r"};"
    r"\addplot[ol,thin] coordinates {(1.4,2.88) (3.6,1.12)};"
    r"\fill (axis cs:2.5,2) circle (2.2pt);"
    r"\draw[thin] (axis cs:2.5,2) -- (axis cs:3.3,2) -- (axis cs:3.3,1.36);"
    r"\node[font=\scriptsize,below] at (axis cs:2.9,2) {$dV$}; \node[font=\scriptsize,right] at (axis cs:3.3,1.68) {$dp$};"
    r"\node[ol,font=\small,anchor=west] at (axis cs:3.7,3.4) {slope $=\dfrac{dp}{dV}$};",
    ",xmax=5.4,ymax=5.4,width=6cm,height=4.6cm")


def _cycle2():
    t1, g = 300.0, 5 / 3
    v1 = 4.0
    v2 = v1 / 2
    t2 = t1 * 2 ** (g - 1)
    pa = t1 / v1 * 0.01
    pb = t2 / v2 * 0.01
    pc = t2 / v1 * 0.01
    ka = pa * v1 ** g
    return _axis(
        r"\addplot[cr] coordinates {" + _adi(ka, v2, v1, g) + r"};"
        r"\addplot[mu!85!black] coordinates {" + _iso(pb * v2, v2, v1) + r"};"
        rf"\fill (axis cs:{v1},{pa:.3f}) circle (2pt) node[below right] {{$A$}};"
        rf"\fill (axis cs:{v2},{pb:.3f}) circle (2pt) node[above left] {{$B$}};"
        rf"\fill (axis cs:{v1},{pc:.3f}) circle (2pt) node[right] {{$C$}};"
        rf"\draw[->,very thick,cr] (axis cs:3.1,{ka / 3.1 ** g:.3f}) -- (axis cs:2.9,{ka / 2.9 ** g:.3f});"
        rf"\draw[->,very thick,mu!85!black] (axis cs:2.9,{pb * v2 / 2.9:.3f}) -- (axis cs:3.1,{pb * v2 / 3.1:.3f});"
        r"\node[below] at (axis cs:2,0) {$V_1/2$}; \node[below] at (axis cs:4,0) {$V_1$};"
        r"\draw[dashed,thin] (axis cs:2,0) -- (axis cs:2," + f"{pb:.3f}" + r"); \draw[dashed,thin] (axis cs:4,0) -- (axis cs:4," + f"{pc:.3f}" + r");"
        r"\node[cr,font=\scriptsize,anchor=north east] at (axis cs:3.0," + f"{ka / 3.0 ** g - 0.05:.3f}" + r") {adiabatic};"
        r"\node[mu!70!black,font=\scriptsize,anchor=south west] at (axis cs:3.0," + f"{pb * v2 / 3.0 + 0.05:.3f}" + r") {isothermal at $T_B$};",
        ",xmax=4.8,ymax=" + f"{pb * 1.25:.2f}")


SCHEMATICS = {
    "p-thermalize": THERMALIZE,
    "p-gasT": GAST,
    "p-multiplicity": _multiplicity(),
    "p-twopath": TWOPATH,
    "p-piston": PISTON,
    "p-indicator": INDICATOR,
    "p-cycle": CYCLE,
    "p-paths": PATHS,
    "p-isobaric": ISOBARIC,
    "p-isochoric": ISOCHORIC,
    "p-fourproc": _fourproc(),
    "p-isotherm": _isotherms(),
    "p-isoarea": _isoarea(),
    "p-adiabat": _adiabat(),
    "p-fourwork": _fourwork(),
    "p-slopes": _slopes(),
    "p-tangent": TANGENT,
    "p-cycle2": _cycle2(),
}


def tikz(name):
    return SCHEMATICS[name]
