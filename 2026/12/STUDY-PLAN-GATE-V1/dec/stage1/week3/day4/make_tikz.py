"""Write the exact Week 3, Day 4 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=5pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{navy}{HTML}{1B2A5E}\definecolor{teal}{HTML}{0E8C80}\definecolor{coral}{HTML}{E04A3A}
\definecolor{mustard}{HTML}{D29A12}\definecolor{ink}{HTML}{1E2230}\definecolor{grey}{HTML}{858A96}
\usetikzlibrary{arrows.meta,calc,positioning}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.4mm]},lab/.style={font=\sffamily\small},
  dot/.style={circle,fill=#1,draw=#1,inner sep=0pt,minimum size=2.2mm}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

# expression tree of Pi_name(sigma_city=Pune(Cust join Order))  (join-filter, topic 3)
FIGS["setup-tree"] = r"""
\tikzset{op/.style={draw=navy,line width=1pt,fill=navy!6,minimum width=3.6cm,minimum height=8mm,font=\small},
         leaf/.style={draw=teal,line width=1pt,fill=teal!8,minimum width=2.2cm,minimum height=8mm,font=\sffamily\small}}
\node[op] (p) at (0,3.6) {$\Pi_{name}$};
\node[op] (s) at (0,2.2) {$\sigma_{city=\text{Pune}}$};
\node[op] (j) at (0,0.8) {$\bowtie$ \ (shared: $cid$)};
\node[leaf] (c) at (-1.6,-0.7) {Cust};
\node[leaf] (o) at (1.6,-0.7) {Order};
\draw[->,line width=0.9pt,grey] (c) -- (j); \draw[->,line width=0.9pt,grey] (o) -- (j);
\draw[->,line width=0.9pt,grey] (j) -- (s); \draw[->,line width=0.9pt,grey] (s) -- (p);
\node[font=\sffamily\footnotesize,text=coral,anchor=west] at (2.05,0.8) {1st};
\node[font=\sffamily\footnotesize,text=coral,anchor=west] at (2.05,2.2) {2nd};
\node[font=\sffamily\footnotesize,text=coral,anchor=west] at (2.05,3.6) {3rd (last)};
\draw[->,coral,line width=1pt] (-2.7,-0.6) -- (-2.7,3.6) node[midway,left,font=\sffamily\footnotesize,text=coral,align=center] {work\\upward};
"""

# Thomas Fig. 4.5 content: local/absolute extrema on [a,b]  (flat-point, topic 1)
FIGS["setup-extrema"] = r"""
\draw[->,grey] (-0.3,0) -- (9.4,0) node[right,lab] {$x$};
\draw[navy,line width=1.8pt] plot[smooth,tension=0.7] coordinates {(0,0.45) (1.6,3.0) (3.3,1.35) (5.6,3.9) (8.6,1.7)};
\foreach \x/\y/\n in {0/0.45/a,1.6/3.0/c,3.3/1.35/e,5.6/3.9/d,8.6/1.7/b} {
  \draw[grey,dashed] (\x,0) -- (\x,\y); \node[below,font=\small] at (\x,0) {$\n$};}
\node[dot=coral] at (0,0.45) {}; \node[dot=teal] at (1.6,3.0) {}; \node[dot=coral] at (3.3,1.35) {};
\node[dot=teal] at (5.6,3.9) {}; \node[dot=coral] at (8.6,1.7) {};
\node[font=\sffamily\scriptsize,text=coral,anchor=west,align=left] at (0.15,0.25) {absolute min\\(also local)};
\node[font=\sffamily\scriptsize,text=teal,anchor=south] at (1.6,3.15) {local max};
\node[font=\sffamily\scriptsize,text=coral,anchor=north] at (3.3,1.2) {local min};
\node[font=\sffamily\scriptsize,text=teal,anchor=south,align=center] at (5.6,4.05) {absolute max\\(also local)};
\node[font=\sffamily\scriptsize,text=coral,anchor=west] at (8.7,1.75) {local min};
"""

# slopes on the two sides of a local minimum  (flat-point, First Derivative Test)
FIGS["look-sign-change"] = r"""
\draw[->,grey] (-3.6,0) -- (3.8,0) node[right,lab] {$x$};
\draw[teal,line width=1.8pt,domain=-3.3:3.3,samples=60] plot (\x,{0.2*\x*\x+0.5});
\foreach \t/\c in {-2.6/coral,-1.4/coral,1.4/navy,2.6/navy} {
  \pgfmathsetmacro{\yy}{0.2*\t*\t+0.5}\pgfmathsetmacro{\m}{0.4*\t}
  \draw[\c,line width=1.4pt] ({\t-0.6},{\yy-0.6*\m+0.12}) -- ({\t+0.6},{\yy+0.6*\m+0.12});
  \node[dot=\c,minimum size=1.6mm] at (\t,{\yy+0.12}) {}; }
\draw[mustard,line width=1.8pt] (-0.75,0.62) -- (0.75,0.62);
\node[dot=ink] at (0,0.5) {}; \draw[grey,dashed] (0,0) -- (0,0.5); \node[below,font=\small] at (0,0) {$c$};
\node[font=\sffamily\small,text=coral] at (-2.1,3.3) {$f'<0$: falling};
\node[font=\sffamily\small,text=navy] at (2.1,3.3) {$f'>0$: rising};
\node[font=\sffamily\scriptsize,text=mustard!80!black,anchor=north] at (0,-0.38) {$f'(c)=0$};
"""

# convex curve, chord above, tangent below  (bend-up, topic 2)
FIGS["setup-chord-tangent"] = r"""
\draw[->,grey] (-0.4,0) -- (6.6,0) node[right,lab] {$x$};
\draw[teal,line width=1.8pt,domain=0.2:6.2,samples=60] plot (\x,{0.18*(\x-2.6)*(\x-2.6)+0.6});
\coordinate (X) at (0.8,{0.18*1.8*1.8+0.6}); \coordinate (Y) at (5.4,{0.18*2.8*2.8+0.6});
\draw[navy,line width=1.2pt] (X) -- (Y) node[pos=0.55,above,font=\sffamily\scriptsize,text=navy] {chord: above the graph};
\node[dot=navy] at (X) {}; \node[dot=navy] at (Y) {};
\draw[coral,line width=1.2pt] (2.2,{0.18*(-1.8)*(-1.8)+0.6+1.08*(-1.8)*0.36}) -- (6.3,{0.18*2.3*2.3+0.6+0.36*2.3*(-0.0)+0.36*2.3*0});
"""
# replace the tangent with an exact one at x0 = 4 (slope 0.36*(4-2.6))
FIGS["setup-chord-tangent"] = FIGS["setup-chord-tangent"].rsplit(r"\draw[coral", 1)[0] + r"""
\pgfmathsetmacro{\xo}{4.2}\pgfmathsetmacro{\yo}{0.18*(\xo-2.6)^2+0.6}\pgfmathsetmacro{\m}{0.36*(\xo-2.6)}
\draw[coral,line width=1.2pt] ({\xo-2.3},{\yo-2.3*\m}) -- ({\xo+1.9},{\yo+1.9*\m}) node[pos=0.2,below right,font=\sffamily\scriptsize,text=coral] {tangent: below the graph};
\node[dot=coral] at (\xo,\yo) {};
\node[font=\small,text=teal,anchor=south] at (6.1,{0.18*3.5*3.5+0.6}) {$f$};
"""

# the 36 outcomes of two dice; no-1 cells shaded  (at-least-one, topic 1)
FIGS["setup-two-dice"] = r"""
\foreach \i in {1,...,6} { \foreach \j in {1,...,6} {
  \pgfmathsetmacro{\one}{(\i==1 || \j==1) ? 1 : 0}
  \ifnum\one=1 \fill[coral!18] ({\j*0.7},{-\i*0.7}) rectangle ++(0.7,0.7);
  \else \fill[teal!35] ({\j*0.7},{-\i*0.7}) rectangle ++(0.7,0.7); \fi
  \draw[white,line width=1pt] ({\j*0.7},{-\i*0.7}) rectangle ++(0.7,0.7);
  \node[font=\scriptsize] at ({\j*0.7+0.35},{-\i*0.7+0.35}) {\i\,\j};}}
\foreach \k in {1,...,6} { \node[font=\sffamily\small\bfseries,text=navy] at ({\k*0.7+0.35},0.3) {\k};
  \node[font=\sffamily\small\bfseries,text=navy] at (0.35,{-\k*0.7+0.35}) {\k}; }
\node[font=\sffamily\scriptsize,text=grey,anchor=south] at (2.8,0.6) {second die};
\node[font=\sffamily\scriptsize,text=grey,rotate=90,anchor=south] at (-0.05,-2.1) {first die};
\fill[teal!35] (5.25,-1.0) rectangle ++(0.4,0.4); \node[font=\sffamily\scriptsize,anchor=west] at (5.75,-0.8) {no 1: $5\times5=25$};
\fill[coral!18] (5.25,-1.7) rectangle ++(0.4,0.4); \node[font=\sffamily\scriptsize,anchor=west] at (5.75,-1.5) {a 1 shows: $11$};
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
