"""Write the exact Week 5, Day 3 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{ink}{HTML}{2E1D2C}\definecolor{qa}{HTML}{9A4B00}\definecolor{qb}{HTML}{A3265C}
\definecolor{qc}{HTML}{2B5FA3}\definecolor{qd}{HTML}{5B3FA0}\definecolor{grey}{HTML}{756B78}
\definecolor{sea}{HTML}{F3E3E8}\definecolor{straw}{HTML}{FBE3C2}\definecolor{rasp}{HTML}{D97E0C}\definecolor{stone}{HTML}{DAD5DE}\definecolor{sky}{HTML}{D3E3F5}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.6mm]},lab/.style={font=\sffamily\small},
 tile/.style={draw=ink,line width=0.9pt},
 pl/.style={circle,draw=ink,line width=1.3pt,minimum size=8.5mm,inner sep=0pt,fill=white},
 lf/.style={rectangle,draw=ink,line width=1.3pt,minimum size=6.6mm,inner sep=1pt,fill=white},
 ln/.style={line width=1.3pt},cutln/.style={line width=1.3pt,dash pattern=on 1.4pt off 2pt}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

# the values 1, 3, 8 with the mean 4: the difference 8 - 1 is d_i - d_j
FIGS["setup-pairs"] = r"""
\draw[->,line width=1pt] (-0.2,0)--(7.6,0);
\foreach \v/\x in {1/0.8,3/2.4,8/6.4} {\fill (\x,0) circle (0.11);\node[anchor=north] at (\x,-0.18) {$\v$};}
\draw[line width=1.3pt] (3.2,-0.16)--(3.2,1.0);\node[anchor=north] at (3.2,-0.18) {$\bar x=4$};
\draw[->,qa,line width=1.8pt] (3.2,0.5)--(6.4,0.5);\node[text=qa,anchor=south] at (4.8,0.52) {$d_i=4$};
\draw[->,qb,line width=1.8pt] (3.2,0.5)--(0.8,0.5);\node[text=qb,anchor=south] at (2.0,0.52) {$d_j=-3$};
\draw[<->,line width=1.2pt] (0.8,1.45)--(6.4,1.45);\node[anchor=south] at (4.6,1.47) {$x_i-x_j=4-(-3)=7$};
\draw[grey,line width=0.7pt,dash pattern=on 2pt off 2pt] (0.8,0.1)--(0.8,1.55) (6.4,0.1)--(6.4,1.55);
"""

# five values: every two joined, and the same five joined only to their mean
FIGS["setup-threads"] = r"""
\foreach \i in {0,...,4} {\coordinate (a\i) at ({90+72*\i}:1.6);\coordinate (b\i) at ($(5.2,0)+({90+72*\i}:1.6)$);}
\foreach \i/\j in {0/1,0/2,0/3,0/4,1/2,1/3,1/4,2/3,2/4,3/4} {\draw[qb,line width=1.2pt] (a\i)--(a\j);}
\foreach \i in {0,...,4} {\draw[rasp,line width=1.6pt] (b\i)--(5.2,0);\fill (a\i) circle (0.17);\fill (b\i) circle (0.17);}
\fill[rasp] (5.2,0) circle (0.23);
\node[lab,anchor=north,text=qb] at (0,-1.85) {every two of them};\node[lab,anchor=north,text=qa] at (5.2,-1.85) {each one to the mean};
"""

# the weight vector (2, -1) and circles of equal squared length
FIGS["setup-weights"] = r"""
\begin{scope}[scale=0.95]
\foreach \r in {1,5,9} {\draw[qc,line width=1pt] (0,0) circle ({sqrt(\r)});}
\draw[->,line width=0.9pt] (-3.4,0)--(3.7,0) node[anchor=west] {$w_1$};\draw[->,line width=0.9pt] (0,-3.4)--(0,3.6) node[anchor=south] {$w_2$};
\draw[->,qb,line width=2pt] (0,0)--(2,-1);\node[text=qb,anchor=north west] at (1.98,-0.98) {$w$};
\node[text=qc,fill=white,inner sep=1.5pt] at (-0.707,0.707) {$1$};\node[text=qc,fill=white,inner sep=1.5pt] at (-1.581,1.581) {$5$};\node[text=qc,fill=white,inner sep=1.5pt] at (-2.121,2.121) {$9$};
\draw (2,-0.07)--(2,0.07);\node[anchor=south,fill=white,inner sep=1pt] at (1.95,0.1) {$2$};
\draw[grey,line width=0.7pt,dash pattern=on 2pt off 2pt] (0,-1)--(2,-1)--(2,0);\node[anchor=north east,fill=white,inner sep=1pt] at (-0.08,-1.08) {$-1$};
\end{scope}
"""

# four worlds; the true worlds of X lie inside those of Y
FIGS["setup-worlds"] = r"""
\foreach \x/\y/\w in {0/0/11,0/-1.7/10,2.1/0/01,2.1/-1.7/00} {\node[draw=ink,line width=1pt,minimum size=10mm,fill=white,font=\large] at (\x,\y) {$\w$};}
\draw[qa,line width=1.7pt,rounded corners=5pt] (-0.75,0.75) rectangle (0.75,-2.45);
\draw[qb,line width=1.7pt,rounded corners=7pt] (-1.0,1.0)--(3.0,1.0)--(3.0,-0.8)--(1.05,-0.8)--(1.05,-2.7)--(-1.0,-2.7)--cycle;
\node[text=qa,anchor=east] at (-1.15,-0.85) {$X=P$};\node[text=qb,anchor=west] at (3.1,0.1) {$Y=P\lor Q$};
"""

# the exponents x^2 and x + 2 of the look box meet at -1 and 2
FIGS["setup-exponents"] = r"""
\begin{scope}[x=1.15cm,y=0.78cm]
\draw[->,line width=0.9pt] (-2.6,0)--(3.3,0) node[anchor=west] {$x$};\draw[->,line width=0.9pt] (0,-0.5)--(0,6.2);
\draw[qb,line width=1.7pt] plot[domain=-2.35:2.42,samples=60] (\x,{\x*\x});\draw[qc,line width=1.7pt] (-2.4,-0.4)--(3.1,5.1);
\foreach \x/\y in {-1/1,2/4} {\fill (\x,\y) circle (0.09cm);\draw[dash pattern=on 2pt off 2pt] (\x,\y)--(\x,0);\node[anchor=north] at (\x,-0.08) {$\x$};}
\node[text=qb,anchor=east] at (-2.3,5) {$x^2$};\node[text=qc,anchor=west] at (2.75,4.45) {$x+2$};
\end{scope}
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
