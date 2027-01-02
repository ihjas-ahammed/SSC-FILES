"""Write the exact Week 5, Day 4 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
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

# the values 14, 17, 29 with the mean 20: the difference 29 - 14 is d_i - d_j
FIGS["setup-pairs"] = r"""
\draw[->,line width=1pt] (-0.2,0)--(7.8,0);
\foreach \v/\x in {14/0.8,17/1.94,29/6.5} {\fill (\x,0) circle (0.11);\node[anchor=north] at (\x,-0.18) {$\v$};}
\draw[line width=1.3pt] (3.08,-0.16)--(3.08,1.0);\node[anchor=north] at (3.18,-0.18) {$\bar x=20$};
\draw[->,qa,line width=1.8pt] (3.08,0.5)--(6.5,0.5);\node[text=qa,anchor=south] at (4.8,0.52) {$d_i=9$};
\draw[->,qb,line width=1.8pt] (3.08,0.5)--(0.8,0.5);\node[text=qb,anchor=south] at (1.95,0.52) {$d_j=-6$};
\draw[<->,line width=1.2pt] (0.8,1.45)--(6.5,1.45);\node[anchor=south] at (3.65,1.47) {$x_i-x_j=9-(-6)=15$};
\draw[grey,line width=0.7pt,dash pattern=on 2pt off 2pt] (0.8,0.1)--(0.8,1.55) (6.5,0.1)--(6.5,1.55);
"""

# five values: every two joined, and the same five joined only to their mean
FIGS["setup-threads"] = r"""
\foreach \i in {0,...,4} {\coordinate (a\i) at ({90+72*\i}:1.6);\coordinate (b\i) at ($(5.2,0)+({90+72*\i}:1.6)$);}
\foreach \i/\j in {0/1,0/2,0/3,0/4,1/2,1/3,1/4,2/3,2/4,3/4} {\draw[qb,line width=1.2pt] (a\i)--(a\j);}
\foreach \i in {0,...,4} {\draw[rasp,line width=1.6pt] (b\i)--(5.2,0);\fill (a\i) circle (0.17);\fill (b\i) circle (0.17);}
\fill[rasp] (5.2,0) circle (0.23);
\node[lab,anchor=north,text=qb] at (0,-1.85) {every two of them};\node[lab,anchor=north,text=qa] at (5.2,-1.85) {each one to the mean};
"""

# the weight vector (-2, 2) and circles of equal squared length
FIGS["setup-weights"] = r"""
\begin{scope}[scale=0.95]
\foreach \r in {2,8} {\draw[qc,line width=1pt] (0,0) circle ({sqrt(\r)});}
\draw[->,line width=0.9pt] (-3.4,0)--(3.5,0) node[anchor=west] {$w_1$};\draw[->,line width=0.9pt] (0,-3.3)--(0,3.5) node[anchor=south] {$w_2$};
\draw[->,qb,line width=2pt] (0,0)--(-2,2);\node[text=qb,anchor=south east] at (-1.98,1.98) {$w$};
\draw[->,qa,line width=2pt] (0,0)--(-1,1);\node[text=qa,anchor=north east,fill=white,inner sep=1pt] at (-1.06,0.86) {$\frac12w$};
\node[text=qc,fill=white,inner sep=1.5pt] at (1,-1) {$2$};\node[text=qc,fill=white,inner sep=1.5pt] at (2,-2) {$8$};
\draw[grey,line width=0.7pt,dash pattern=on 2pt off 2pt] (-2,0)--(-2,2)--(0,2);\node[anchor=north,fill=white,inner sep=1pt] at (-2,-0.1) {$-2$};\node[anchor=west,fill=white,inner sep=1pt] at (0.1,2) {$2$};
\end{scope}
"""

# four worlds; the true worlds of X lie inside those of Y
FIGS["setup-worlds"] = r"""
\foreach \x/\y/\w in {0/0/11,0/-1.7/10,2.1/0/01,2.1/-1.7/00} {\node[draw=ink,line width=1pt,minimum size=10mm,fill=white,font=\large] at (\x,\y) {$\w$};}
\draw[qa,line width=1.7pt,rounded corners=5pt] (-0.75,-2.45) rectangle (2.85,-0.95);
\draw[qb,line width=1.7pt,rounded corners=7pt] (-1.0,-2.7)--(3.1,-2.7)--(3.1,0.9)--(1.1,0.9)--(1.1,-0.72)--(-1.0,-0.72)--cycle;
\node[text=qa,anchor=north] at (1.05,-2.8) {$X=\lnot Q$};\node[text=qb,anchor=west] at (3.25,0.05) {$Y=\lnot(P\land Q)$};
"""

# the exponents x^2 and 2 - x of the look box meet at -2 and 1
FIGS["setup-exponents"] = r"""
\begin{scope}[x=1.15cm,y=0.78cm]
\draw[->,line width=0.9pt] (-3.1,0)--(2.9,0) node[anchor=west] {$x$};\draw[->,line width=0.9pt] (0,-0.5)--(0,6.2);
\draw[qb,line width=1.7pt] plot[domain=-2.42:2.3,samples=60] (\x,{\x*\x});\draw[qc,line width=1.7pt] (-3.0,5.0)--(2.4,-0.4);
\foreach \x/\y in {-2/4,1/1} {\fill (\x,\y) circle (0.09cm);\draw[dash pattern=on 2pt off 2pt] (\x,\y)--(\x,0);\node[anchor=north] at (\x,-0.08) {$\x$};}
\node[text=qb,anchor=west] at (2.3,4.9) {$x^2$};\node[text=qc,anchor=east] at (-2.75,4.25) {$2-x$};
\end{scope}
"""

FIGS["sol-cells"] = r"""
\foreach \i in {0,...,3} \foreach \j in {0,...,3} {\ifnum\i=\j \node[tile,minimum size=9mm,fill=stone,text=grey] at (\j,-\i) {$0$};\else \node[tile,minimum size=9mm,fill=straw] at (\j,-\i) {};\fi}
\node[lab,text=grey,anchor=west] at (4.0,-0.6) {$n$ cells with $0$};
\node[lab,text=qa,anchor=west] at (4.0,-1.5) {$n(n-1)$ other cells};
\node[lab,text=qa,anchor=west] at (4.0,-2.2) {their mean is $2s^2$};
"""

FIGS["sol-line"] = r"""
\begin{scope}[scale=0.85]
\draw[->,line width=0.9pt] (-3.1,0)--(5.9,0) node[anchor=west] {$w_1$};\draw[->,line width=0.9pt] (0,-3.1)--(0,4.9) node[anchor=south] {$w_2$};
\draw[qc,line width=1.3pt] (0,0) circle ({sqrt(8)});
\draw[grey,line width=1.3pt] (-0.5,4.5)--(5.5,-1.5);
\foreach \x/\y/\s in {4/0/16,3/1/10,5/-1/26} {\fill (\x,\y) circle (0.13);\node[anchor=south west] at (\x+0.05,\y+0.03) {$\s$};}
\draw[->,qb,line width=2pt] (0,0)--(1.95,1.95);\fill[qb] (2,2) circle (0.16);\node[text=qb,anchor=south west] at (2.05,2.03) {$8$};
\node[text=grey,anchor=west] at (0.3,4.35) {$w_1+w_2=4$};
\end{scope}
"""

FIGS["sol-nested"] = r"""
\foreach \i in {0,...,3} \foreach \j in {0,...,3} {\fill[ink] (\j,-\i) circle (0.13);}
\draw[qb,line width=1.7pt,rounded corners=7pt] (-0.6,0.6)--(3.6,0.6)--(3.6,-2.5)--(2.5,-2.5)--(2.5,-3.6)--(-0.6,-3.6)--cycle;
\draw[qa,line width=1.7pt,rounded corners=5pt] (-0.38,0.38)--(3.38,0.38)--(3.38,-0.38)--(0.38,-0.38)--(0.38,-1.38)--(-0.38,-1.38)--cycle;
\draw[grey,line width=1.3pt] (3,-3) circle (0.3);
\node[text=qa,anchor=west] at (3.85,0) {$X$: 5 worlds};\node[text=qb,anchor=west] at (3.85,-1.5) {$Y$: 15 worlds};\node[text=grey,anchor=west] at (3.85,-3) {$Y$ false: 1 world};
"""

FIGS["sol-bases"] = r"""
\draw[line width=1pt] (-0.3,0)--(6.7,0);
\foreach \b/\p/\c [count=\i from 0] in {64/2^{60}/stone,125/5^{30}/rasp,81/3^{40}/stone,49/7^{20}/stone} {
  \draw[fill=\c,draw=ink,line width=0.9pt] (\i*1.7,0) rectangle (\i*1.7+1.1,\b*0.03);
  \node[anchor=south] at (\i*1.7+0.55,\b*0.03+0.03) {$\b^{10}$};\node[anchor=north] at (\i*1.7+0.55,-0.08) {$\p$};}
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
