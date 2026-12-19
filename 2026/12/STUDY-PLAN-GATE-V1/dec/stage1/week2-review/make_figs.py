"""Exact vector figures for the Week 2 review (TikZ, compiled with XeLaTeX into diagrams/*.pdf).

Exam figures are redraws checked against the rendered papers:
  q44-graph   GATE DA 2025 Q.44 (PYQ/DA2025.pdf p. 24)
  q53-sets    GATE DA 2024 Q.53 (PYQ/DA2024.pdf p. 35), point positions read on the printed grid
  sample-q27  GATE DA 2024 sample paper Q.27 (PYQ/DA2024_SAMPLE.pdf p. 14)
  exam-q4     copied from week2/day3/assets/exam-q4.pdf (Day 3 verified redraw of 2025 Q.4)
Everything else is an original teaching diagram.
"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "diagrams"
BUILD = HERE / "build" / "figs"

HEAD = r"""\documentclass[border=3pt]{standalone}
\usepackage{fontspec}
\usepackage{unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,ItalicFont=*-Italic,BoldItalicFont=*-BoldItalic]
\setsansfont{FiraSans}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-SemiBold]
\setmathfont{LibertinusMath-Regular.otf}
\usepackage{tikz,pgfplots}
\pgfplotsset{compat=1.18}
\usetikzlibrary{arrows.meta,positioning,calc,shapes.geometric,patterns}
\definecolor{navy}{HTML}{1F2A44}\definecolor{saffron}{HTML}{E0A526}
\definecolor{sage}{HTML}{7FA37A}\definecolor{brick}{HTML}{B5452F}\definecolor{ink}{HTML}{2A2A2E}
\tikzset{>={Stealth[length=2.6mm,width=1.9mm]},
  st/.style={circle,draw=navy,line width=0.9pt,minimum size=8.5mm,inner sep=0pt,font=\sffamily\small,text=navy},
  hb/.style={draw=saffron!80!black,line width=0.7pt,fill=saffron!12,font=\sffamily\scriptsize,inner sep=2.2pt,text=ink},
  ed/.style={->,line width=0.9pt,draw=navy},
  cost/.style={font=\sffamily\footnotesize,text=brick,fill=white,inner sep=1pt},
  circ/.style={circle,fill=navy,inner sep=0pt,minimum size=2.6mm},
  sq/.style={rectangle,fill=brick,inner sep=0pt,minimum size=2.6mm}}
\begin{document}\color{ink}
"""
TAIL = r"\end{document}" + "\n"

F = {}

F["q44-graph"] = r"""
\begin{tikzpicture}[x=1.15cm,y=1.15cm]
\node[st] (S) at (0,0) {S};
\node[st] (A) at (2.2,1.25) {A};
\node[st] (B) at (3.8,1.25) {B};
\node[st] (C) at (5.4,1.25) {C};
\node[st] (E) at (2.4,0) {E};
\node[st] (D) at (7.4,0) {D};
\node[st] (G) at (9.0,0) {G};
\draw[ed] (S) -- node[cost,above left=0pt] {4} (A);
\draw[ed] (S) -- node[cost,below=1pt] {1} (E);
\draw[ed] (A) -- node[cost,above] {2} (B);
\draw[ed] (B) -- node[cost,above] {2} (C);
\draw[ed] (E) -- node[cost,below right=0pt] {2} (C);
\draw[ed] (C) -- node[cost,above right=0pt] {3} (D);
\draw[ed] (D) -- node[cost,above] {3} (G);
\node[hb,above=3mm of A] {$h=2$};
\node[hb,above=3mm of B] {$h=2$};
\node[hb,above=3mm of C] {$h=6$};
\node[hb,below=3mm of E] {$h=6$};
\node[hb,above=3mm of D] {$h=2$};
\node[hb,above=3mm of G] {$h=0$};
\end{tikzpicture}
"""

F["sample-q27"] = r"""
\begin{tikzpicture}[x=1.2cm,y=1.2cm,st/.style={circle,draw=navy,line width=0.9pt,minimum size=9.5mm,inner sep=0pt,font=\sffamily\scriptsize,text=navy,align=center}]
\node[st] (S) at (3.4,4.6) {S\\8};
\node[st] (F) at (6.3,3.9) {F\\5};
\node[st] (A) at (1.0,3.4) {A\\10};
\node[st] (B) at (2.9,2.75) {B\\4};
\node[st] (D) at (5.0,2.6) {D\\3};
\node[st] (H) at (8.0,3.15) {H\\6};
\node[st] (G2) at (8.05,1.75) {G2\\0};
\node[st] (G1) at (1.0,1.3) {G1\\0};
\node[st] (C) at (3.4,0.55) {C\\2};
\node[st] (E) at (6.1,0.65) {E\\4};
\draw[ed] (S) -- node[cost,above left=-1pt] {3} (A);
\draw[ed] (S) -- node[cost,left] {8} (B);
\draw[ed] (S) -- node[cost,above] {6} (F);
\draw[ed] (F) to[bend right=38] node[cost,above] {9} (S);
\draw[ed] (A) -- node[cost,above right=-1pt] {5} (B);
\draw[ed] (B) -- node[cost,above] {4} (D);
\draw[ed] (D) -- node[cost,right] {2} (S);
\draw[ed] (B) -- node[cost,above left=-1pt] {10} (G1);
\draw[ed] (F) -- node[cost,above left=-1pt] {4} (D);
\draw[ed] (F) -- node[cost,above right=-1pt] {4} (H);
\draw[ed] (H) -- node[cost,right] {8} (G2);
\draw[ed] (D) -- node[cost,left] {6} (C);
\draw[ed] (C) -- node[cost,below] {4} (G1);
\draw[ed] (D) -- node[cost,right] {3} (E);
\draw[ed] (E) -- node[cost,right] {2} (F);
\draw[ed] (E) -- node[cost,below right=-1pt] {5} (G2);
\end{tikzpicture}
"""

Q53 = r"""
\begin{scope}[shift={(#X,#Y)}]
\draw[navy!30,line width=0.5pt] (1,0)--(1,3.4) (2,0)--(2,3.4) (3,0)--(3,3.4) (0,1)--(3.4,1) (0,2)--(3.4,2) (0,3)--(3.4,3);
\draw[->,navy,line width=0.8pt] (0,0)--(3.6,0); \draw[->,navy,line width=0.8pt] (0,0)--(0,3.6);
\foreach \t in {1,2,3}{\node[font=\sffamily\scriptsize,below] at (\t,0) {\t}; \node[font=\sffamily\scriptsize,left] at (0,\t) {\t};}
\node[font=\sffamily\small\bfseries,text=navy] at (-0.4,3.75) {#L};
#P
\end{scope}
"""


def q53panel(x, y, label, pts):
    body = Q53.replace("#X", str(x)).replace("#Y", str(y)).replace("#L", label)
    marks = "".join(
        r"\node[%s,minimum size=3.2mm] at (%s,%s) {};" % ("circ" if k == "c" else "sq", a, b) + "\n"
        for k, a, b in pts)
    return body.replace("#P", marks)


F["q53-sets"] = (r"\begin{tikzpicture}[x=0.78cm,y=0.78cm]" +
    q53panel(0, 5, "(i)", [("c", 1, 3), ("c", 2, 3), ("c", 1, 2), ("s", 2, 1), ("s", 3, 1), ("s", 2, 0.3)]) +
    q53panel(5.2, 5, "(ii)", [("c", 2, 2), ("s", 2, 3), ("s", 1, 2), ("s", 3, 2), ("s", 2, 1)]) +
    q53panel(0, 0, "(iii)", [("s", 1, 3), ("c", 3, 3), ("c", 1, 1), ("s", 3, 1)]) +
    q53panel(5.2, 0, "(iv)", [("s", 1, 2.2), ("s", 2.15, 2.6), ("s", 1.1, 1.2), ("c", 2, 0.5), ("c", 3, 1.5), ("c", 3, 0.6)]) +
    r"""\node[circ,minimum size=3mm] at (2.6,-1.3) {}; \node[right,font=\sffamily\footnotesize] at (2.8,-1.3) {circle};
\node[sq,minimum size=3mm] at (5.2,-1.3) {}; \node[right,font=\sffamily\footnotesize] at (5.4,-1.3) {square};
\end{tikzpicture}""")

F["wavg-line"] = r"""
\begin{tikzpicture}[x=0.17cm]
\draw[navy,line width=0.9pt,->] (54,0)--(87,0);
\foreach \t in {55,60,...,85}{\draw[navy] (\t,0.08)--(\t,-0.08); \node[below,font=\sffamily\scriptsize] at (\t,-0.1) {\t};}
\fill[sage] (60,0.42) circle (2.0mm);
\fill[saffron] (70,0.52) circle (2.45mm);
\fill[brick] (80,0.66) circle (3.2mm);
\node[above,font=\sffamily\scriptsize] at (60,0.65) {20};
\node[above,font=\sffamily\scriptsize] at (70,0.8) {30};
\node[above,font=\sffamily\scriptsize] at (80,1.0) {50};
\fill[navy] (73,0) -- ++(-1.4mm,-2.6mm) -- ++(2.8mm,0) -- cycle;
\node[below,font=\sffamily\small\bfseries,text=navy] at (73,-0.3) {73};
\node[font=\sffamily\scriptsize,text=navy,align=center] at (62,1.6) {dot size = class size};
\end{tikzpicture}
"""

F["hull-test"] = r"""
\begin{tikzpicture}[x=0.75cm,y=0.75cm]
\draw[navy!25] (-0.3,0)--(4.6,0) (0,-0.3)--(0,4.6);
\fill[sage!35,draw=sage!80!black,line width=0.9pt] (0,0)--(4,0)--(0,4)--cycle;
\foreach \p/\n/\a in {{(0,0)}/A/below left,{(4,0)}/B/below,{(0,4)}/C/left}{\fill[navy] \p circle (2.4pt); \node[\a,font=\sffamily\small,text=navy] at \p {\n};}
\fill[saffron] (1,1) circle (3pt); \node[right,font=\sffamily\scriptsize,align=left] at (1.1,1.05) {$(1,1)$\\ weights $\tfrac12,\tfrac14,\tfrac14$};
\fill[brick] (3,3) circle (3pt); \node[right,font=\sffamily\scriptsize,align=left] at (3.1,3.05) {$(3,3)$\\ needs $\theta_A=-\tfrac12$};
\end{tikzpicture}
"""

F["cross-or-not"] = r"""
\begin{tikzpicture}[x=0.8cm,y=0.8cm]
\begin{scope}
\draw[navy!25] (-0.3,0)--(2.6,0) (0,-0.3)--(0,3.4);
\draw[navy,line width=1.1pt] (0,1)--(2,1); \draw[brick,line width=1.1pt] (1,0)--(1,3);
\node[circ] at (0,1) {}; \node[circ] at (2,1) {}; \node[sq] at (1,0) {}; \node[sq] at (1,3) {};
\fill[saffron] (1,1) circle (3pt); \node[above right,font=\sffamily\scriptsize] at (1,1) {$(1,1)$};
\node[font=\sffamily\scriptsize,text=navy] at (1,-0.8) {segments cross};
\end{scope}
\begin{scope}[shift={(4.2,0)}]
\draw[navy!25] (-0.3,0)--(2.6,0) (0,-0.3)--(0,3.4);
\draw[navy,line width=1.1pt] (0,0)--(2,0); \draw[brick,line width=1.1pt] (0,1)--(2,3);
\node[circ] at (0,0) {}; \node[circ] at (2,0) {}; \node[sq] at (0,1) {}; \node[sq] at (2,3) {};
\draw[sage!80!black,dashed,line width=1pt] (-0.3,0.5)--(2.6,0.5); \node[right,font=\sffamily\scriptsize] at (2.6,0.5) {$x_2=0.5$};
\node[font=\sffamily\scriptsize,text=navy] at (1,-0.8) {no crossing: a line fits};
\end{scope}
\end{tikzpicture}
"""

F["proj-r2"] = r"""
\begin{tikzpicture}[x=0.9cm,y=0.9cm]
\draw[->,navy!40] (-2.2,0)--(2.8,0) node[right,font=\sffamily\scriptsize,text=navy] {$U$: $x$-axis};
\draw[->,navy!40] (0,-0.4)--(0,2.6) node[above,font=\sffamily\scriptsize,text=brick] {$N(P)$: $y$-axis};
\foreach \x/\y in {2/1.5,1/2,-1.6/1}{\draw[->,navy,line width=1pt] (0,0)--(\x,\y); \draw[dashed,navy!50] (\x,\y)--(\x,0); \draw[saffron,line width=2.2pt] (0,0)--(\x,0);}
\draw[->,brick,line width=1.2pt] (0,0)--(0,2); \fill[brick] (0,0) circle (2.6pt);
\end{tikzpicture}
"""

F["tree-levels"] = r"""
\begin{tikzpicture}[x=0.55cm,y=1.05cm,n/.style={circle,fill=navy,inner sep=0pt,minimum size=2.4mm}]
\node[n] (r) at (4,2) {};
\foreach \i in {0,1,2}{\node[n] (c\i) at (1+3*\i,1) {}; \draw[navy,line width=0.7pt] (r)--(c\i);
  \foreach \j in {0,1,2}{\node[n,fill=saffron] (g\i\j) at (3*\i+\j,0) {}; \draw[navy,line width=0.6pt] (c\i)--(g\i\j);}}
\node[right,font=\sffamily\small,text=navy] at (9.3,2) {depth 0: $1$};
\node[right,font=\sffamily\small,text=navy] at (9.3,1) {depth 1: $3$};
\node[right,font=\sffamily\small,text=navy] at (9.3,0) {depth 2: $3^2=9$};
\draw[navy] (9.4,-0.45)--(13.6,-0.45);
\node[right,font=\sffamily\small\bfseries,text=brick] at (9.3,-0.8) {total $13$};
\end{tikzpicture}
"""

F["dfs-memory"] = r"""
\begin{tikzpicture}[x=0.62cm,y=0.95cm,k/.style={circle,inner sep=0pt,minimum size=2.6mm},
  on/.style={k,fill=saffron},sib/.style={k,fill=sage},off/.style={k,fill=navy!15}]
\node[on] (r) at (3,4) {};
\foreach \lvl/\y in {1/3,2/2,3/1,4/0}{
  \node[on] (p\lvl) at (3,\y) {}; \node[sib] (a\lvl) at (2,\y) {}; \node[sib] (b\lvl) at (4,\y) {};
  \node[right,font=\sffamily\scriptsize,text=navy] at (6.6,\y) {level \lvl: 3 kept};}
\draw[saffron,line width=1.1pt] (r)--(p1)--(p2)--(p3)--(p4);
\foreach \lvl/\up in {1/r,2/p1,3/p2,4/p3}{\draw[sage!80!black,line width=0.7pt] (\up)--(a\lvl) (\up)--(b\lvl);}
\foreach \lvl/\y in {1/3,2/2,3/1}{\draw[navy!15,line width=0.6pt] (b\lvl)--(5.1,\y-0.75) (a\lvl)--(0.9,\y-0.75);
  \node[off] at (5.1,\y-0.75) {}; \node[off] at (0.9,\y-0.75) {};}
\draw[navy] (6.7,-0.45)--(10.4,-0.45);
\node[right,font=\sffamily\small\bfseries,text=brick] at (6.6,-0.8) {$\le b\,m=3\times4=12$};
\end{tikzpicture}
"""

F["tree-rpq"] = r"""
\begin{tikzpicture}[x=0.9cm,y=1.0cm,t/.style={circle,draw=navy,line width=0.9pt,minimum size=7mm,inner sep=0pt,font=\sffamily\small,text=navy}]
\node[t] (R) at (3,2) {R};
\node[t] (P) at (1.5,1) {P}; \node[t] (Q) at (4.5,1) {Q};
\node[t] (T) at (0.75,0) {T}; \node[t] (U) at (2.25,0) {U}; \node[t] (V) at (3.75,0) {V};
\node[t,double,draw=brick,text=brick] (W) at (5.25,0) {W};
\draw[navy,line width=0.8pt] (R)--(P) (R)--(Q) (P)--(T) (P)--(U) (Q)--(V) (Q)--(W);
\node[right,font=\sffamily\scriptsize,text=brick] at (5.7,0) {goal};
\end{tikzpicture}
"""

F["venn-two"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\draw[navy,line width=0.8pt] (-2.4,-1.5) rectangle (2.4,1.5); \node[font=\sffamily\scriptsize,text=navy] at (-2.1,1.25) {$\Omega$};
\begin{scope}\clip (-0.55,0) circle (1.1); \fill[sage!45] (-2.4,-1.5) rectangle (2.4,1.5); \end{scope}
\begin{scope}\clip (0.55,0) circle (1.1); \fill[sage!45] (-2.4,-1.5) rectangle (2.4,1.5); \end{scope}
\begin{scope}\clip (-0.55,0) circle (1.1); \fill[white] (0.55,0) circle (1.1); \end{scope}
\draw[navy,line width=0.9pt] (-0.55,0) circle (1.1) (0.55,0) circle (1.1);
\node[font=\sffamily\footnotesize] at (-1.05,0) {$A\cap B^c$};
\node[font=\sffamily\footnotesize] at (0,0) {$A\cap B$};
\node[font=\sffamily\footnotesize] at (1.05,0) {$A^c\cap B$};
\node[font=\sffamily\footnotesize] at (1.75,-1.25) {$A^c\cap B^c$};
\node[font=\sffamily\small\bfseries,text=navy] at (-1.4,0.95) {$A$}; \node[font=\sffamily\small\bfseries,text=navy] at (1.4,0.95) {$B$};
\end{tikzpicture}
"""

F["venn-counts"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\draw[navy,line width=0.8pt] (-2.4,-1.45) rectangle (2.4,1.45);
\draw[navy,line width=0.9pt,fill=saffron!18] (-0.55,0) circle (1.1);
\draw[navy,line width=0.9pt,fill=sage!25,fill opacity=0.7] (0.55,0) circle (1.1);
\node[font=\sffamily\bfseries] at (-1.05,0) {15}; \node[font=\sffamily\bfseries] at (0,0) {7}; \node[font=\sffamily\bfseries] at (1.05,0) {11};
\node[font=\sffamily\bfseries,text=brick] at (1.95,-1.15) {7};
\node[font=\sffamily\scriptsize,text=navy] at (-1.3,1.25) {Python 22}; \node[font=\sffamily\scriptsize,text=navy] at (1.3,1.25) {Statistics 18};
\end{tikzpicture}
"""

rows = []
import itertools
for i, combo in enumerate(itertools.product("HT", repeat=3)):
    y = -i * 0.62
    heads = combo.count("H")
    if heads >= 2:
        rows.append(r"\draw[sage!85!black,line width=1pt,rounded corners=3pt,fill=sage!18] (-0.35,%.2f) rectangle (2.35,%.2f);" % (y - 0.27, y + 0.27))
    for j, c in enumerate(combo):
        if c == "H":
            rows.append(r"\fill[saffron] (%d,%.2f) circle (0.21); \node[font=\sffamily\tiny\bfseries,text=navy] at (%d,%.2f) {H};" % (j, y, j, y))
        else:
            rows.append(r"\draw[navy,line width=0.8pt] (%d,%.2f) circle (0.21); \node[font=\sffamily\tiny,text=navy] at (%d,%.2f) {T};" % (j, y, j, y))
    rows.append(r"\node[right,font=\sffamily\scriptsize,text=navy] at (2.5,%.2f) {%d head%s};" % (y, heads, "" if heads == 1 else "s"))
F["coin-rows"] = r"\begin{tikzpicture}[x=0.62cm,y=0.62cm]" + "\n".join(rows) + r"\end{tikzpicture}"

F["series-parallel"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm,u/.style={draw=navy,line width=0.9pt,fill=sage!30,minimum width=7mm,minimum height=4.5mm,font=\sffamily\tiny}]
\draw[navy,line width=0.9pt] (-0.6,0)--(0,0);
\foreach \s in {0,1,2}{
  \begin{scope}[shift={(2*\s,0)}]
  \draw[navy,line width=0.9pt] (0,0)--(0,0.45)--(0.35,0.45) (0,0)--(0,-0.45)--(0.35,-0.45);
  \node[u] at (0.75,0.45) {unit}; \node[u] at (0.75,-0.45) {unit};
  \draw[navy,line width=0.9pt] (1.15,0.45)--(1.5,0.45)--(1.5,-0.45)--(1.15,-0.45) (1.5,0)--(2,0);
  \node[font=\sffamily\scriptsize,text=brick] at (0.75,-1.05) {stage \the\numexpr\s+1\relax};
  \end{scope}}
\node[font=\sffamily\scriptsize,text=navy] at (2.75,1.05) {each unit fails with probability $0.1$};
\end{tikzpicture}
"""

F["knn-rings"] = r"""
\begin{tikzpicture}[x=0.85cm,y=0.85cm]
\draw[navy!15] (-0.4,-0.4) grid (4.4,3.4);
\foreach \t in {0,...,4}{\node[below,font=\sffamily\tiny] at (\t,-0.4) {\t};} \foreach \t in {0,...,3}{\node[left,font=\sffamily\tiny] at (-0.4,\t) {\t};}
\draw[sage!85!black,dashed,line width=0.9pt] (2,2) circle (1) (2,2) circle ({sqrt(2)}) (2,2) circle (2);
\node[star,star points=5,star point ratio=2.3,fill=saffron,inner sep=0pt,minimum size=4.6mm] at (2,2) {};
\foreach \x/\y/\n in {2/3/A,1/1/C,0/0/F}{\node[circ,minimum size=3mm] at (\x,\y) {}; \node[font=\sffamily\scriptsize,above right=-1pt] at (\x,\y) {\n};}
\foreach \x/\y/\n in {3/2/B,4/2/D,2/0/E}{\node[sq,minimum size=3mm] at (\x,\y) {}; \node[font=\sffamily\scriptsize,above right=-1pt] at (\x,\y) {\n};}
\end{tikzpicture}
"""

F["entropy-curve"] = r"""
\begin{tikzpicture}
\begin{axis}[width=7.2cm,height=4.4cm,xmin=0,xmax=1,ymin=0,ymax=1.12,axis lines=left,
  xlabel={$p$},ylabel={$H(p)$},xtick={0,0.25,0.5,0.75,1},ytick={0,0.5,1},
  tick label style={font=\sffamily\scriptsize},label style={font=\small},axis line style={navy},every axis plot/.append style={line width=1.2pt}]
\addplot[navy,domain=0.0005:0.9995,samples=160] {-x*ln(x)/ln(2)-(1-x)*ln(1-x)/ln(2)};
\addplot[only marks,mark=*,mark size=2.2pt,color=brick] coordinates {(0.125,0.544) (0.25,0.811) (0.3333,0.918) (0.5,1) (0.75,0.811)};
\node[font=\sffamily\tiny,anchor=west] at (axis cs:0.13,0.50) {0.544};
\node[font=\sffamily\tiny,anchor=north west] at (axis cs:0.255,0.80) {0.811};
\node[font=\sffamily\tiny,anchor=south east] at (axis cs:0.33,0.93) {0.918};
\node[font=\sffamily\tiny,anchor=south] at (axis cs:0.5,1.01) {1};
\node[font=\sffamily\tiny,anchor=north east] at (axis cs:0.745,0.80) {0.811};
\end{axis}
\end{tikzpicture}
"""

F["ucs-early-late"] = r"""
\begin{tikzpicture}[x=1.25cm,y=1.1cm]
\node[st] (S) at (0,0.6) {S}; \node[st] (A) at (1.6,1.3) {A}; \node[st] (B) at (2.2,-0.3) {B};
\node[st] (C) at (3.4,1.3) {C}; \node[st,draw=brick,double,text=brick] (G) at (4.6,0.4) {G};
\draw[ed] (S)--node[cost,above left=-1pt]{2}(A); \draw[ed] (S)--node[cost,below left=-1pt]{3}(B);
\draw[ed] (A)--node[cost,above]{3}(C); \draw[ed] (C)--node[cost,above right=-1pt]{2}(G); \draw[ed] (B)--node[cost,below right=-1pt]{6}(G);
\end{tikzpicture}
"""

F["bfs-reached"] = r"""
\begin{tikzpicture}[x=1.1cm,y=1.05cm]
\node[st] (S) at (1.5,2) {S}; \node[st] (A) at (0.7,1) {A}; \node[st] (B) at (2.3,1) {B};
\node[st] (D) at (0,0) {D}; \node[st,fill=saffron!35] (C) at (1.5,0) {C}; \node[st] (E) at (3,0) {E};
\draw[ed] (S)--(A); \draw[ed] (S)--(B); \draw[ed] (A)--(D); \draw[ed] (A)--(C); \draw[ed] (B)--(C); \draw[ed] (B)--(E);
\node[font=\sffamily\scriptsize,text=brick,below=1mm of C] {reached once};
\end{tikzpicture}
"""

F["gen-astar"] = r"""
\begin{tikzpicture}[x=1.15cm,y=1.15cm]
\node[st] (S) at (0,0.6) {S};
\node[st] (A) at (2.1,1.35) {A};
\node[st] (B) at (2.1,-0.15) {B};
\node[st] (C) at (4.4,0.0) {C};
\node[st] (D) at (4.4,1.35) {D};
\node[st] (E) at (6.7,0.0) {E};
\node[st] (G) at (8.7,0.7) {G};
\draw[ed] (S) -- node[cost,above left=-1pt] {4} (A);
\draw[ed] (S) -- node[cost,below left=-1pt] {1} (B);
\draw[ed] (A) -- node[cost,above right=-2pt] {2} (C);
\draw[ed] (A) -- node[cost,above] {3} (D);
\draw[ed] (B) -- node[cost,below] {6} (C);
\draw[ed] (C) -- node[cost,below] {2} (E);
\draw[ed] (D) -- node[cost,above right=-2pt] {3} (E);
\draw[ed] (D) -- node[cost,above] {6} (G);
\draw[ed] (E) -- node[cost,below right=-1pt] {3} (G);
\node[hb,above=3mm of S] {$h=7$};
\node[hb,above=3mm of A] {$h=2$};
\node[hb,below=3mm of B] {$h=4$};
\node[hb,below=3mm of C] {$h=3$};
\node[hb,above=3mm of D] {$h=3$};
\node[hb,below=3mm of E] {$h=3$};
\node[hb,above=3mm of G] {$h=0$};
\end{tikzpicture}
"""

F["gen-sep-sets"] = (r"\begin{tikzpicture}[x=0.78cm,y=0.78cm]" +
    q53panel(0, 5, "(i)", [("c", 1, 2), ("c", 2, 1), ("c", 1, 1), ("s", 2, 3), ("s", 3, 2), ("s", 3, 1)]) +
    q53panel(5.2, 5, "(ii)", [("c", 2, 2), ("s", 1, 1), ("s", 3, 1), ("s", 2, 3)]) +
    q53panel(0, 0, "(iii)", [("c", 1, 2), ("c", 3, 2), ("s", 2, 1), ("s", 2, 3)]) +
    q53panel(5.2, 0, "(iv)", [("c", 0.8, 2.2), ("c", 1.0, 1.6), ("c", 1.8, 2.8), ("s", 1.8, 0.7), ("s", 2.8, 2.2), ("s", 2.5, 1.1)]) +
    r"""\node[circ,minimum size=3mm] at (2.6,-1.3) {}; \node[right,font=\sffamily\footnotesize] at (2.8,-1.3) {circle};
\node[sq,minimum size=3mm] at (5.2,-1.3) {}; \node[right,font=\sffamily\footnotesize] at (5.4,-1.3) {square};
\end{tikzpicture}""")

F["gen-venn-labels"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\draw[navy,line width=1.15pt,fill=navy!5,fill opacity=0.45] (-0.95,0.55) circle (1.6);
\draw[brick,line width=1.15pt,fill=brick!5,fill opacity=0.45] (0.95,0.55) circle (1.6);
\draw[sage!80!black,line width=1.15pt,fill=sage!12,fill opacity=0.45] (0,-1.05) circle (1.6);
\node[font=\sffamily\footnotesize\bfseries,text=navy] at (-2.05,2.22) {A (2)};
\node[font=\sffamily\footnotesize\bfseries,text=brick] at (2.05,2.22) {B (3)};
\node[font=\sffamily\footnotesize\bfseries,text=sage!65!black] at (0,-2.95) {C (5)};
\node[font=\sffamily\small\bfseries,text=ink] at (-1.45,0.90) {2};
\node[font=\sffamily\small\bfseries,text=ink] at (1.45,0.90) {3};
\node[font=\sffamily\small\bfseries,text=ink] at (0,-1.80) {5};
\node[font=\sffamily\small\bfseries,text=ink] at (-0.92,-0.55) {10};
\node[font=\sffamily\small\bfseries,text=ink] at (0,1.15) {P};
\node[font=\sffamily\small\bfseries,text=ink] at (0.92,-0.55) {Q};
\node[font=\sffamily\small\bfseries,text=ink] at (0,0.02) {R};
\end{tikzpicture}
"""


def main():
    OUT.mkdir(exist_ok=True)
    BUILD.mkdir(parents=True, exist_ok=True)
    only = set(sys.argv[1:])
    for name, body in F.items():
        if only and name not in only:
            continue
        tex = BUILD / f"{name}.tex"
        tex.write_text(HEAD + body + TAIL)
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex.name],
                           cwd=BUILD, capture_output=True, text=True)
        if r.returncode:
            print("FAILED", name)
            print("\n".join(l for l in r.stdout.splitlines() if l.startswith("!") or "Error" in l)[:1500])
            continue
        shutil.copy(BUILD / f"{name}.pdf", OUT / f"{name}.pdf")
        print("ok", name)
    src = HERE.parent / "week2" / "day3" / "assets" / "exam-q4.pdf"
    if src.exists():
        shutil.copy(src, OUT / "exam-q4.pdf")
        print("ok exam-q4 (copied from Day 3)")


if __name__ == "__main__":
    main()
