"""Exact line figures (TikZ/pgfplots) for the Nuclear and Particle Physics Module 1 book.

These are the figures a student may need to redraw in an exam: the scattering
geometry, binding-energy and packing-fraction curves, potentials, mass parabolas,
the N-Z plane, shell-model level diagrams and the exchange diagrams.
A name listed in SCHEMATICS replaces an image panel. The curves are computed
here from the numbers used in the readings.
"""
import math

import numpy as np

AV, AS, AC, AA, AP = 15.5, 16.8, 0.7, 23.0, 34.0


def _coords(xs, ys):
    return " ".join(f"({x:.3f},{y:.3f})" for x, y in zip(xs, ys))


def _z0(a):
    return a / (2 + AC / (2 * AA) * a ** (2 / 3))


AXIS = (r"axis lines=left,every axis plot/.style={thick,no marks},tick label style={font=\small},"
        r"label style={font=\small}")

RUTHERFORD = r"""
\begin{tikzpicture}[>=stealth,scale=1]
\fill[red!45!black] (6,0) circle (0.22); \node[above=6pt] at (6,0) {$+Ze$};
\draw[->,thick,teal!60!black] (0,0) -- (3.4,0); \fill[teal!60!black] (3.6,0) circle (0.09);
\node[above] at (3.6,0.1) {$\alpha$, $+2e$};
\draw[<->] (3.6,-0.55) -- node[below] {$d$} (6,-0.55);
\draw[dashed,gray] (3.6,-0.2) -- (3.6,-0.7); \draw[dashed,gray] (6,-0.25) -- (6,-0.7);
\draw[->,thick,teal!60!black,densely dashed] (3.5,0.18) .. controls (2.6,0.25) .. (1.0,0.3);
\node[font=\small,teal!60!black] at (1.6,0.55) {turns back};
\draw[->,thick,gray] (0,1.0) .. controls (5.4,1.0) and (5.8,1.4) .. (6.6,2.6);
\draw[->,thick,gray] (0,1.8) .. controls (5.4,1.8) and (6.4,2.0) .. (8.0,2.6);
\draw[->,thick,gray] (0,-1.2) .. controls (5.4,-1.2) and (6.2,-1.5) .. (8.0,-2.2);
\node[font=\small,gray,anchor=west] at (0,2.15) {larger miss distance, smaller deflection};
\end{tikzpicture}"""

FORCE = r"""
\begin{tikzpicture}[>=stealth]
\draw[fill=red!20,draw=red!45!black,thick] (0,0) circle (1.4);
\fill (0,0) circle (1.5pt); \node[below left] at (0,0) {$O$};
\draw[<->] (0,0) -- node[above,font=\small] {$R$} (1.4,0);
\fill[teal!60!black] (3.4,0) circle (0.1); \node[above] at (3.4,0.12) {$\alpha$};
\draw[<->] (1.4,-0.35) -- node[below,font=\small] {$h$ (from surface)} (3.4,-0.35);
\draw[<->] (0,-1.75) -- node[below,font=\small] {$r=R+h$ (centre to centre)} (3.4,-1.75);
\draw[dashed,gray] (3.4,-0.15) -- (3.4,-1.85); \draw[dashed,gray] (0,-0.1) -- (0,-1.85);
\draw[->,very thick,red!50!black] (3.55,0) -- (4.8,0); \node[right] at (4.8,0) {$F$};
\end{tikzpicture}"""


def _packing():
    a = np.linspace(7, 240, 200)
    # schematic book shape: zero at A = 16 and 180, flat minimum near 60-80
    f = 0.13 * (a - 16) * (a - 180) / (a + 20) + np.where(a < 16, 45 * np.exp(-(a - 4) / 3.2) * (16 - a) / 12, 0)
    return r"""
\begin{tikzpicture}
\begin{axis}[width=9.4cm,height=5.4cm,""" + AXIS + r""",xmin=0,xmax=245,ymin=-12,ymax=18,
 xlabel={mass number $A$},ylabel={$f\times10^4$},ytick={0},xtick={0,16,60,80,180,240},
 extra y ticks={0},extra y tick style={grid=major}]
\addplot[teal!60!black] coordinates {""" + _coords(a, f) + r"""};
\draw[gray,densely dotted] (axis cs:0,0) -- (axis cs:245,0);
\node[font=\small,anchor=west] at (axis cs:22,12) {light nuclei: $f>0$};
\node[font=\small] at (axis cs:95,-10.8) {minimum, most stable};
\node[font=\small,anchor=east] at (axis cs:238,6) {heavy: $f>0$};
\end{axis}\end{tikzpicture}"""


BE_DATA = [(2, 1.112), (3, 2.827), (4, 7.074), (6, 5.332), (7, 5.606), (9, 6.463), (10, 6.475), (11, 6.928),
           (12, 7.680), (14, 7.476), (16, 7.976), (19, 7.779), (20, 8.032), (23, 8.112), (24, 8.261), (27, 8.332),
           (28, 8.448), (32, 8.493), (35, 8.520), (40, 8.551), (45, 8.619), (48, 8.666), (52, 8.776), (56, 8.790),
           (58, 8.732), (62, 8.795), (70, 8.730), (80, 8.680), (90, 8.710), (100, 8.640), (107, 8.554),
           (120, 8.505), (130, 8.430), (140, 8.376), (150, 8.260), (160, 8.210), (165, 8.150), (180, 8.040),
           (197, 7.916), (208, 7.868), (220, 7.710), (232, 7.615), (238, 7.570)]


def _becurve():
    pts = " ".join(f"({a},{b})" for a, b in BE_DATA)
    return r"""
\begin{tikzpicture}[>=stealth]
\begin{axis}[width=9.6cm,height=5.8cm,""" + AXIS + r""",xmin=0,xmax=245,ymin=0,ymax=10.4,
 xlabel={mass number $A$},ylabel={$B/A$ (MeV)},xtick={0,20,56,100,140,200,238},ytick={0,2,4,6,7.6,8.8}]
\addplot[thick,teal!60!black,smooth,tension=0.4] coordinates {""" + pts + r"""};
\addplot[only marks,mark=*,mark size=1.3pt,red!50!black] coordinates {(4,7.074) (12,7.680) (16,7.976) (56,8.790) (238,7.570)};
\draw[gray,thin] (axis cs:4,7.07) -- (axis cs:14,5.3); \node[font=\small,anchor=west] at (axis cs:14,5.3) {$^4$He};
\draw[gray,thin] (axis cs:12,7.68) -- (axis cs:9,9.3); \node[font=\small,anchor=south] at (axis cs:9,9.3) {$^{12}$C};
\draw[gray,thin] (axis cs:16,7.98) -- (axis cs:30,6.4); \node[font=\small,anchor=west] at (axis cs:30,6.4) {$^{16}$O};
\node[font=\small,anchor=south] at (axis cs:60,8.95) {$^{56}$Fe, $8.8$};
\node[font=\small,anchor=north east] at (axis cs:242,7.4) {$^{238}$U, $7.6$};
\node[font=\small,anchor=west] at (axis cs:10,2.0) {$^2$H, $1.1$};
\draw[->,gray] (axis cs:10,2.0) -- (axis cs:3,1.2);
\draw[->,thick,gray] (axis cs:45,2.6) -- node[above,font=\small,sloped] {fusion} (axis cs:70,7.7);
\draw[->,thick,gray] (axis cs:225,5.4) -- node[above,font=\small] {fission} (axis cs:125,7.9);
\end{axis}\end{tikzpicture}"""


LOOP = r"""
\begin{tikzpicture}[>=stealth]
\draw[thick] (0,0) ellipse (2.2 and 0.7);
\draw[->,very thick,teal!60!black] (0.9,-0.65) -- (1.35,-0.56);
\fill[red!50!black] (0.6,-0.68) circle (0.1); \node[below] at (0.6,-0.75) {$q$};
\node[right,font=\small] at (1.4,-0.6) {$v$, current $i$};
\draw[dashed] (0,0) -- node[above,font=\small] {$r$} (-2.2,0);
\fill (0,0) circle (1.2pt);
\draw[->,very thick,violet] (0,0) -- (0,2.0); \node[right] at (0,1.95) {$\vec\mu,\ \vec\ell$};
\node[font=\small] at (-1.0,-1.25) {area $\pi r^2$};
\end{tikzpicture}"""

MULTIPOLE = r"""
\begin{tikzpicture}[>=stealth]
\draw[fill=red!15,draw=red!45!black] (0,0) circle (1.3);
\fill (0,0) circle (1.4pt); \node[below left] at (0,0) {$O$};
\draw[->,thick] (0,0) -- (0.9,0.65); \fill[red!50!black] (0.9,0.65) circle (0.07);
\node[above left] at (0.9,0.65) {$e$}; \node[below right,font=\small] at (0.5,0.35) {$\vec r\,'$};
\draw[->,thick] (0,0) -- (4.6,1.0); \fill (4.6,1.0) circle (0.06); \node[right] at (4.6,1.0) {$P$};
\node[below,font=\small] at (3.0,0.62) {$\vec r$};
\draw[dashed,gray] (0.9,0.65) -- node[above,font=\small,sloped] {$|\vec r-\vec r\,'|$} (4.6,1.0);
\draw (0.62,0.135) arc (12.3:35.8:0.63); \node[font=\small] at (0.95,0.33) {};
\node[font=\small] at (1.02,0.33) {$\theta$};
\end{tikzpicture}"""

SHAPES = r"""
\begin{tikzpicture}[>=stealth]
\foreach \x/\a/\b/\name/\q in {0/1.25/0.8/prolate/{Q>0},3.4/1/1/sphere/{Q=0},6.8/0.75/1.3/oblate/{Q<0}} {
  \draw[->,gray] (\x,-1.6) -- (\x,1.75); \node[gray,font=\small] at (\x+0.2,1.7) {$z$};
  \draw[thick,fill=red!15,draw=red!45!black] (\x,0) ellipse ({\b} and {\a});
  \node[font=\small] at (\x,-1.95) {\name}; \node[font=\small] at (\x,-2.4) {$\q$};}
\end{tikzpicture}"""


def _nnpotential():
    r = np.linspace(0.32, 3.5, 160)
    v = 1000 * np.exp(-r / 0.15) - 120 * np.exp(-r / 0.7)
    rc = np.linspace(0.5, 3.5, 60)
    return r"""
\begin{tikzpicture}
\begin{axis}[width=9.2cm,height=5.6cm,""" + AXIS + r""",axis x line=middle,xmin=0,xmax=3.6,ymin=-40,ymax=60,
 xlabel={$r$ (fm)},ylabel={$V$ (MeV)},xtick={0.5,1,2,3},ytick={-30,0,30},xlabel style={anchor=north west}]
\addplot[teal!60!black] coordinates {""" + _coords(r, np.clip(v, -50, 70)) + r"""};
\addplot[red!50!black,dashed] coordinates {""" + _coords(rc, 1.44 / rc) + r"""};
\node[font=\small,anchor=west] at (axis cs:0.55,45) {repulsive core};
\node[font=\small,anchor=north] at (axis cs:1.0,-31) {attractive well};
\node[font=\small,anchor=south] at (axis cs:2.9,9) {range $\approx2$--$3$ fm};
\end{axis}\end{tikzpicture}"""


YUKAWA = r"""
\begin{tikzpicture}[>=stealth,thick]
\draw[->] (0,0) -- (0,1.2); \draw[->] (0,1.2) -- (0,2.6);
\draw[->] (2.2,0) -- (2.2,1.8); \draw[->] (2.2,1.8) -- (2.2,2.6);
\draw[dashed,violet] (0,1.2) -- node[above,sloped,font=\small] {$\pi^-$} (2.2,1.8);
\node[below] at (0,0) {$n$}; \node[above] at (0,2.6) {$p$};
\node[below] at (2.2,0) {$p$}; \node[above] at (2.2,2.6) {$n$};
\draw[->] (4.6,0) -- (4.6,1.3); \draw[->] (4.6,1.3) -- (4.6,2.6);
\draw[->] (6.8,0) -- (6.8,1.3); \draw[->] (6.8,1.3) -- (6.8,2.6);
\draw[dashed,violet] (4.6,1.3) -- node[above,font=\small] {$\pi^0$} (6.8,1.3);
\node[below] at (4.6,0) {$p$}; \node[above] at (4.6,2.6) {$p$};
\node[below] at (6.8,0) {$p$}; \node[above] at (6.8,2.6) {$p$};
\draw[->,gray,thin] (-0.8,0) -- node[left,font=\small,gray] {time} (-0.8,2.4);
\end{tikzpicture}"""

SPHERE = r"""
\begin{tikzpicture}[>=stealth]
\draw[thick,dashed,gray] (0,0) circle (2.0); \node[gray,font=\small,anchor=south west] at (1.45,1.45) {final $R$};
\fill[red!20] (0,0) circle (1.2); \draw[thick,red!45!black] (0,0) circle (1.2);
\draw[thick,teal!60!black,fill=teal!20,even odd rule] (0,0) circle (1.45) (0,0) circle (1.2);
\draw[->] (0,0) -- node[below,font=\small] {$r$} (-1.2,0);
\node[font=\small] at (0.1,0.45) {$q(r)$};
\draw[<->,thin] (1.2,-0.1) -- (1.45,-0.1); \node[font=\small,anchor=west] at (1.5,-0.3) {$dr$};
\node[font=\small,teal!60!black] at (-0.25,-1.75) {shell $dq$};
\draw[->,thick,teal!60!black] (4.6,1.0) -- node[above,font=\small,sloped] {from infinity} (1.6,0.55);
\end{tikzpicture}"""


def _semfterms():
    a = np.linspace(8, 240, 150)
    z = _z0(a)
    surf = AS / a ** (1 / 3)
    coul = AC * z * (z - 1) / a ** (4 / 3)
    asym = AA * (a - 2 * z) ** 2 / a ** 2
    l1 = np.full_like(a, AV)
    l2 = l1 - surf
    l3 = l2 - coul
    l4 = l3 - asym
    return r"""
\begin{tikzpicture}
\begin{axis}[width=9.6cm,height=6cm,""" + AXIS + r""",xmin=0,xmax=245,ymin=0,ymax=17,
 xlabel={mass number $A$},ylabel={MeV per nucleon},ytick={0,4,8,12,15.5},xtick={0,50,100,150,200,240}]
\addplot[black] coordinates {""" + _coords(a, l1) + r"""};
\addplot[teal!60!black] coordinates {""" + _coords(a, l2) + r"""};
\addplot[red!50!black] coordinates {""" + _coords(a, l3) + r"""};
\addplot[violet,very thick] coordinates {""" + _coords(a, l4) + r"""};
\node[font=\small] at (axis cs:120,16.2) {volume $a_v$};
\node[font=\small,teal!60!black] at (axis cs:30,13.6) {surface};
\node[font=\small,red!50!black] at (axis cs:200,11.4) {Coulomb};
\node[font=\small] at (axis cs:205,8.7) {asymmetry};
\node[font=\small,violet] at (axis cs:120,6.6) {$B/A$ (what is left)};
\end{axis}\end{tikzpicture}"""


def _isobar_odd():
    gamma = 4 * AA / 27 + AC / 27 ** (1 / 3)
    z0 = _z0(27)
    zs = np.linspace(10.7, 15.2, 80)
    pts = [(z, gamma * (z - z0) ** 2) for z in (11, 12, 13, 14, 15)]
    names = {11: "Na", 12: "Mg", 13: "Al", 14: "Si", 15: "P"}
    marks = " ".join(f"({z},{m:.2f})" for z, m in pts)
    labels = "".join(rf"\node[font=\small,anchor={'east' if z == 15 else 'south east'}] at (axis cs:{z},{m:.2f}) {{{names[z]}}};" for z, m in pts)
    return r"""
\begin{tikzpicture}[>=stealth]
\begin{axis}[width=8.4cm,height=5.6cm,""" + AXIS + r""",xmin=10.5,xmax=15.5,ymin=-1,ymax=24,
 xlabel={$Z$},ylabel={mass $-$ lowest (MeV)},xtick={11,12,13,14,15},ytick={0,10,20}]
\addplot[gray] coordinates {""" + _coords(zs, gamma * (zs - z0) ** 2) + r"""};
\addplot[only marks,mark=*,mark size=2pt,teal!60!black] coordinates {""" + marks + r"""};
""" + labels + r"""
\draw[->,red!50!black,thick] (axis cs:11.1,8.6) -- node[left,font=\small] {$\beta^-$} (axis cs:11.9,2.2);
\draw[->,red!50!black,thick] (axis cs:13.9,6.0) -- node[right,font=\small] {$\beta^+$} (axis cs:13.15,1.2);
\node[font=\small] at (axis cs:13.3,15) {$A=27$, one parabola};
\end{axis}\end{tikzpicture}"""


# Measured atomic masses for A = 64 (u): Co, Ni, Cu, Zn, Ga.
A64 = {27: 63.935810, 28: 63.927966, 29: 63.929764, 30: 63.929142, 31: 63.936838}


def _isobar_even():
    rel = {z: (m - A64[28]) * 931.494 for z, m in A64.items()}
    odd = np.polyfit([27, 29, 31], [rel[27], rel[29], rel[31]], 2)
    even_c = odd[0]  # same curvature, fitted through the two even-even points
    even_b = (rel[30] - rel[28]) / 2 - even_c * (30 + 28)
    even_a = rel[28] - even_c * 28 ** 2 - even_b * 28
    zs = np.linspace(26.6, 31.4, 80)
    names = {27: "Co", 28: "Ni", 29: "Cu", 30: "Zn", 31: "Ga"}
    marks_odd = " ".join(f"({z},{rel[z]:.2f})" for z in (27, 29, 31))
    marks_even = " ".join(f"({z},{rel[z]:.2f})" for z in (28, 30))
    labels = "".join(rf"\node[font=\small,anchor=south] at (axis cs:{z},{rel[z] + 0.25:.2f}) {{{names[z]}}};" for z in rel)
    return r"""
\begin{tikzpicture}[>=stealth]
\begin{axis}[width=8.4cm,height=5.8cm,""" + AXIS + r""",xmin=26.5,xmax=31.5,ymin=-1.8,ymax=10.5,
 xlabel={$Z$},ylabel={mass $-$ mass of $^{64}$Ni (MeV)},xtick={27,28,29,30,31},ytick={0,2,4,6,8,10}]
\addplot[red!50!black] coordinates {""" + _coords(zs, np.polyval(odd, zs)) + r"""};
\addplot[teal!60!black] coordinates {""" + _coords(zs, even_a + even_b * zs + even_c * zs ** 2) + r"""};
\addplot[only marks,mark=square*,mark size=2pt,red!50!black] coordinates {""" + marks_odd + r"""};
\addplot[only marks,mark=*,mark size=2.2pt,teal!60!black] coordinates {""" + marks_even + r"""};
""" + labels + r"""
\draw[->,thick] (axis cs:29.08,1.55) -- node[below,font=\small] {$\beta^-$} (axis cs:29.85,1.15);
\draw[->,thick] (axis cs:28.92,1.55) -- node[below,font=\small] {$\beta^+$} (axis cs:28.15,0.15);
\node[font=\small,red!50!black,anchor=west] at (axis cs:29.3,6.2) {odd--odd};
\node[font=\small,teal!60!black,anchor=west] at (axis cs:26.65,-0.45) {even--even};
\end{axis}\end{tikzpicture}"""


def _nzline():
    a = np.linspace(2, 250, 150)
    z = _z0(a)
    nuclei = [("He", 2, 2), ("O", 8, 8), ("Ca", 20, 20), ("Fe", 26, 30), ("Sn", 50, 70), ("Pb", 82, 126), ("U", 92, 146)]
    marks = " ".join(f"({zz},{nn})" for _, zz, nn in nuclei)
    labels = "".join(rf"\node[font=\scriptsize,anchor=south east] at (axis cs:{zz},{nn}) {{$^{{{zz + nn}}}${name}}};"
                     for name, zz, nn in nuclei[2:])
    return r"""
\begin{tikzpicture}
\begin{axis}[width=8cm,height=7.2cm,""" + AXIS + r""",xmin=0,xmax=100,ymin=0,ymax=165,
 xlabel={proton number $Z$},ylabel={neutron number $N$},xtick={0,20,50,82},ytick={0,20,50,82,126}]
\addplot[gray,dashed] coordinates {(0,0) (100,100)};
\addplot[teal!60!black,very thick] coordinates {""" + _coords(z, a - z) + r"""};
\addplot[only marks,mark=*,mark size=1.6pt,red!50!black] coordinates {""" + marks + r"""};
""" + labels + r"""
\node[font=\small,gray,anchor=west] at (axis cs:72,66) {$N=Z$};
\node[font=\small,teal!60!black,anchor=west] at (axis cs:56,108) {line of stability};
\end{axis}\end{tikzpicture}"""


def _sn():
    o = [(7, 13.2), (8, 15.7), (9, 4.14)]
    ca1 = [(19, 13.3), (20, 15.7), (21, 8.4)]
    ca2 = [(27, 7.3), (28, 9.9), (29, 5.1)]
    def line(pts, colour, mark):
        return (r"\addplot[" + colour + r",thick,mark=" + mark + r",mark size=2pt] coordinates {"
                + " ".join(f"({n},{s})" for n, s in pts) + "};\n")
    return r"""
\begin{tikzpicture}
\begin{axis}[width=9.4cm,height=5.4cm,axis lines=left,tick label style={font=\small},label style={font=\small},
 xmin=5,xmax=31,ymin=0,ymax=18,xlabel={neutron number $N$ of the nucleus},ylabel={$S_n$ (MeV)},
 xtick={8,20,28},ytick={0,5,10,15}]
""" + line(o, "teal!60!black", "*") + line(ca1, "red!50!black", "square*") + line(ca2, "red!50!black", "square*") + r"""
\addplot[gray,dashed,thin] coordinates {(8,0) (8,17)}; \addplot[gray,dashed,thin] coordinates {(20,0) (20,17)};
\addplot[gray,dashed,thin] coordinates {(28,0) (28,17)};
\node[font=\small] at (axis cs:8,17.2) {8}; \node[font=\small] at (axis cs:20,17.2) {20}; \node[font=\small] at (axis cs:28,17.2) {28};
\node[font=\small,teal!60!black] at (axis cs:10.6,3.3) {O};
\node[font=\small,red!50!black] at (axis cs:22.6,7.4) {Ca}; \node[font=\small,red!50!black] at (axis cs:30.2,4.4) {Ca};
\end{axis}\end{tikzpicture}"""


def _wells():
    r = np.linspace(0, 1.6, 60)
    ws = -1 / (1 + np.exp((r - 1.0) / 0.08))
    ho = np.clip(-1 + 0.9 * r ** 2, -1, 0.35)
    return r"""
\begin{tikzpicture}
\begin{groupplot}[group style={group size=3 by 1,horizontal sep=0.9cm},width=4.6cm,height=4.1cm,
 axis lines=middle,xmin=0,xmax=1.75,ymin=-1.25,ymax=0.5,xtick=\empty,ytick=\empty,
 every axis plot/.style={very thick,no marks},xlabel={$r$},ylabel={$V$},
 title style={font=\small},label style={font=\small}]
\nextgroupplot[title={square well}]
\addplot[teal!60!black] coordinates {(0,-1) (1,-1) (1,0) (1.7,0)};
\node[font=\small,anchor=north] at (axis cs:1,-1.02) {$r_0$}; \node[font=\small,anchor=east] at (axis cs:0,-1) {$-V_0$};
\nextgroupplot[title={harmonic oscillator}]
\addplot[teal!60!black] coordinates {""" + _coords(r[r <= 1.17], ho[r <= 1.17]) + r"""};
\node[font=\small,anchor=east] at (axis cs:0,-1) {$-V_0$};
\nextgroupplot[title={Woods--Saxon}]
\addplot[teal!60!black] coordinates {""" + _coords(r, ws) + r"""};
\node[font=\small,anchor=north] at (axis cs:1,-1.02) {$R$}; \node[font=\small,anchor=east] at (axis cs:0,-1) {$-V_0$};
\end{groupplot}\end{tikzpicture}"""


# Shell model: (oscillator shell, label, 2j+1, energy for drawing). Energies are schematic but in the textbook order.
LEVELS = [
    (0, r"1s_{1/2}", 2, 0.0),
    (1, r"1p_{3/2}", 4, 1.4), (1, r"1p_{1/2}", 2, 1.9),
    (2, r"1d_{5/2}", 6, 3.3), (2, r"2s_{1/2}", 2, 3.8), (2, r"1d_{3/2}", 4, 4.3),
    (3, r"1f_{7/2}", 8, 5.7),
    (3, r"2p_{3/2}", 4, 7.1), (3, r"1f_{5/2}", 6, 7.6), (3, r"2p_{1/2}", 2, 8.1), (4, r"1g_{9/2}", 10, 8.6),
    (4, r"1g_{7/2}", 8, 10.0), (4, r"2d_{5/2}", 6, 10.5), (4, r"2d_{3/2}", 4, 11.0), (4, r"3s_{1/2}", 2, 11.5),
    (5, r"1h_{11/2}", 12, 12.0),
    (5, r"1h_{9/2}", 10, 13.4), (5, r"2f_{7/2}", 8, 13.9), (5, r"2f_{5/2}", 6, 14.4), (5, r"3p_{3/2}", 4, 14.9),
    (5, r"3p_{1/2}", 2, 15.4), (6, r"1i_{13/2}", 14, 15.9),
]
MAGIC_AFTER = {r"1s_{1/2}": 2, r"1p_{1/2}": 8, r"1d_{3/2}": 20, r"1f_{7/2}": 28, r"1g_{9/2}": 50, r"1h_{11/2}": 82,
               r"1i_{13/2}": 126}
HO = [(0, r"1s", 0.0, 2), (1, r"1p", 1.65, 8), (2, r"2s,1d", 3.8, 20), (3, r"2p,1f", 6.7, 40), (4, r"3s,2d,1g", 10.2, 70),
      (5, r"3p,2f,1h", 14.0, 112)]


def _levels():
    s = 0.58  # vertical scale
    out = [r"\begin{tikzpicture}[font=\scriptsize]"]
    out.append(r"\node[font=\small\bfseries] at (0.6,-0.9) {oscillator}; \node[font=\small\bfseries] at (4.6,-0.9) {with spin--orbit};")
    for _, name, e, total in HO:
        out.append(rf"\draw[thick] (0,{e * s:.2f}) -- (1.2,{e * s:.2f}); \node[anchor=east] at (0,{e * s:.2f}) {{${name}$}};"
                   rf"\node[anchor=west,gray] at (1.25,{e * s:.2f}) {{({total})}};")
    total = 0
    for shell, name, n, e in LEVELS:
        total += n
        y = e * s
        colour = "red!50!black" if "_{" in name and name.startswith(("1f_{7", "1g_{9", "1h_{11", "1i_{13")) else "teal!60!black"
        if shell < len(HO):  # 1i13/2 comes down from the next oscillator shell, off the top of the figure
            out.append(rf"\draw[gray!70,densely dotted] (1.9,{HO[shell][2] * s:.2f}) -- (3.4,{y:.2f});")
        out.append(rf"\draw[thick,{colour}] (3.4,{y:.2f}) -- (4.9,{y:.2f}); \node[anchor=west] at (4.95,{y:.2f}) {{${name}$}};"
                   rf"\node[anchor=west,gray] at (6.15,{y:.2f}) {{{n}}};")
        if name in MAGIC_AFTER:
            assert MAGIC_AFTER[name] == total, (name, total)
            out.append(rf"\node[anchor=west,draw=violet,thick,text=violet,inner sep=1.5pt,font=\small\bfseries] at (6.75,{y:.2f}) {{{total}}};")
    top = LEVELS[-1][3] * s + 0.7
    out.append(rf"\node[anchor=west,gray] at (6.05,{top:.2f}) {{$2j+1$}}; \node[anchor=west,violet,font=\scriptsize\bfseries] at (6.75,{top:.2f}) {{magic}};")
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


def _fill(levels, protons, neutrons, title):
    """Filling diagram: levels as lines, nucleons as dots, protons left and neutrons right."""
    out = [r"\begin{tikzpicture}[font=\small]"]
    out.append(rf"\node[font=\small\bfseries] at (1.3,-0.75) {{protons ({protons})}};"
               rf"\node[font=\small\bfseries] at (4.9,-0.75) {{neutrons ({neutrons})}};")
    for x0, count, colour in ((0, protons, "red!50!black"), (3.6, neutrons, "teal!60!black")):
        left = count
        for i, (name, cap) in enumerate(levels):
            y = 0.62 * i
            out.append(rf"\draw[thick] ({x0},{y}) -- ({x0 + 2.6},{y});")
            if x0 == 0:
                out.append(rf"\node[anchor=west] at (6.3,{y}) {{${name}$}};")
            put = min(cap, left)
            left -= put
            for k in range(put):
                x = x0 + 1.3 + (k - (cap - 1) / 2) * 0.26
                out.append(rf"\fill[{colour}] ({x:.2f},{y + 0.13:.2f}) circle (0.1);")
            if 0 < put < cap or (put == cap and put and False):
                pass
        assert left == 0
    out.append(rf"\node[font=\small] at (3.25,{0.62 * len(levels) + 0.1:.2f}) {{{title}}};")
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


FILL_LEVELS = [(r"1s_{1/2}", 2), (r"1p_{3/2}", 4), (r"1p_{1/2}", 2), (r"1d_{5/2}", 6)]
FILL_S33 = [(r"1s_{1/2}", 2), (r"1p_{3/2}", 4), (r"1p_{1/2}", 2), (r"1d_{5/2}", 6), (r"2s_{1/2}", 2), (r"1d_{3/2}", 4)]

SCHEMATICS = {
    "p-rutherford": RUTHERFORD,
    "p-force": FORCE,
    "p-packing": _packing(),
    "p-becurve": _becurve(),
    "p-loop": LOOP,
    "p-multipole": MULTIPOLE,
    "p-shapes": SHAPES,
    "p-nnpotential": _nnpotential(),
    "p-yukawa": YUKAWA,
    "p-sphere": SPHERE,
    "p-semfterms": _semfterms(),
    "p-isobar-odd": _isobar_odd(),
    "p-isobar-even": _isobar_even(),
    "p-nzline": _nzline(),
    "p-sn": _sn(),
    "p-wells": _wells(),
    "p-levels": _levels(),
    "p-fill": _fill(FILL_LEVELS, 6, 7, r"$^{13}_{\ 6}$C$_7$"),
    "p-fill-s33": _fill(FILL_S33, 16, 17, r"$^{33}_{16}$S$_{17}$"),
    "p-fill-n14": _fill(FILL_LEVELS, 7, 7, r"$^{14}_{\ 7}$N$_7$"),
}


def tikz(name):
    return SCHEMATICS[name]
