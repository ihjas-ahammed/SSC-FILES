"""Exact teaching figures of the Week 3 review (TikZ, compiled with xelatex) -> diagrams/<name>.pdf.

Every figure here has values, curves or labels that must be exact, so none of them is a generated image.
Run: python3 make_figs.py            (all)
     python3 make_figs.py fig-x4      (only the named ones)
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "diagrams"

HEAD = r"""\documentclass[border=4pt]{standalone}
\usepackage{fontspec}
\usepackage{unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,ItalicFont=*-Italic,BoldItalicFont=*-BoldItalic]
\setmathfont{LibertinusMath-Regular.otf}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,calc}
\definecolor{pru}{HTML}{1B3A5C}\definecolor{cy}{HTML}{2A8FA8}\definecolor{ver}{HTML}{C8462B}
\definecolor{och}{HTML}{B9862A}\definecolor{gr}{HTML}{8A94A0}
% the quantity colours of the Just look boxes: the light values of --qa, --qb, --qc in build_review_app.py
\definecolor{qa}{HTML}{1B4F8A}\definecolor{qb}{HTML}{B03A1E}\definecolor{qc}{HTML}{7B2F8E}
\begin{document}
"""

F = {}

# convex curve: every chord lies above the graph
F["fig-chord"] = r"""
\begin{tikzpicture}[x=1.15cm,y=0.55cm,>=Stealth]
\draw[gr,->] (-2.4,0) -- (2.6,0) node[right,black] {$x$};
\draw[gr,->] (0,-0.4) -- (0,5.2) node[above,black] {$y$};
\draw[pru,very thick,domain=-2.2:2.2,samples=80] plot (\x,{\x*\x});
\fill[ver] (-1.6,2.56) circle (2.2pt) node[left=2pt] {$(a,f(a))$};
\fill[ver] (2,4) circle (2.2pt) node[right=2pt] {$(b,f(b))$};
\draw[ver,thick] (-1.6,2.56) -- (2,4);
\node[ver,above] at (0.2,3.28) {chord};
\draw[cy,dashed] (0.2,0.04) -- (0.2,3.28);
\fill[cy] (0.2,0.04) circle (1.8pt);
\node[cy,right] at (0.22,1.3) {gap $>0$};
\node[pru,below right] at (1.1,1.2) {$f(x)=x^{2}$};
\end{tikzpicture}
"""

# x^4 is flat at 0 (f''(0)=0) and still has its minimum there
F["fig-x4"] = r"""
\begin{tikzpicture}[x=2.2cm,y=1.6cm,>=Stealth]
\draw[gr,->] (-1.3,0) -- (1.35,0) node[right,black] {$x$};
\draw[gr,->] (0,-0.15) -- (0,1.55) node[above,black] {$y$};
\draw[cy,thick,domain=-1.2:1.2,samples=80] plot (\x,{\x*\x});
\draw[pru,very thick,domain=-1.11:1.11,samples=120] plot (\x,{\x*\x*\x*\x});
\node[cy,left] at (-1.18,1.38) {$x^{2}$};
\node[pru,right] at (1.1,1.45) {$x^{4}$};
\fill[ver] (0,0) circle (2.2pt);
\node[ver,below right] at (0.02,-0.02) {min at $0$};
\foreach \x/\v in {-1/1,-0.5/0.0625,0.5/0.0625,1/1} \fill[pru] (\x,\v) circle (1.3pt);
\node[pru,font=\small,right] at (0.55,0.16) {$(0.5,\,0.0625)$};
\end{tikzpicture}
"""

# e^x: f''>0 everywhere, the values fall towards 0 on the left and never reach it
F["fig-exp-nomin"] = r"""
\begin{tikzpicture}[x=0.75cm,y=0.9cm,>=Stealth]
\draw[gr,->] (-5.2,0) -- (2.2,0) node[right,black] {$x$};
\draw[gr,->] (0,-0.3) -- (0,4.3) node[above,black] {$y$};
\draw[ver,dashed] (-5.2,0.06) -- (2,0.06);
\node[ver,below,font=\small] at (-3.2,0) {$y=0$ is approached, never reached};
\draw[pru,very thick,domain=-5:1.4,samples=80] plot (\x,{exp(\x)});
\node[pru,right] at (1.2,3.9) {$e^{x}$};
\fill[cy] (0,1) circle (2pt) node[left,font=\small] {$(0,1)$};
\end{tikzpicture}
"""

# local is not global: f(x)=x^3-12x+1
F["fig-local-global"] = r"""
\begin{tikzpicture}[x=0.62cm,y=0.042cm,>=Stealth]
\draw[gr,->] (-5.6,0) -- (5,0) node[right,black] {$x$};
\draw[gr,->] (0,-72) -- (0,42) node[above,black] {$y$};
\draw[pru,very thick,domain=-5.2:4.4,samples=120] plot (\x,{\x*\x*\x-12*\x+1});
\fill[ver] (2,-15) circle (2.4pt) node[below right=1pt,font=\small] {local min $(2,-15)$};
\fill[cy] (-2,17) circle (2.2pt) node[above=2pt,font=\small] {local max $(-2,17)$};
\fill[och] (-5,-64) circle (2.4pt) node[right=3pt,font=\small] {$(-5,-64)$ is lower};
\node[pru,font=\small] at (3.7,40) {$x^{3}-12x+1$};
\end{tikzpicture}
"""

# the minimum points are x=±1, the minimum values are f=-1
F["fig-points-values"] = r"""
\begin{tikzpicture}[x=1.7cm,y=1.25cm,>=Stealth]
\draw[gr,->] (-1.75,0) -- (1.8,0) node[right,black] {$x$};
\draw[gr,->] (0,-1.45) -- (0,1.6) node[above,black] {$y$};
\draw[pru,very thick,domain=-1.58:1.58,samples=140] plot (\x,{\x*\x*\x*\x-2*\x*\x});
\draw[ver,dashed] (-1,0) -- (-1,-1) -- (0,-1) -- (1,-1) -- (1,0);
\fill[ver] (-1,-1) circle (2.2pt); \fill[ver] (1,-1) circle (2.2pt);
\fill[cy] (-1,0) circle (2pt) node[above,font=\small] {$x=-1$};
\fill[cy] (1,0) circle (2pt) node[above,font=\small] {$x=1$};
\node[och,left,font=\small] at (0,-1) {$f=-1$};
\node[cy,font=\small,align=center] at (0,-1.35) {points: on the $x$-axis \quad values: on the $y$-axis};
\node[pru,font=\small] at (1.45,1.35) {$x^{4}-2x^{2}$};
\end{tikzpicture}
"""

# a corner at a seam: left slope and right slope differ
F["fig-corner"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm,>=Stealth]
\draw[gr,->] (-2.6,0) -- (2.8,0) node[right,black] {$x$};
\draw[gr,->] (0,-0.3) -- (0,2.7) node[above,black] {$y$};
\draw[pru,very thick] (-2.2,2.2) -- (0,0);
\draw[pru,very thick,domain=0:2.4,samples=40] plot (\x,{0.4*\x});
\fill[ver] (0,0) circle (2.3pt);
\draw[cy,thick,->] (-1.6,1.6) -- (-0.9,0.9);
\node[cy,left,font=\small,align=right] at (-1.25,1.05) {left slope\\ $f'_{-}(0)=-1$};
\draw[och,thick,->] (1.2,0.48) -- (2.0,0.8);
\node[och,below,font=\small,align=center] at (1.75,0.45) {right slope\\ $f'_{+}(0)=0.4$};
\node[ver,below,font=\small] at (0,-0.05) {corner};
\end{tikzpicture}
"""

# a smooth seam: equal values and equal slopes
F["fig-smooth-seam"] = r"""
\begin{tikzpicture}[x=1.2cm,y=1.2cm,>=Stealth]
\draw[gr,->] (-2.4,0) -- (2.6,0) node[right,black] {$x$};
\draw[gr,->] (0,-0.3) -- (0,2.6) node[above,black] {$y$};
\draw[cy,very thick,domain=-2.2:1,samples=60] plot (\x,{0.25*\x*\x+1});
\draw[pru,very thick,domain=1:2.4,samples=20] plot (\x,{0.5*\x+0.75});
\draw[och,dashed] (0.2,0.85) -- (1.9,1.7);
\fill[ver] (1,1.25) circle (2.3pt);
\draw[ver,thin] (1,1.25) -- (0.6,2.3); \node[ver,above,font=\small] at (0.6,2.3) {value $1.25$ from both sides};
\node[och,below right,font=\small] at (1.1,1.05) {slope $0.5$ from both sides};
\node[cy,below,font=\small] at (-1.7,1.6) {$\tfrac14x^{2}+1$};
\node[pru,right,font=\small] at (2.3,1.95) {$\tfrac12x+\tfrac34$};
\end{tikzpicture}
"""

# deviations from the mean cancel: values 2, 4, 9, mean 5
F["fig-deviations"] = r"""
\begin{tikzpicture}[x=0.72cm,y=1cm,>=Stealth]
\draw[gr,thick] (0.5,0) -- (10.5,0);
\foreach \t in {1,...,10} \draw[gr] (\t,0.08) -- (\t,-0.08) node[below,black,font=\small] {\t};
\draw[qb,very thick] (5,-0.02) -- (5,1.45); \node[qb,above] at (5,1.45) {mean $5$};
\draw[qa,very thick,->] (5,0.35) -- (2,0.35); \node[qa,above] at (3.3,0.35) {$-3$};
\draw[qa,very thick,->] (5,1.05) -- (4,1.05); \node[qa,left] at (4,1.05) {$-1$};
\draw[qa,very thick,->] (5,0.35) -- (9,0.35); \node[qa,above] at (7,0.35) {$+4$};
\fill[qa] (2,0) circle (2.8pt); \fill[qa] (4,0) circle (2.8pt); \fill[qa] (9,0) circle (2.8pt);
\node at (5.5,-0.95) {$-3-1+4=0$};
\end{tikzpicture}
"""


# two "lowest" points x1, x2 at the same height m: the flat chord between them is at height m,
# and a strictly convex curve lies strictly below its chord, so the midpoint is lower than m
F["fig-two-min"] = r"""
\begin{tikzpicture}[x=1.3cm,y=0.75cm,>=Stealth]
\draw[gr,->] (-2.3,0) -- (2.5,0) node[right,black] {$x$};
\draw[gr,->] (0,-0.3) -- (0,4.6) node[above,black] {$y$};
\draw[pru,very thick,domain=-2:2,samples=80] plot (\x,{0.5*\x*\x+1});
\draw[ver,thick] (-1.6,2.28) -- (1.6,2.28);
\fill[ver] (-1.6,2.28) circle (2.2pt); \fill[ver] (1.6,2.28) circle (2.2pt);
\draw[gr,dotted] (-1.6,2.28) -- (-1.6,0) node[below,black,font=\small] {$x_1$};
\draw[gr,dotted] (1.6,2.28) -- (1.6,0) node[below,black,font=\small] {$x_2$};
\node[ver,above,font=\small] at (0,2.32) {chord at height $m$};
\draw[cy,dashed] (0,2.28) -- (0,1);
\fill[cy] (0,1) circle (2pt);
\node[cy,right,font=\small] at (0.05,0.62) {midpoint value $<m$};
\node[pru,font=\small] at (2.1,3.4) {$f$};
\end{tikzpicture}
"""

# A \ B is empty exactly when A lies inside B
F["fig-subset"] = r"""
\begin{tikzpicture}
\draw[qb,very thick] (0,0) circle (1.25); \draw[qa,very thick,fill=qa!12] (-0.2,-0.1) circle (0.62);
\node[qa] at (-0.2,-0.1) {$A$}; \node[qb] at (0.78,0.5) {$B$};
\node at (0,-1.62) {$A\setminus B=\emptyset$};
\begin{scope}[xshift=3.5cm]
\fill[qa!45] (-0.75,0) circle (0.85); \fill[white] (0.55,0) circle (1.0);
\begin{scope}\clip (-0.75,0) circle (0.85); \fill[qa!12] (0.55,0) circle (1.0);\end{scope}
\draw[qa,very thick] (-0.75,0) circle (0.85); \draw[qb,very thick] (0.55,0) circle (1.0);
\node[qa] at (-1.05,0) {$A$}; \node[qb] at (0.85,0) {$B$};
\node at (-0.1,-1.62) {$A\setminus B$ is the dark part};
\end{scope}
\end{tikzpicture}
"""

# the dot product with a unit vector q1 reads the part of v along q1 (q1=(0.6,0.8), q2=(-0.8,0.6), v=2.5 q1+1.5 q2)
F["fig-dot-picks"] = r"""
\begin{tikzpicture}[x=1.15cm,y=1.15cm,>=Stealth]
\coordinate (O) at (0,0); \coordinate (P) at (1.5,2.0); \coordinate (Q) at (-1.2,0.9); \coordinate (V) at (0.3,2.9);
\draw[gr,dashed] (P) -- (V) -- (Q);
\draw[qb,line width=2.2pt] (O) -- (P); \draw[qb,line width=2.2pt] (O) -- (Q);
\draw[black,very thick,->] (O) -- (V) node[above] {$c_1q_1+c_2q_2$};
\draw[qa,line width=2.2pt,->] (O) -- (0.6,0.8) node[below right=-1pt] {$q_1$};
\draw[qa,line width=2.2pt,->] (O) -- (-0.8,0.6) node[below left=-1pt] {$q_2$};
\draw[gr] ($(P)!0.09!(O)$) -- ++($0.18*(-0.8,0.6)$) -- ++($0.18*(0.6,0.8)$);
\node[qb,right] at (1.2,1.45) {part $c_1$}; \node[qb,left] at (-1.1,1.05) {part $c_2$};
\end{tikzpicture}
"""

# the standard pair turned by 30 degrees
F["fig-turned"] = r"""
\begin{tikzpicture}[x=2.5cm,y=2.5cm,>=Stealth]
\draw[gr,->] (-0.75,0) -- (1.25,0) node[right,black] {$x$}; \draw[gr,->] (0,-0.12) -- (0,1.2) node[above,black] {$y$};
\draw[gr,dotted] (1,0) arc (0:125:1);
\draw[qa,line width=2pt] (0,0) -- (0.866,0); \node[qa,below] at (0.45,0) {$\cos\theta$};
\draw[qb,line width=2pt] (0.866,0) -- (0.866,0.5); \node[qb,right] at (0.9,0.22) {$\sin\theta$};
\draw[qb,line width=2pt] (0,0) -- (-0.5,0); \node[qb,below] at (-0.3,0) {$-\sin\theta$};
\draw[qa,line width=2pt] (-0.5,0) -- (-0.5,0.866); \node[qa,left] at (-0.5,0.4) {$\cos\theta$};
\draw[black,very thick,->] (0,0) -- (0.866,0.5) node[above right=-2pt] {$q_1$};
\draw[black,very thick,->] (0,0) -- (-0.5,0.866) node[above left=-2pt] {$q_2$};
\draw (0.3,0) arc (0:30:0.3); \node at (0.4,0.11) {$\theta$};
\draw[gr] (0.0953,0.055) -- (0.0403,0.1503) -- (-0.055,0.0953);
\end{tikzpicture}
"""

# z = (x - 5)/2.944 for the values 2, 4, 9
F["fig-zshift"] = r"""
\begin{tikzpicture}[x=0.72cm,y=1cm,>=Stealth]
\draw[gr,thick] (1,0) -- (10,0);
\foreach \x in {2,4,9} {\fill[qa] (\x,0) circle (2.8pt); \draw[gr,->] (\x,-0.12) -- (\x,-1.5);}
\node[qa,above=3pt] at (2,0) {$2$}; \node[qa,above=3pt] at (4,0) {$4$}; \node[qa,above=3pt] at (9,0) {$9$};
\draw[qb,very thick] (5,-0.2) -- (5,0.45); \node[qb,above] at (5,0.45) {mean $5$};
\draw[qb,<->,very thick] (5,0.28) -- (7.944,0.28); \node[qb,above] at (6.9,0.28) {$\sigma\approx2.94$};
\draw[gr,thick] (1,-1.7) -- (10,-1.7);
\foreach \x/\z in {2/-1.02,4/-0.34,9/1.36} {\fill[qc] (\x,-1.7) circle (2.8pt); \node[qc,above right=0pt,font=\small] at (\x,-1.7) {$\z$};}
\foreach \x/\z in {2.056/-1,5/0,7.944/1} \draw[black] (\x,-1.62) -- (\x,-1.78) node[below] {$\z$};
\node[qc,right] at (10,-1.7) {$z$}; \node[qa,right] at (10,0) {$x$};
\end{tikzpicture}
"""

# the tangent of x^2 at 1 is 2y-1: 9 against 5 at y=3, 1 against -3 at y=-1
F["fig-tangent-below"] = r"""
\begin{tikzpicture}[x=1.15cm,y=0.42cm,>=Stealth]
\draw[gr,->] (-1.7,0) -- (3.7,0) node[right,black] {$y$}; \draw[gr,->] (0,-4) -- (0,10);
\draw[qa,very thick,domain=-1.6:3.1,samples=80] plot (\x,{\x*\x});
\draw[qb,very thick,domain=-1.3:3.4] plot (\x,{2*\x-1});
\draw[gr,dashed] (3,5) -- (3,9); \draw[gr,dashed] (-1,-3) -- (-1,1);
\fill[qa] (3,9) circle (2.4pt) node[left=2pt] {$9$}; \fill[qb] (3,5) circle (2.4pt) node[right=2pt] {$5$};
\fill[qa] (-1,1) circle (2.4pt) node[above=1pt] {$1$}; \fill[qb] (-1,-3) circle (2.4pt) node[right=2pt] {$-3$};
\fill (1,1) circle (2.4pt) node[below right] {$x=1$};
\node[qa] at (1.55,5.6) {$f(y)=y^{2}$}; \node[qb,right] at (1.55,1.0) {tangent};
\end{tikzpicture}
"""

# the chord of x^2 from 1 to 3 at the midpoint 2: 5 against 4
F["fig-chord-mid"] = r"""
\begin{tikzpicture}[x=1.5cm,y=0.45cm,>=Stealth]
\draw[gr,->] (-0.2,0) -- (3.6,0) node[right,black] {$x$}; \draw[gr,->] (0,-0.4) -- (0,10);
\draw[qb,very thick,domain=0:3.12,samples=80] plot (\x,{\x*\x});
\draw[qa,very thick] (1,1) -- (3,9);
\fill[qa] (1,1) circle (2.4pt) node[above left] {$1$}; \fill[qa] (3,9) circle (2.4pt) node[left=2pt] {$9$};
\draw[gr,dashed] (2,0) -- (2,5); \fill[qa] (2,5) circle (2.6pt) node[left=2pt] {chord $5$}; \fill[qb] (2,4) circle (2.6pt) node[right=3pt] {curve $4$};
\node[below] at (1,0) {$1$}; \node[below] at (2,0) {$z=2$}; \node[below] at (3,0) {$3$}; \draw[gr,dotted] (1,0) -- (1,1); \draw[gr,dotted] (3,0) -- (3,9);
\end{tikzpicture}
"""


def build(name, body):
    with tempfile.TemporaryDirectory() as tmp:
        tex = Path(tmp) / "f.tex"
        tex.write_text(HEAD + body + "\n\\end{document}\n")
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "f.tex"], cwd=tmp,
                           capture_output=True, text=True)
        if r.returncode:
            print(r.stdout[-2500:])
            sys.exit("figure %s failed" % name)
        shutil.copyfile(Path(tmp) / "f.pdf", OUT / f"{name}.pdf")
    print("built", name)


def main():
    OUT.mkdir(exist_ok=True)
    names = sys.argv[1:] or list(F)
    for n in names:
        build(n, F[n])


if __name__ == "__main__":
    main()
