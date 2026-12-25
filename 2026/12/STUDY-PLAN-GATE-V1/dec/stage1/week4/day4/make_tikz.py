"""Write the exact Week 4, Day 4 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{ink}{HTML}{14312F}\definecolor{qa}{HTML}{0B6B63}\definecolor{qb}{HTML}{B0174C}
\definecolor{qc}{HTML}{23549B}\definecolor{qd}{HTML}{8A5A00}\definecolor{grey}{HTML}{75807D}
\definecolor{sea}{HTML}{BFE0DF}\definecolor{straw}{HTML}{F6D97A}\definecolor{rasp}{HTML}{E0457B}\definecolor{stone}{HTML}{C9CCC6}\definecolor{sky}{HTML}{BCD2F0}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.6mm]},lab/.style={font=\sffamily\small},
 tile/.style={draw=ink,line width=0.9pt},
 pl/.style={circle,draw=ink,line width=1.3pt,minimum size=8.5mm,inner sep=0pt,fill=white},
 lf/.style={rectangle,draw=ink,line width=1.3pt,minimum size=6.6mm,inner sep=1pt,fill=white},
 ln/.style={line width=1.3pt},cutln/.style={line width=1.3pt,dash pattern=on 1.4pt off 2pt}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

# the two trees of the GATE question, as printed: same places, labels and line styles
FIGS["exam-trees"] = r"""
\node[lab,font=\normalsize] at (-2.55,0) {MAX};\node[lab,font=\normalsize] at (-2.55,-1.65) {MIN};
\node[pl,minimum size=10mm] (A) at (0,0) {$A$};\node[lf] (l) at (-1.1,-1.65) {$2$};\node[pl,minimum size=10mm] (B) at (1.1,-1.65) {$B$};
\node[lf] (x) at (0,-3.3) {$x$};\node[lf] (o) at (2.2,-3.3) {$1$};
\draw[ln] (A)--(l) (A)--(B) (B)--(x);\draw[cutln] (B)--(o);
\node at (0,-4.4) {Tree-1};
\begin{scope}[xshift=6.6cm]
\node[pl,minimum size=10mm] (C) at (0,0) {$C$};\node[pl,minimum size=10mm] (D) at (-1.1,-1.65) {$D$};\node[pl,minimum size=10mm] (E) at (1.1,-1.65) {$E$};
\node[lf] (f) at (-1.65,-3.3) {$5$};\node[lf] (y) at (-0.55,-3.3) {$y$};\node[lf] (t) at (0.55,-3.3) {$2$};
\draw[ln] (1.65,-2.8)--(2.2,-3.85)--(1.1,-3.85)--cycle;
\draw[ln] (C)--(D) (C)--(E) (D)--(f) (D)--(y) (E)--(t);\draw[cutln] (E)--(1.65,-2.8);
\node at (0,-4.4) {Tree-2};
\end{scope}
"""

# 10 = 4 + 1 + 5
FIGS["setup-halves"] = r"""
\foreach \i in {0,...,9} {
  \ifnum\i<4 \fill[straw] (\i*0.62,0) rectangle +(0.62,0.62); \else \ifnum\i=4 \fill[stone] (\i*0.62,0) rectangle +(0.62,0.62); \else \fill[sky] (\i*0.62,0) rectangle +(0.62,0.62); \fi\fi
  \draw[tile] (\i*0.62,0) rectangle +(0.62,0.62);\node[font=\footnotesize,text=grey] at ({\i*0.62+0.31},0.86) {\i};}
\node[text=qb] at (1.24,-0.42) {$L=4$};\node[text=qd] at (2.79,-0.42) {$1$};\node[text=qc] at (4.65,-0.42) {$R=5$};
\node[lab,anchor=south,text=grey] at (3.1,1.08) {positions};
"""

# the comparison tree of six keys, positions 0..5
FIGS["setup-tree"] = r"""
\node[pl,fill=sea] (a) at (0,0) {$2$};\node[pl,fill=sea] (b) at (-2,-1.35) {$0$};\node[pl,fill=sea] (c) at (2,-1.35) {$4$};
\node[pl,fill=sea] (d) at (-1.1,-2.7) {$1$};\node[pl,fill=sea] (e) at (1.1,-2.7) {$3$};\node[pl,fill=sea] (f) at (2.9,-2.7) {$5$};
\draw[ln] (a)--(b) node[midway,above left,font=\sffamily\footnotesize] {less} (a)--(c) node[midway,above right,font=\sffamily\footnotesize] {greater} (b)--(d) (c)--(e) (c)--(f);
\foreach \y/\t in {0/{1st comparison},-1.35/{2nd comparison},-2.7/{3rd comparison}} \node[lab,anchor=west,text=grey] at (3.7,\y) {\t};
\node[lab,text=grey] at (0,-3.55) {the number in a node is the position that is compared};
"""

# three full levels
FIGS["setup-levels"] = r"""
\foreach \l/\n/\d in {0/1/0,1/2/2.4,2/4/1.2} {
  \foreach \k in {1,...,\n} {\node[pl,minimum size=6mm,fill=sea] (n\l-\k) at ({(\k-(\n+1)/2)*\d},-1.05*\l) {};}
  \pgfmathtruncatemacro{\q}{\l+1}
  \node[anchor=west,text=qa] at (2.5,-1.05*\l) {$\n$};}
\draw[ln] (n0-1)--(n1-1) (n0-1)--(n1-2) (n1-1)--(n2-1) (n1-1)--(n2-2) (n1-2)--(n2-3) (n1-2)--(n2-4);
\draw[grey] (2.35,-2.5)--(3.05,-2.5);\node[anchor=west,text=qb] at (2.5,-2.82) {$7=2^3-1$};
"""

# stars and bars: 2 | 2 | 1
FIGS["setup-stars"] = r"""
\foreach \i/\k in {1/s,2/s,3/b,4/s,5/s,6/b,7/s} {
  \draw[grey!55] ({(\i-1)*0.8},0) rectangle +(0.8,0.9);
  \if\k s \node[star,star points=5,star point ratio=2.2,fill=qa,minimum size=4.6mm,inner sep=0pt] at ({(\i-1)*0.8+0.4},0.45) {};
  \else \fill[qb] ({(\i-1)*0.8+0.34},0.1) rectangle +(0.12,0.7); \fi
  \node[font=\footnotesize,text=grey] at ({(\i-1)*0.8+0.4},1.14) {\i};}
\node at (0.8,-0.36) {$x_1=2$};\node at (3.2,-0.36) {$x_2=2$};\node at (5.2,-0.36) {$x_3=1$};
"""

# 7 = (1+2) + (1+0) + (1+2)
FIGS["setup-give"] = r"""
\foreach \b/\y/\s in {0/2/3,1/0/1,2/2/3} {
  \draw[ln] ({\b*2.6},1.95) -- ({\b*2.6},0) -- ({\b*2.6+1.5},0) -- ({\b*2.6+1.5},1.95);
  \fill[rasp] ({\b*2.6+0.75},0.32) circle (0.24);\draw[tile] ({\b*2.6+0.75},0.32) circle (0.24);
  \ifnum\y>0 \foreach \j in {1,...,\y} {\fill[sea] ({\b*2.6+0.75},{0.32+0.55*\j}) circle (0.24);\draw[tile] ({\b*2.6+0.75},{0.32+0.55*\j}) circle (0.24);} \fi
  \pgfmathtruncatemacro{\n}{\b+1}
  \node at ({\b*2.6+0.75},-0.36) {$x_{\n}=\textcolor{qb}{1}+\textcolor{qa}{\y}=\s$};}
"""

# a small tree with its values
FIGS["setup-minimax"] = r"""
\node[lab,text=grey] at (-3,0) {MAX};\node[lab,text=grey] at (-3,-1.45) {MIN};
\node[pl,fill=straw] (r) at (0,0) {$6$};\node[pl,fill=sea] (a) at (-1.3,-1.45) {$6$};\node[pl,fill=sea] (b) at (1.3,-1.45) {$4$};
\foreach \n/\x/\v in {p/-1.95/6,q/-0.65/9,s/0.65/4,t/1.95/8} \node[lf] (\n) at (\x,-2.9) {$\v$};
\draw[ln] (r)--(b) (a)--(q) (b)--(s) (b)--(t);\draw[line width=2.6pt,rasp] (r)--(a) (a)--(p);
"""

# why the MIN node can be left
FIGS["setup-cut"] = r"""
\node[pl,fill=straw] (r) at (0,0) {$6$};\node[lf] (l) at (-1.2,-1.45) {$\textcolor{qa}{6}$};\node[pl,fill=sea] (b) at (1.2,-1.45) {$B$};
\node[lf] (x) at (0.3,-2.9) {$\textcolor{qb}{4}$};\node[lf,draw=grey,text=grey] (n) at (2.1,-2.9) {?};
\draw[ln] (r)--(l) (r)--(b) (b)--(x);\draw[cutln,grey] (b)--(n);
\draw[qb,line width=1.8pt] (1.4,-2.3)--(1.98,-2.02);
\node[anchor=west] at (1.75,-1.45) {$B\le\textcolor{qb}{4}\le\textcolor{qa}{6}$};\node[anchor=east,text=qa] at (-0.75,-0.5) {$\alpha=6$};
"""

# the letter decides alpha
FIGS["setup-unknown"] = r"""
\node[pl,fill=straw] (r) at (0,0) {};\node[pl,fill=sea] (a) at (-1.3,-1.45) {};\node[pl,fill=sea] (b) at (1.3,-1.45) {};
\node[lf] (p) at (-1.95,-2.9) {$\textcolor{qd}{9}$};\node[lf] (q) at (-0.65,-2.9) {$\textcolor{qb}{y}$};\node[lf] (s) at (0.65,-2.9) {$\textcolor{qc}{4}$};
\draw[ln] (1.95,-2.5)--(2.45,-3.4)--(1.45,-3.4)--cycle;
\draw[ln] (r)--(a) (r)--(b) (a)--(p) (a)--(q) (b)--(s);\draw[cutln] (b)--(1.95,-2.5);
\node[anchor=east,text=qa] at (-1.85,-1.25) {$\alpha=\min(9,y)$};
\node[lab,text=grey,anchor=east] at (-1.0,0) {MAX};
"""

# E(w) = 5 w^2 - 14 w + 10
FIGS["setup-parabola"] = r"""
\begin{scope}[x=1.75cm,y=0.33cm]
\draw[grey,->] (-0.25,0)--(3.15,0) node[right,text=ink] {$w$};\draw[grey,->] (0,-0.8)--(0,11.6) node[above,text=ink] {$E(w)$};
\draw[qa,line width=1.8pt,domain=-0.08:2.88,samples=80] plot (\x,{5*\x*\x-14*\x+10});
\draw[grey,dashed] (1.4,0.2)--(1.4,-0.5);\draw[qc,line width=1.6pt] (0.85,0.2)--(1.95,0.2);
\fill[qb] (1.4,0.2) circle (3pt);\node[text=qc,anchor=north] at (1.4,-0.55) {$w=1.4$};
\node[anchor=south,text=qb,font=\small] at (1.4,0.9) {slope $0$};
\foreach \x in {1,2} \node[font=\footnotesize,text=grey,anchor=north] at (\x,-0.1) {$\x$};
\node[font=\footnotesize,text=grey,anchor=east] at (-0.05,10) {$10$};
\end{scope}
"""

# residuals of (1,1), (2,3) for w = 1.4
FIGS["setup-residuals"] = r"""
\begin{scope}[x=1.7cm,y=1.05cm]
\draw[grey!35] (0,0) grid (2.5,3.4);
\draw[grey,->] (-0.2,0)--(2.75,0) node[right,text=ink] {$x$};\draw[grey,->] (0,-0.25)--(0,3.7) node[above,text=ink] {$y$};
\draw[qa,line width=1.8pt] (0,0)--(2.45,3.43);\node[text=qa,anchor=south east] at (2.3,3.3) {$y=1.4x$};
\draw[qc,line width=2.4pt] (1,1)--(1,1.4) (2,3)--(2,2.8);
\fill[ink] (1,1) circle (2.8pt) (2,3) circle (2.8pt);
\node[text=qc,anchor=west,font=\small] at (1.06,1.02) {$r=-0.4$};\node[text=qc,anchor=west,font=\small] at (2.06,2.72) {$r=0.2$};
\foreach \x in {1,2} \node[font=\footnotesize,text=grey,anchor=north] at (\x,-0.08) {$\x$};
\foreach \y in {1,2,3} \node[font=\footnotesize,text=grey,anchor=east] at (-0.05,\y) {$\y$};
\end{scope}
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
