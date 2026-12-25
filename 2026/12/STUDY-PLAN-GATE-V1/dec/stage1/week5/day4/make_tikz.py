"""Write the exact Week 5, Day 4 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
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

# two copies of the ids of the reading; a line for every pair with the same album
def _partners():
    album = ["Sun", "Sea", "Sun", "Ice", "Sun", "Sea", "Sun"]
    out = [r"\node[lab] at (0,0.75) {A.id};\node[lab] at (5,0.75) {B.id};"]
    for i, a in enumerate(album):
        for j, b in enumerate(album):
            if a == b:
                out.append(r"\draw[%s] (0.32,%.2f)--(4.68,%.2f);" % ("qb,line width=2pt" if i == 1 else "grey!70,line width=0.7pt", -0.72 * i, -0.72 * j))
    for i, a in enumerate(album):
        for x, side in ((0, "east"), (5, "west")):
            c = "qa" if (i == 1 and x == 0) else "qb" if a == "Sea" and x == 5 else "ink"
            out.append(r"\node[draw=%s,line width=1.2pt,fill=white,minimum size=6mm,inner sep=0pt] at (%d,%.2f) {$%d$};\node[lab,anchor=%s] at (%.2f,%.2f) {%s};" % (c, x, -0.72 * i, i + 1, side, x + (-0.45 if x == 0 else 0.45), -0.72 * i, a))
    return "\n".join(out)


FIGS["setup-partners"] = _partners()

# the density with rate 1 over unit pieces; the piece from 2 to 3
FIGS["setup-piece"] = r"""
\begin{scope}[x=1.55cm,y=3.6cm]
\fill[sea] plot[domain=0:4.3,samples=60] (\x,{exp(-\x)})--(4.3,0)--(0,0)--cycle;
\fill[qa!55] plot[domain=2:3,samples=30] (\x,{exp(-\x)})--(3,0)--(2,0)--cycle;
\foreach \k in {1,2,3,4} {\draw[line width=0.8pt] (\k,0)--(\k,{exp(-\k)});}
\draw[qb,line width=1.8pt] plot[domain=0:4.3,samples=60] (\x,{exp(-\x)});
\draw[->,line width=1pt] (-0.15,0)--(4.65,0) node[anchor=west] {$x$};\draw[->,line width=1pt] (0,-0.04)--(0,1.15);
\foreach \k in {0,1,2,3,4} {\node[anchor=north] at (\k,-0.03) {$\k$};}
\node[text=qb,anchor=west] at (0.75,0.55) {$e^{-x}$};
\draw[->,qa,line width=1pt] (2.75,0.42)--(2.5,0.05);\node[text=qa,anchor=south] at (2.95,0.41) {$P(\lfloor X\rfloor=2)$};
\end{scope}
"""

# v, its kept part in the plane of u1 and u2, and the upright lost part
FIGS["setup-kept"] = r"""
\coordinate (O) at (0,0);\coordinate (p) at (3.9,0.55);\coordinate (v) at (3.9,3.1);
\fill[sea] (-1.0,-1.05)--(4.9,-1.05)--(6.5,1.65)--(0.6,1.65)--cycle;\draw[grey,line width=0.8pt] (-1.0,-1.05)--(4.9,-1.05)--(6.5,1.65)--(0.6,1.65)--cycle;
\draw[->,line width=1.2pt] (O)--(1.45,0) node[anchor=north] {$u_1$};\draw[->,line width=1.2pt] (O)--(0.62,0.95) node[anchor=south east,inner sep=1pt] {$u_2$};
\draw[->,line width=1.8pt] (O)--(v) node[anchor=south west,inner sep=2pt] {$v$};
\draw[->,qa,line width=2pt] (O)--(p);\node[text=qa,anchor=north] at (2.9,0.3) {$Av$};
\draw[->,qc,line width=2pt] (p)--(v);\node[text=qc,anchor=west] at (4.02,1.95) {$v-Av$};
\draw[line width=0.8pt] ($(p)+(0,0.3)$)--($(p)+(-0.3,0.258)$)--($(p)+(-0.3,-0.042)$);
"""

# fifteen items: the middle one, and the half that is lost
FIGS["setup-half"] = r"""
\foreach \i in {1,...,7} {\node[draw=ink,line width=1.1pt,minimum size=5.6mm,inner sep=0pt,fill=sea] at (0.56*\i,0) {};\node[lab,anchor=north] at (0.56*\i,-0.34) {\i};}
\node[draw=qa,line width=1.8pt,minimum size=5.6mm,inner sep=0pt,fill=white,text=qb] at (0.56*8,0) {$55$};\node[lab,anchor=north,text=qa] at (0.56*8,-0.34) {8};
\foreach \i in {9,...,15} {\node[draw=grey,line width=0.8pt,minimum size=5.6mm,inner sep=0pt] at (0.56*\i,0) {};\draw[grey,line width=0.8pt] (0.56*\i-0.28,-0.28)--(0.56*\i+0.28,0.28);\node[lab,anchor=north,text=grey] at (0.56*\i,-0.34) {\i};}
\draw[->,qa,line width=1.6pt] (0.56*8,1.15)--(0.56*8,0.36);\node[lab,anchor=south,text=qa] at (0.56*8,1.15) {middle};
\draw[qc,line width=1.2pt] (0.3,-0.9)--(0.3,-1.02)--(4.2,-1.02)--(4.2,-0.9);\node[text=qc,anchor=north] at (2.25,-1.06) {$40$ can only be here};
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
