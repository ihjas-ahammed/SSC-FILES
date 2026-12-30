"""Write the exact Week 5, Day 7 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{ink}{HTML}{12353D}\definecolor{qa}{HTML}{B4480A}\definecolor{qb}{HTML}{0C6670}
\definecolor{qc}{HTML}{705600}\definecolor{qd}{HTML}{7A3E93}\definecolor{grey}{HTML}{66757A}
\definecolor{sea}{HTML}{D3F4EE}\definecolor{straw}{HTML}{FBF1CC}\definecolor{rasp}{HTML}{C85A12}\definecolor{stone}{HTML}{DDE2E3}\definecolor{sky}{HTML}{FDE1CC}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.6mm]},lab/.style={font=\sffamily\small},
 tile/.style={draw=ink,line width=0.9pt},
 pl/.style={circle,draw=ink,line width=1.3pt,minimum size=8.5mm,inner sep=0pt,fill=white},
 lf/.style={rectangle,draw=ink,line width=1.3pt,minimum size=6.6mm,inner sep=1pt,fill=white},
 ln/.style={line width=1.3pt},cutln/.style={line width=1.3pt,dash pattern=on 1.4pt off 2pt}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}


# a table with four columns: K is one of them, L is a wider set that contains K
FIGS["setup-superkey"] = r"""
\foreach \c/\f in {0/sky,1/sea,2/sea,3/white} {\fill[\f] (\c*1.5,0) rectangle (\c*1.5+1.5,-2.8);}
\draw[grey!70,line width=0.6pt] (0,0) grid[xstep=1.5cm,ystep=0.7cm] (6,-2.8);
\draw[qb,line width=2pt] (-0.09,0.09) rectangle (4.59,-2.89);\draw[qa,line width=2pt] (0.07,-0.07) rectangle (1.43,-2.73);
\foreach \r in {0,1,2,3} \foreach \c in {0,1,2,3} {\fill[grey!55] (\c*1.5+0.4,-\r*0.7-0.31) rectangle (\c*1.5+1.1,-\r*0.7-0.39);}
\node[text=qa,anchor=south] at (0.75,0.15) {$K$};\node[text=qb,anchor=north] at (2.25,-3) {$L$};
"""

# solution of reading 1, problem 2: sets with A, sets with B and C
FIGS["sol-superkeys"] = r"""
\fill[sky] (0,0) circle (1.55);\fill[sea] (2.1,0) circle (1.25);
\begin{scope}\clip (0,0) circle (1.55);\fill[straw] (2.1,0) circle (1.25);\end{scope}
\draw[qa,line width=1.7pt] (0,0) circle (1.55);\draw[qb,line width=1.7pt] (2.1,0) circle (1.25);
\node[text=qa] at (-0.45,0) {$12$};\node at (1.2,0) {$4$};\node[text=qb] at (2.5,0) {$4$};
\node[lab,text=qa] at (-0.2,1.95) {with $A$: 16};\node[lab,text=qb] at (2.9,1.95) {with $B$ and $C$: 8};
\node at (1.05,-2.05) {$12+4+4=20$};
"""

# the signs of the two halves of cosh x, step by step
FIGS["setup-signs"] = "\n".join(
    r"\node[draw=qa,line width=1.2pt,fill=sky,minimum size=8mm,inner sep=0pt] at (%.2f,0) {$+$};\node[draw=qb,line width=1.2pt,fill=%s,minimum size=8mm,inner sep=0pt] at (%.2f,-1) {$%s$};\node at (%.2f,-1.85) {$%s$};\node[lab] at (%.2f,0.8) {%d};"
    % (1.35 * n, "sea" if n % 2 == 0 else "white", 1.35 * n, "+" if n % 2 == 0 else "-", 1.35 * n, r"\cosh" if n % 2 == 0 else r"\sinh", 1.35 * n, n) for n in range(5)) + r"""
\node[text=qa,anchor=east] at (-0.6,0) {$\frac12e^x$};\node[text=qb,anchor=east] at (-0.6,-1) {$\frac12e^{-x}$};\node[lab,anchor=east] at (-0.6,0.8) {steps};
"""

# solution of reading 2, problem 2: every power of cosh x moves up by two
FIGS["sol-shift"] = "\n".join(
    r"\node[draw=%s,line width=1.2pt,fill=%s,minimum width=13mm,minimum height=9mm,inner sep=1pt] at (%.2f,0) {$%s$};" % ("qa" if p == 4 else "grey!70", "sky" if p == 4 else "white", 0.9 * p, t)
    for p, t in ((0, "1"), (2, r"\frac{x^2}{2!}"), (4, r"\frac{x^4}{4!}"), (6, r"\frac{x^6}{6!}"))) + "\n" + "\n".join(
    r"\node[draw=%s,line width=1.2pt,fill=%s,minimum width=13mm,minimum height=9mm,inner sep=1pt] at (%.2f,-1.9) {$%s$};\draw[->,%s,line width=1.1pt] (%.2f,-0.5)--(%.2f,-1.38);" % ("qa" if p == 4 else "grey!70", "sky" if p == 4 else "white", 0.9 * p + 1.8, t, "qa" if p == 4 else "grey!70", 0.9 * p, 0.9 * p + 1.7)
    for p, t in ((0, "x^2"), (2, r"\frac{x^4}{2!}"), (4, r"\frac{x^6}{4!}"))) + r"""
\node[anchor=east] at (-0.95,0) {$\cosh x$};\node[anchor=east] at (-0.95,-1.9) {$x^2\cosh x$};
"""

# an arrow at the angle phi, turned further by alpha
FIGS["setup-turn"] = r"""
\draw[->,grey,line width=0.9pt] (-0.4,0)--(4,0) node[anchor=west] {$x$};\draw[->,grey,line width=0.9pt] (0,-0.3)--(0,3.5) node[anchor=west] {$y$};
\fill[sky] (0,0)--(0:1.25) arc (0:28:1.25)--cycle;\fill[sea] (0,0)--(28:1.25) arc (28:78:1.25)--cycle;
\draw[->,qa,line width=1.4pt] (0:1.25) arc (0:28:1.25);\draw[->,qb,line width=1.4pt] (28:1.25) arc (28:78:1.25);
\draw[->,line width=1.9pt] (0,0)--(28:3.3);\draw[->,qb,line width=1.9pt] (0,0)--(78:3.3);
\node[text=qa] at (14:1.6) {$\varphi$};\node[text=qb] at (53:1.6) {$\alpha$};
\node at (20:2.6) {$r$};\node[text=qb] at (87:2.6) {$r$};
"""

# solution of reading 3, problem 4: six equal arrows in a chain
_p, _x, _y = [], 0.0, 0.0
from math import cos, pi, sin      # noqa: E402
for _k in range(6):
    _n = (_x + 1.7 * cos(_k * pi / 3), _y + 1.7 * sin(_k * pi / 3))
    _p.append((_x, _y, *_n, _k))
    _x, _y = _n
assert abs(_x) < 1e-9 and abs(_y) < 1e-9
FIGS["sol-hexagon"] = "\n".join(r"\draw[->,%s,line width=1.8pt] (%.3f,%.3f)--(%.3f,%.3f);\node[text=%s] at (%.3f,%.3f) {$%s$};" % (
    ("qa" if k < 3 else "qb"), a, b, c, d, ("qa" if k < 3 else "qb"), .85 + 2.02 * cos(k * pi / 3 - pi / 2), 1.4722 + 2.02 * sin(k * pi / 3 - pi / 2), ("I", "M", "M^2", "M^3", "M^4", "M^5")[k]) for a, b, c, d, k in _p) + r"""
\fill (0,0) circle (2.6pt);\node[lab,anchor=north east] at (-0.02,-0.02) {start = end};
"""

# p(2): four leaves, three inner calls
FIGS["setup-leaves"] = r"""
\foreach \n/\x/\y in {a/3/0,b/1.3/-1.35,c/4.7/-1.35} {\node[pl,draw=qb,fill=sea] (\n) at (\x,\y) {};}
\foreach \n/\x in {d/0.45,e/2.15,f/3.85,g/5.55} {\node[lf,draw=qa,fill=sky] (\n) at (\x,-2.7) {$0$};}
\node at (a) {$2$};\node at (b) {$1$};\node at (c) {$1$};
\foreach \u/\v in {a/b,a/c,b/d,b/e,c/f,c/g} {\draw[ln] (\u)--(\v);}
\node[lab,text=qb,anchor=west] at (5.5,-0.5) {3 inner calls};\node[lab,text=qa,anchor=north] at (3,-3.2) {4 leaves};
"""

# solution of reading 4, problem 1: the counts of w
_c = {n: 1 for n in range(-3, 1)}
for _n in range(1, 7):
    _c[_n] = 1 + _c[_n - 2] + _c[_n - 3]
assert _c[6] == 13
FIGS["sol-table"] = "\n".join(
    r"\node[lab] at (%.2f,0) {%d};\node[draw=%s,line width=%s,fill=%s,minimum width=9.4mm,minimum height=8mm,inner sep=0pt] (c%d) at (%.2f,-0.75) {$%d$};"
    % (1.0 * n, n, *(("qa", "1.7pt", "sky") if n == 6 else ("qb", "1.4pt", "sea") if n in (3, 4) else ("grey!70", "0.7pt", "white")), n, 1.0 * n, _c[n]) for n in range(7)) + r"""
\draw[->,qb,line width=1.2pt] (3,-1.18) to[bend right=38] (5.8,-1.2);\draw[->,qb,line width=1.2pt] (4,-1.18) to[bend right=30] (5.7,-1.2);
\node[lab,anchor=east] at (-0.6,0) {$n$};\node[lab,anchor=east] at (-0.6,-0.75) {calls};\node[text=qa] at (4.6,-2.35) {$1+7+5=13$};
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
