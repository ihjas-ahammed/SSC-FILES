"""Exact line figures (TikZ/pgfplots) for the Day 3 special readings.

These are the figures a student may need to redraw in an exam or read values from:
Bragg geometry, the diffractometer, peak shapes, the Rietveld plot and the
Williamson-Hall plot. A name listed in SCHEMATICS replaces an image panel.
The curves are computed here from the numbers used in the readings.
"""
import math

import numpy as np

LAM, K = 0.15406, 0.9


def _coords(xs, ys, fmt="{:.3f}"):
    return " ".join(f"({x:.3f},{fmt.format(y)})" for x, y in zip(xs, ys))


def _gauss(x, h):
    return np.exp(-4 * math.log(2) * x**2 / h**2)


def _lorentz(x, h):
    return 1 / (1 + 4 * x**2 / h**2)


BRAGG = r"""
\begin{tikzpicture}[scale=1.05,>=stealth]
\foreach \y in {0,-1.2} {\draw[gray!60] (-0.4,\y) -- (6.4,\y);
  \foreach \x in {0,1,...,6} \fill[black!70] (\x,\y) circle (2.6pt);}
\coordinate (O) at (3,0); \coordinate (P) at (3,-1.2);
\draw[->,thick,teal!70!black] ($(O)+(-2.6,1.5)$) -- (O);
\draw[->,thick,teal!70!black] (O) -- ($(O)+(2.6,1.5)$);
\draw[->,thick,red!50!black] ($(P)+(-3.2,1.848)$) -- (P);
\draw[->,thick,red!50!black] (P) -- ($(P)+(3.2,1.848)$);
\draw[dashed] (O) -- ($(P)+(-0.520,0.300)$) node[left=1pt] {$M$};
\draw[dashed] (O) -- ($(P)+(0.520,0.300)$) node[right=1pt] {$N$};
\draw[<->] (6.75,0) -- node[right] {$d$} (6.75,-1.2);
\draw ($(O)+(-0.8,0)$) arc (180:150:0.8); \node at ($(O)+(-1.05,0.2)$) {$\theta$};
\node[above=2pt] at (O) {$O$}; \node[below=3pt] at (P) {$P$};
\end{tikzpicture}"""

DIFFRACTOMETER = r"""
\begin{tikzpicture}[scale=1,>=stealth]
\draw[dashed,gray] (0,0) circle (2.6);
\draw[fill=gray!25] (-4.3,-0.35) rectangle (-3.2,0.35); \node[below] at (-3.75,-0.4) {X-ray tube};
\draw[->,thick,teal!70!black] (-3.2,0) -- (0,0);
\draw[gray,densely dotted] (0,0) -- (3.2,0);
\begin{scope}[rotate=20]\draw[fill=red!40!black] (-0.75,-0.07) rectangle (0.75,0.07);\end{scope}
\node[below right] at (0.5,-0.25) {sample};
\draw[->,thick,red!50!black] (0,0) -- (40:2.45);
\begin{scope}[shift={(40:2.6)},rotate=40]\draw[fill=gray!25] (-0.15,-0.3) rectangle (0.45,0.3);\end{scope}
\node at (40:3.45) {detector};
\draw (0:1.2) arc (0:40:1.2); \node at (20:1.5) {$2\theta$};
\draw (200:1.0) arc (200:180:1.0); \node at (190:1.3) {$\theta$};
\draw[->,gray] (-35:3.0) arc (-35:-5:3.0); \node[right,gray] at (-25:3.05) {detector turns};
\end{tikzpicture}"""


def _profiles():
    x = np.linspace(-2.6, 2.6, 241)
    g, l = _gauss(x, 1), _lorentz(x, 1)
    pv = 0.5 * g + 0.5 * l
    return r"""
\begin{tikzpicture}[>=stealth]
\begin{axis}[width=9cm,height=5.2cm,axis lines=left,xmin=-2.7,xmax=2.7,ymin=0,ymax=1.12,
  xlabel={$x/H$},ylabel={$\phi/\phi_{\max}$},xtick={-2,-1,-0.5,0,0.5,1,2},ytick={0,0.5,1},
  every axis plot/.style={thick,no marks},tick label style={font=\small},label style={font=\small}]
\addplot[teal!70!black] coordinates {""" + _coords(x, g) + r"""};
\addplot[red!50!black] coordinates {""" + _coords(x, l) + r"""};
\addplot[black,dashed] coordinates {""" + _coords(x, pv) + r"""};
\draw[<->,thin] (axis cs:-0.5,0.5) -- node[above,font=\small] {$H$} (axis cs:0.5,0.5);
\draw[gray,densely dotted] (axis cs:-2.7,0.5) -- (axis cs:2.7,0.5);
\node[font=\small,teal!70!black] at (axis cs:1.72,0.2) {Gaussian};
\node[font=\small,red!50!black] at (axis cs:1.9,0.36) {Lorentzian};
\end{axis}\end{tikzpicture}"""


def _rietveld():
    rng = np.random.default_rng(3)
    peaks = [(28.55, 100), (33.08, 30), (47.48, 52), (56.33, 40), (59.09, 8), (69.40, 7), (76.70, 15), (79.07, 8)]
    x = np.arange(25, 82.001, 0.1)

    def pv(c, h):
        gauss = math.sqrt(4 * math.log(2)) / (h * math.sqrt(math.pi)) * _gauss(x - c, h)
        lor = 2 / (math.pi * h) * _lorentz(x - c, h)
        return 0.5 * gauss + 0.5 * lor

    calc = 60 - 0.25 * (x - 25) + sum(i * 12 * pv(c, 0.35 + 0.004 * (c - 25)) for c, i in peaks)
    obs = rng.poisson(calc).astype(float)
    diff = obs - calc - 300
    ticks = "".join(rf"\draw[thick,teal!70!black] (axis cs:{c},-110) -- (axis cs:{c},-200);" for c, _ in peaks)
    return r"""
\begin{tikzpicture}
\begin{axis}[width=12cm,height=6.4cm,axis lines=left,xmin=25,xmax=82,ymin=-650,ymax=2700,
  xlabel={$2\theta$ (deg)},ylabel={counts},ytick=\empty,tick label style={font=\small},label style={font=\small}]
\addplot[only marks,mark=o,mark size=0.9pt,gray!70!black] coordinates {""" + _coords(x[::2], obs[::2], "{:.0f}") + r"""};
\addplot[thick,red!50!black,no marks] coordinates {""" + _coords(x, calc, "{:.1f}") + r"""};
\addplot[thin,blue!50!black,no marks] coordinates {""" + _coords(x, diff, "{:.1f}") + r"""};
""" + ticks + r"""
\node[font=\small,anchor=west] at (axis cs:62,2300) {$\circ$ observed $y_i$};
\node[font=\small,anchor=west,red!50!black] at (axis cs:62,2000) {--- calculated $y_{ci}$};
\node[font=\small,anchor=west,teal!70!black] at (axis cs:62,1700) {$|$ reflections $2\theta_K$};
\node[font=\small,anchor=west,blue!50!black] at (axis cs:62,1400) {--- difference $y_i-y_{ci}$};
\end{axis}\end{tikzpicture}"""


def _caglioti():
    tt = np.linspace(10, 140, 131)
    t = np.tan(np.radians(tt / 2))
    h = np.sqrt(0.020 * t**2 - 0.010 * t + 0.008)
    return r"""
\begin{tikzpicture}
\begin{axis}[width=6.2cm,height=4.6cm,axis lines=left,xmin=0,xmax=145,ymin=0,ymax=0.32,
  xlabel={$2\theta$ (deg)},ylabel={$H$ (deg)},xtick={40,100},ytick={0.084,0.156},
  yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=3},tick label style={font=\scriptsize},label style={font=\scriptsize}]
\addplot[thick,red!50!black,no marks] coordinates {""" + _coords(tt, h) + r"""};
\addplot[only marks,mark=*,mark size=1.6pt,teal!70!black] coordinates {(40,0.0837) (100,0.1565)};
\draw[densely dotted] (axis cs:40,0) -- (axis cs:40,0.0837) -- (axis cs:0,0.0837);
\draw[densely dotted] (axis cs:100,0) -- (axis cs:100,0.1565) -- (axis cs:0,0.1565);
\end{axis}\end{tikzpicture}"""


FCC = r"""
\begin{tikzpicture}[scale=1.5,x={(1cm,0cm)},y={(0.45cm,0.32cm)},z={(0cm,1cm)}]
\draw[gray] (0,0,0)--(1,0,0)--(1,1,0)--(0,1,0)--cycle; \draw[gray] (0,0,1)--(1,0,1)--(1,1,1)--(0,1,1)--cycle;
\foreach \x/\y in {0/0,1/0,1/1,0/1} \draw[gray] (\x,\y,0)--(\x,\y,1);
\foreach \p in {(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)} \draw[fill=white] \p circle (1.6pt);
\foreach \p in {(.5,.5,1),(.5,0,.5),(1,.5,.5),(0,.5,.5),(.5,1,.5),(.5,.5,0)} \draw[fill=white] \p circle (1.6pt);
\fill[red!50!black] (0,0,0) circle (2.2pt); \fill[red!50!black] (.5,.5,0) circle (2.2pt);
\fill[red!50!black] (.5,0,.5) circle (2.2pt); \fill[red!50!black] (0,.5,.5) circle (2.2pt);
\end{tikzpicture}"""


def _zero():
    x = np.linspace(47.0, 47.65, 131)
    true = _gauss(x - 47.30, 0.12)
    rec = _gauss(x - 47.35, 0.12)
    return r"""
\begin{tikzpicture}[>=stealth]
\begin{axis}[width=6.2cm,height=4.4cm,axis lines=left,xmin=47.0,xmax=47.65,ymin=0,ymax=1.3,
  xlabel={$2\theta$ (deg)},ytick=\empty,xtick={47.1,47.3,47.5},
  xticklabel style={/pgf/number format/fixed,/pgf/number format/precision=2,font=\scriptsize},label style={font=\scriptsize}]
\addplot[thick,dashed,teal!70!black,no marks] coordinates {""" + _coords(x, true) + r"""};
\addplot[thick,red!50!black,no marks] coordinates {""" + _coords(x, rec) + r"""};
\draw[->] (axis cs:47.30,1.12) -- node[above,font=\scriptsize] {$Z=+0.05^\circ$} (axis cs:47.35,1.12);
\node[font=\scriptsize,teal!70!black,align=center] at (axis cs:47.11,0.8) {true\\$47.30^\circ$};
\node[font=\scriptsize,red!50!black,align=center] at (axis cs:47.54,0.8) {recorded\\$47.35^\circ$};
\end{axis}\end{tikzpicture}"""


def _strainpeaks():
    x = np.linspace(-2.6, 2.6, 241)
    parts = [_gauss(x - c, 0.7) for c in (-1.3, 0.0, 1.3)]
    weights = (0.6, 1.0, 0.6)
    envelope = sum(w * p for w, p in zip(weights, parts))
    lines = "".join(
        r"\addplot[thin,teal!70!black,no marks] coordinates {" + _coords(x, w * p) + "};" for w, p in zip(weights, parts)
    )
    return r"""
\begin{tikzpicture}[>=stealth]
\begin{axis}[width=9cm,height=4.3cm,axis lines=left,xmin=-2.7,xmax=2.7,ymin=0,ymax=1.6,
  xlabel={$2\theta$},ytick=\empty,xtick=\empty,label style={font=\small}]
""" + lines + r"""
\addplot[very thick,red!50!black,no marks] coordinates {""" + _coords(x, envelope) + r"""};
\node[font=\scriptsize,teal!70!black] at (axis cs:-1.3,0.7) {$d(1+\varepsilon)$};
\node[font=\scriptsize,teal!70!black] at (axis cs:0,1.08) {$d$};
\node[font=\scriptsize,teal!70!black] at (axis cs:1.3,0.7) {$d(1-\varepsilon)$};
\draw[<->] (axis cs:-1.3,1.38) -- node[above,font=\small] {$\approx4\varepsilon\tan\theta$} (axis cs:1.3,1.38);
\end{axis}\end{tikzpicture}"""


def _cross():
    tt = np.linspace(10, 140, 131)
    th = np.radians(tt / 2)
    size = np.degrees(K * LAM / (30 * np.cos(th)))
    strain = np.degrees(4 * 2.5e-3 * np.tan(th))
    return r"""
\begin{tikzpicture}
\begin{axis}[width=6.4cm,height=4.8cm,axis lines=left,xmin=0,xmax=145,ymin=0,ymax=1.2,
  xlabel={$2\theta$ (deg)},ylabel={width (deg)},xtick={0,55.1,140},
  xticklabel style={/pgf/number format/fixed,font=\scriptsize},yticklabel style={font=\scriptsize},label style={font=\scriptsize}]
\addplot[thick,teal!70!black,no marks] coordinates {""" + _coords(tt, size) + r"""};
\addplot[thick,red!50!black,no marks] coordinates {""" + _coords(tt, strain) + r"""};
\draw[densely dotted] (axis cs:55.1,0) -- (axis cs:55.1,0.33);
\node[font=\scriptsize,teal!70!black,anchor=west] at (axis cs:5,0.58) {size $\beta_D$};
\node[font=\scriptsize,red!50!black,anchor=east] at (axis cs:106,0.98) {strain $\beta_\varepsilon$};
\end{axis}\end{tikzpicture}"""


def _wh():
    tt = np.array([28.55, 33.08, 47.48, 56.33, 69.40])
    beta = np.array([0.829, 0.861, 0.975, 1.058, 1.202])
    th = np.radians(tt / 2)
    x, y = 4 * np.sin(th), np.radians(beta) * np.cos(th) * 1e3
    m, c = np.polyfit(x, y, 1)
    line = np.array([0, 2.6])
    return r"""
\begin{tikzpicture}[>=stealth]
\begin{axis}[width=9cm,height=4.7cm,axis lines=left,xmin=0,xmax=2.95,ymin=10,ymax=18.5,xtick={0,0.5,1,1.5,2,2.5},
  xlabel={$4\sin\theta$},ylabel={$\beta\cos\theta$ ($10^{-3}$ rad)},tick label style={font=\small},label style={font=\small},
  axis y discontinuity=crunch]
\addplot[thick,red!50!black,no marks] coordinates {""" + _coords(line, m * line + c) + r"""};
\addplot[only marks,mark=*,mark size=2pt,teal!70!black] coordinates {""" + _coords(x, y) + r"""};
\draw[->] (axis cs:0.45,10.75) -- (axis cs:0.03,""" + f"{c - 0.05:.2f}" + r""");
\node[font=\small,anchor=west] at (axis cs:0.45,10.75) {intercept $c=11.56\times10^{-3}=K\lambda/D$};
\draw[densely dotted] (axis cs:1.0,""" + f"{m * 1.0 + c:.3f}" + r""") -- (axis cs:2.0,""" + f"{m * 1.0 + c:.3f}" + r""") -- (axis cs:2.0,""" + f"{m * 2.0 + c:.3f}" + r""");
\node[font=\small,anchor=north] at (axis cs:1.5,""" + f"{m * 1.0 + c:.3f}" + r""") {$\Delta x=1$};
\node[font=\small,anchor=west] at (axis cs:2.03,""" + f"{m * 1.5 + c:.3f}" + r""") {$\Delta y=2.50$};
\node[font=\small,anchor=west] at (axis cs:0.1,17.6) {slope $=\varepsilon=2.50\times10^{-3}$};
\end{axis}\end{tikzpicture}"""


SCHEMATICS = {
    "wbragg": BRAGG,
    "wdiffractometer": DIFFRACTOMETER,
    "wprofiles": _profiles(),
    "wrietveld": _rietveld(),
    "x-caglioti": _caglioti(),
    "x-fcc": FCC,
    "x-zero": _zero(),
    "wstrainpeaks": _strainpeaks(),
    "x-cross": _cross(),
    "wwh": _wh(),
}


def tikz(name):
    return SCHEMATICS[name]
