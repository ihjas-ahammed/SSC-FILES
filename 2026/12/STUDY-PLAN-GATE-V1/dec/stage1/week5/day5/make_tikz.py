"""Write the exact Week 5, Day 5 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{ink}{HTML}{1F2B24}\definecolor{qa}{HTML}{B02A1C}\definecolor{qb}{HTML}{0F6B45}
\definecolor{qc}{HTML}{2A5CA0}\definecolor{qd}{HTML}{7A3E93}\definecolor{grey}{HTML}{66736B}
\definecolor{sea}{HTML}{E2EDE4}\definecolor{straw}{HTML}{F3E6CC}\definecolor{rasp}{HTML}{C23B2A}\definecolor{stone}{HTML}{D5DBD6}\definecolor{sky}{HTML}{D3E3F5}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.6mm]},lab/.style={font=\sffamily\small},
 tile/.style={draw=ink,line width=0.9pt},
 pl/.style={circle,draw=ink,line width=1.3pt,minimum size=8.5mm,inner sep=0pt,fill=white},
 lf/.style={rectangle,draw=ink,line width=1.3pt,minimum size=6.6mm,inner sep=1pt,fill=white},
 ln/.style={line width=1.3pt},cutln/.style={line width=1.3pt,dash pattern=on 1.4pt off 2pt}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

# two copies of the seats of the proof box; a line for every pair in the same room
def _partners():
    room = ["K", "L", "K", "K", "L"]
    out = [r"\node[lab] at (0,0.78) {A.id};\node[lab] at (5,0.78) {B.id};"]
    for i, a in enumerate(room):
        for j, b in enumerate(room):
            if a == b:
                out.append(r"\draw[%s] (0.32,%.2f)--(4.68,%.2f);" % ("qb,line width=2pt" if i == 1 else "grey!70,line width=0.7pt", -0.78 * i, -0.78 * j))
    for i, a in enumerate(room):
        for x, side in ((0, "east"), (5, "west")):
            c = "qa" if (i == 1 and x == 0) else "qb" if a == "L" and x == 5 else "ink"
            out.append(r"\node[draw=%s,line width=1.2pt,fill=white,minimum size=6mm,inner sep=0pt] at (%d,%.2f) {$%d$};\node[lab,anchor=%s] at (%.2f,%.2f) {%s};" % (c, x, -0.78 * i, i + 1, side, x + (-0.45 if x == 0 else 0.45), -0.78 * i, a))
    out.append(r"\node[lab,text=qc,anchor=west] at (5.95,-0.78) {partner 1};\node[lab,text=qc,anchor=west] at (5.95,-3.12) {partner 2};")
    return "\n".join(out)


FIGS["setup-partners"] = _partners()

# the density with rate 1/2 over unit pieces; the piece from 3 to 4
FIGS["setup-piece"] = r"""
\begin{scope}[x=1.05cm,y=7.0cm]
\fill[sea] plot[domain=0:6.4,samples=60] (\x,{0.5*exp(-0.5*\x)})--(6.4,0)--(0,0)--cycle;
\fill[qa!55] plot[domain=3:4,samples=30] (\x,{0.5*exp(-0.5*\x)})--(4,0)--(3,0)--cycle;
\foreach \k in {1,...,6} {\draw[line width=0.8pt] (\k,0)--(\k,{0.5*exp(-0.5*\k)});}
\draw[qb,line width=1.8pt] plot[domain=0:6.4,samples=60] (\x,{0.5*exp(-0.5*\x)});
\draw[->,line width=1pt] (-0.2,0)--(6.9,0) node[anchor=west] {$x$};\draw[->,line width=1pt] (0,-0.02)--(0,0.57);
\foreach \k in {0,...,6} {\node[anchor=north] at (\k,-0.012) {$\k$};}
\node[text=qb,anchor=west] at (1.0,0.36) {$\frac12e^{-x/2}$};
\draw[->,qa,line width=1pt] (3.95,0.235)--(3.5,0.045);\node[text=qa,anchor=south] at (4.3,0.232) {$P(\lfloor X\rfloor=3)$};
\end{scope}
"""

# v, its kept part in the plane of u1 and u2, and the upright lost part
FIGS["setup-kept"] = r"""
\coordinate (O) at (0,0);\coordinate (p) at (3.9,0.55);\coordinate (v) at (3.9,3.1);
\fill[sea] (-1.0,-1.05)--(4.9,-1.05)--(6.5,1.65)--(0.6,1.65)--cycle;\draw[grey,line width=0.8pt] (-1.0,-1.05)--(4.9,-1.05)--(6.5,1.65)--(0.6,1.65)--cycle;
\draw[->,line width=1.2pt] (O)--(1.45,0) node[anchor=north] {$u_1$};\draw[->,line width=1.2pt] (O)--(0.62,0.95) node[anchor=south,inner sep=2pt] {$u_2$};
\draw[->,line width=1.8pt] (O)--(v) node[anchor=south west,inner sep=2pt] {$v$};
\draw[->,qa,line width=2pt] (O)--(p);\node[text=qa,anchor=north] at (2.9,0.3) {$Av$};
\draw[->,qc,line width=2pt] (p)--(v);\node[text=qc,anchor=west] at (4.02,1.95) {$v-Av$};
\draw[line width=0.8pt] ($(p)+(0,0.3)$)--($(p)+(-0.3,0.258)$)--($(p)+(-0.3,-0.042)$);
"""

# eleven items: the middle one, and the part that is lost
FIGS["setup-half"] = r"""
\foreach \i in {1,...,5} {\node[draw=ink,line width=1.1pt,minimum size=6.6mm,inner sep=0pt,fill=sea] at (0.68*\i,0) {};\node[lab,anchor=north] at (0.68*\i,-0.4) {\i};}
\node[draw=qa,line width=1.8pt,minimum size=6.6mm,inner sep=0pt,fill=white,text=qb] at (0.68*6,0) {$71$};\node[lab,anchor=north,text=qa] at (0.68*6,-0.4) {6};
\foreach \i in {7,...,11} {\node[draw=grey,line width=0.8pt,minimum size=6.6mm,inner sep=0pt] at (0.68*\i,0) {};\draw[grey,line width=0.8pt] (0.68*\i-0.33,-0.33)--(0.68*\i+0.33,0.33);\node[lab,anchor=north,text=grey] at (0.68*\i,-0.4) {\i};}
\draw[->,qa,line width=1.6pt] (0.68*6,1.2)--(0.68*6,0.42);\node[lab,anchor=south,text=qa] at (0.68*6,1.2) {middle};
\draw[qc,line width=1.2pt] (0.36,-0.98)--(0.36,-1.1)--(3.72,-1.1)--(3.72,-0.98);\node[text=qc,anchor=north] at (2.04,-1.14) {$58$ can only be here};
"""

# solution of reading 1, problem 2: all pairs of shops; a pair counts when both are in the same city
def _pairs():
    city = ["U", "V", "U", "U", "W", "V"]
    order = sorted(range(6), key=lambda i: city[i])
    out = []
    for r, i in enumerate(order):
        out.append(r"\node[lab] at (%.2f,0.62) {%d};\node[lab] at (-0.62,%.2f) {%d};" % (0.62 * r, i + 1, -0.62 * r, i + 1))
        for c, j in enumerate(order):
            f = {"U": "sea", "V": "straw", "W": "sky"}[city[i]] if city[i] == city[j] else "white"
            out.append(r"\node[draw=grey!60,line width=0.6pt,minimum size=6.2mm,inner sep=0pt,fill=%s] at (%.2f,%.2f) {};" % (f, 0.62 * c, -0.62 * r))
    at, k0 = 0, {}
    for name, n, col in (("U", 3, "qb"), ("V", 2, "qa"), ("W", 1, "qc")):
        x0, x1 = 0.62 * at - 0.31, 0.62 * (at + n) - 0.31
        out.append(r"\draw[%s,line width=1.8pt] (%.2f,%.2f) rectangle (%.2f,%.2f);" % (col, x0, -x0, x1, -x1))
        out.append(r"\node[text=%s,anchor=west] at (4.1,%.2f) {\textsf{\small %s:} $%d\cdot%d=%d$};" % (col, -(x0 + x1) / 2, name, n, n, n * n))
        at += n
    out.append(r"\node[lab,anchor=south] at (1.55,0.86) {B.id};\node[lab,rotate=90,anchor=south] at (-0.86,-1.55) {A.id};")
    return "\n".join(out)


FIGS["sol-pairs"] = _pairs()

# solution of reading 2, problem 2: the area below the steps from 0 to 4
FIGS["sol-steps"] = r"""
\begin{scope}[x=1.3cm,y=0.95cm]
\foreach \k/\c in {1/sea,2/straw,3/sky} {\fill[\c] (\k,0) rectangle (\k+1,\k);\draw[grey,line width=0.7pt] (\k,0)--(\k,\k) (\k+1,0)--(\k+1,\k);\node at (\k+0.5,0.5*\k) {$\k$};}
\node[anchor=south] at (0.5,0.05) {$0$};
\foreach \k in {0,...,3} {\draw[qb,line width=2pt] (\k,\k)--(\k+1,\k);\fill[qb] (\k,\k) circle (2.3pt);\draw[qb,fill=white,line width=1.2pt] (\k+1,\k) circle (2.3pt);}
\draw[->,line width=1pt] (-0.2,0)--(4.6,0) node[anchor=west] {$x$};\draw[->,line width=1pt] (0,-0.2)--(0,3.6) node[anchor=west] {$\lfloor x\rfloor$};
\foreach \k in {1,...,4} {\node[anchor=north] at (\k,-0.1) {$\k$};}\foreach \k in {1,2,3} {\draw (-0.06,\k)--(0.06,\k);\node[anchor=east] at (-0.08,\k) {$\k$};}
\end{scope}
"""

# solution of reading 3, problem 4: twelve perpendicular directions, five kept and seven lost
FIGS["sol-kept"] = r"""
\foreach \i in {1,...,5} {\node[draw=qb,line width=1.3pt,minimum size=6mm,inner sep=0pt,fill=sea,text=qb] at (0.64*\i,0) {$1$};}
\foreach \i in {6,...,12} {\node[draw=grey,line width=0.9pt,minimum size=6mm,inner sep=0pt,text=grey] at (0.64*\i,0) {$0$};}
\draw[qb,line width=1.2pt] (0.36,-0.45)--(0.36,-0.57)--(3.48,-0.57)--(3.48,-0.45);\node[lab,text=qb,anchor=north] at (1.92,-0.62) {5 kept};
\draw[grey,line width=1.2pt] (3.56,-0.45)--(3.56,-0.57)--(7.96,-0.57)--(7.96,-0.45);\node[lab,text=grey,anchor=north] at (5.76,-0.62) {7 lost};
\node[lab,anchor=south] at (4.16,0.4) {the 12 eigenvalues of $A$};
"""

# solution of reading 4, problem 3: how many items 1, 2, 3, 4, 5 comparisons can settle
def _halves():
    out = [r"\node[lab,anchor=east] at (-0.15,0.55) {comparisons};\node[lab,anchor=west] at (6.55,0.55) {items};"]
    n = 1
    for k in range(1, 6):
        y, w = -0.62 * (k - 1), 0.205
        for i in range(n):
            mid = i == n // 2
            out.append(r"\draw[%s] (%.3f,%.2f) rectangle (%.3f,%.2f);" % ("qa,fill=qa!75,line width=0.5pt" if mid else "qb,fill=sea,line width=0.5pt", w * i, y - 0.19, w * i + w * 0.86, y + 0.19))
        out.append(r"\node[lab,anchor=east] at (-0.15,%.2f) {%d};\node[anchor=west] at (6.55,%.2f) {$%d$};" % (y, k, y, n))
        n = 2 * n + 1
    return "\n".join(out)


FIGS["sol-halves"] = _halves()


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
