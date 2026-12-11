"""Write the exact Day 4 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=4pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{Erewhon}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,ItalicFont=*-Italic,BoldItalicFont=*-BoldItalic]
\setsansfont{CooperHewitt}[Extension=.otf,UprightFont=*-Book,BoldFont=*-Semibold,ItalicFont=*-BookItalic]
\setmathfont{Erewhon-Math.otf}
\definecolor{cobalt}{HTML}{1F3F9A}\definecolor{magenta}{HTML}{B0185E}\definecolor{vermil}{HTML}{D9481F}
\definecolor{ochre}{HTML}{E2A21E}\definecolor{slate}{HTML}{5E6B7D}\definecolor{ink}{HTML}{24262C}
\definecolor{paper}{HTML}{FBF7EE}\definecolor{paleblue}{HTML}{E8EEFA}\definecolor{jade}{HTML}{2F8A4C}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.2mm]},lab/.style={font=\sffamily\small}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

FIGS["setup-graph"] = r"""
\draw[->,slate,line width=0.7pt] (0,0) -- (7.6,0) node[right,text=ink] {$t$};
\draw[->,slate,line width=0.7pt] (0,0) -- (0,4.1) node[above,text=ink] {$y$};
\foreach \x/\l in {1.2/10,2.4/20,3.6/30,4.8/40,6.0/50,7.2/60} {\draw[slate] (\x,0) -- (\x,-0.08) node[below,font=\footnotesize,text=slate] {\l};}
\foreach \y in {1,2,3} {\draw[slate] (0,\y) -- (-0.08,\y) node[left,font=\footnotesize,text=slate] {\y};}
\draw[dashed,ochre!85!black,line width=1.1pt] (0,3) -- (7.5,3) node[above left,text=ochre!70!black,font=\sffamily\small] {$y=3$};
\draw[cobalt,line width=1.5pt,domain=0.02:60,samples=160,smooth] plot ({0.12*\x},{sqrt(\x*\x+6*\x)-\x});
\fill[magenta] (1.2,2.6491) circle (2pt) node[below right,font=\footnotesize,text=magenta] {$(10,\ 2.65)$};
\node[text=cobalt,font=\sffamily\small] at (5.6,2.45) {$h(t)=\sqrt{t^{2}+6t}-t$};
"""

FIGS["look-square"] = r"""
\def\T{2.6}\def\K{0.9}
\fill[paleblue] (0,0) rectangle (\T,\T);
\draw[cobalt,line width=1pt] (0,0) rectangle (\T,\T);
\fill[magenta!22] (\T,0) rectangle (\T+\K,\T); \draw[magenta,line width=1pt] (\T,0) rectangle (\T+\K,\T);
\fill[magenta!22] (0,\T) rectangle (\T,\T+\K); \draw[magenta,line width=1pt] (0,\T) rectangle (\T,\T+\K);
\draw[vermil,dashed,line width=1pt] (\T,\T) rectangle (\T+\K,\T+\K);
\node at (\T/2,\T/2) {$t^{2}$};
\node[font=\small] at (\T+\K/2,\T/2) {$3t$}; \node[font=\small] at (\T/2,\T+\K/2) {$3t$};
\node[text=vermil,font=\small] at (\T+\K/2,\T+\K/2) {$9$};
\draw[slate,|-|] (0,-0.25) -- node[below,text=ink] {$t$} (\T,-0.25);
\draw[slate,|-|] (\T,-0.25) -- node[below,text=ink] {$3$} (\T+\K,-0.25);
\draw[slate,|-|] (-0.25,0) -- node[left,text=ink] {$t$} (-0.25,\T);
\draw[slate,|-|] (-0.25,\T) -- node[left,text=ink] {$3$} (-0.25,\T+\K);
\node[lab,text=vermil,anchor=west,align=left] at (\T+\K+0.15,\T+\K/2) {missing\\corner};
"""

def plane(extra=""):
    return r"""
\draw[->,slate,line width=0.7pt] (-3.2,0) -- (3.2,0) node[right,text=ink] {$x_1$};
\draw[->,slate,line width=0.7pt] (0,-1.7) -- (0,1.9) node[above,text=ink] {$x_2$};
\foreach \x in {-2,-1,1,2} {\draw[slate] (\x*0.7,0) -- (\x*0.7,-0.07);}
\foreach \y in {-1,1,2} {\draw[slate] (0,\y*0.7) -- (-0.07,\y*0.7);}
\draw[cobalt,line width=1.4pt] (-3.1,1.55) -- (3.1,-1.55) node[below left,font=\sffamily\small,text=cobalt] {$x_1+2x_2=0$};
\draw[->,magenta,line width=1.3pt] (0,0) -- (-1.4,0.7);
\foreach \p/\n/\pos in {{(-1.4,0.7)}/{$s=(-2,1)$}/below left,{(-2.8,1.4)}/{$2s$}/above,{(1.4,-0.7)}/{$-s$}/below left} {\fill[magenta] \p circle (2.3pt) node[\pos,font=\small,text=magenta] {\n};}
\fill[ink] (0,0) circle (1.6pt) node[below right,font=\footnotesize] {$0$};
""" + extra

FIGS["setup-nullline"] = plane()
FIGS["worked-nullline"] = plane(r"""
\fill[vermil] (1.4,0.7) circle (2.6pt) node[above right,font=\small,text=vermil] {$(2,1)$: not on the line};
""")

def tree(worked=False):
    out = r"""
\tikzset{nd/.style={draw=cobalt,fill=paleblue,rounded corners=2pt,line width=0.9pt,font=\sffamily\small,inner sep=3pt,minimum width=12mm},
 lf/.style={nd,draw=slate,fill=paper},bad/.style={nd,draw=vermil,fill=vermil!10}}
\node[nd] (r) at (0,0) {part};
\node[nd] (m1) at (2.6,1.15) {M1}; \node[nd] (m2) at (2.6,-1.15) {M2};
\node[bad] (d1) at (5.6,1.7) {defective}; \node[lf] (g1) at (5.6,0.6) {good};
\node[bad] (d2) at (5.6,-0.6) {defective}; \node[lf] (g2) at (5.6,-1.7) {good};
\draw[slate,line width=0.9pt] (r) -- node[above left,text=ink] {$0.6$} (m1);
\draw[slate,line width=0.9pt] (r) -- node[below left,text=ink] {$0.4$} (m2);
\draw[slate,line width=0.9pt] (m1.east) -- node[above,text=ink,font=\small] {$0.05$} (d1.west);
\draw[slate,line width=0.9pt] (m1.east) -- node[below,text=ink,font=\small] {$0.95$} (g1.west);
\draw[slate,line width=0.9pt] (m2.east) -- node[above,text=ink,font=\small] {$0.10$} (d2.west);
\draw[slate,line width=0.9pt] (m2.east) -- node[below,text=ink,font=\small] {$0.90$} (g2.west);
"""
    if worked:
        out += r"""
\begin{scope}[font=\small]
\node[anchor=west,text=vermil] at (d1.east) {$\;0.6\times0.05=\mathbf{0.03}$};
\node[anchor=west,text=slate] at (g1.east) {$\;0.6\times0.95=0.57$};
\node[anchor=west,text=vermil] at (d2.east) {$\;0.4\times0.10=\mathbf{0.04}$};
\node[anchor=west,text=slate] at (g2.east) {$\;0.4\times0.90=0.36$};
\end{scope}
\node[draw=vermil,line width=0.9pt,rounded corners=2pt,font=\small,inner sep=4pt,anchor=north] at (4.6,-2.35) {$P(\text{defective})=0.03+0.04=0.07$};
"""
    return out

FIGS["setup-tree"] = tree()
FIGS["worked-tree"] = tree(True)

FIGS["look-partition"] = r"""
\draw[slate,line width=0.9pt] (0,0) rectangle (4.2,2.2);
\draw[slate,line width=0.9pt] (1.4,0) -- (1.4,2.2) (2.8,0) -- (2.8,2.2);
\begin{scope}
\clip (2.1,1.1) ellipse (1.75 and 0.62);
\fill[cobalt!25] (0,0) rectangle (1.4,2.2); \fill[magenta!25] (1.4,0) rectangle (2.8,2.2); \fill[ochre!40] (2.8,0) rectangle (4.2,2.2);
\end{scope}
\draw[ink,line width=1.2pt] (2.1,1.1) ellipse (1.75 and 0.62);
\node[font=\small] at (0.7,1.92) {$B_1$}; \node[font=\small] at (2.1,1.92) {$B_2$}; \node[font=\small] at (3.5,1.92) {$B_3$};
\node[font=\small,text=ink,fill=white,inner sep=1pt,rounded corners=1pt] at (2.1,1.1) {$A$};
"""

FIGS["setup-fruit"] = r"""
\tikzset{ap/.style={circle,fill=jade,inner sep=0pt,minimum size=4.6mm},or/.style={circle,fill=ochre,draw=vermil!80!black,line width=0.5pt,inner sep=0pt,minimum size=4.6mm}}
\draw[vermil,line width=1.6pt,rounded corners=2pt] (0,0) rectangle (2.6,1.75);
\foreach \x/\y in {0.45/0.45,1.0/0.45} {\node[ap] at (\x,\y) {};}
\foreach \x/\y in {1.55/0.45,2.1/0.45,0.45/1.05,1.0/1.05,1.55/1.05,2.1/1.05} {\node[or] at (\x,\y) {};}
\node[lab,text=vermil] at (1.3,-0.35) {red box: picked 40\%};
\begin{scope}[xshift=3.5cm]
\draw[cobalt,line width=1.6pt,rounded corners=2pt] (0,0) rectangle (2.05,1.75);
\foreach \x/\y in {0.45/0.45,1.0/0.45,1.55/0.45} {\node[ap] at (\x,\y) {};}
\node[or] at (0.45,1.05) {};
\node[lab,text=cobalt] at (1.02,-0.35) {blue box: picked 60\%};
\end{scope}
\node[ap] at (0.2,-0.95) {}; \node[lab,anchor=west] at (0.4,-0.95) {apple};
\node[or] at (2.0,-0.95) {}; \node[lab,anchor=west] at (2.2,-0.95) {orange};
"""

def test(worked=False):
    out = r"""
\tikzset{nd/.style={draw=cobalt,fill=paleblue,rounded corners=2pt,line width=0.9pt,font=\sffamily\small,inner sep=3pt,align=center},
 posn/.style={nd,draw=vermil,fill=vermil!10},neg/.style={nd,draw=slate,fill=paper}}
\node[nd] (r) at (0,0) {1000\\people};
\node[nd] (s) at (2.9,1.2) {disease}; \node[nd] (h) at (2.9,-1.2) {no disease};
\node[posn] (sp) at (5.9,1.75) {test $+$}; \node[neg] (sn) at (5.9,0.65) {test $-$};
\node[posn] (hp) at (5.9,-0.65) {test $+$}; \node[neg] (hn) at (5.9,-1.75) {test $-$};
\draw[slate,line width=0.9pt] (r) -- node[above left,text=ink,font=\small] {1\%} (s);
\draw[slate,line width=0.9pt] (r) -- node[below left,text=ink,font=\small] {99\%} (h);
\draw[slate,line width=0.9pt] (s.east) -- node[above,font=\small,text=ink] {90\%} (sp.west);
\draw[slate,line width=0.9pt] (s.east) -- node[below,font=\small,text=ink] {10\%} (sn.west);
\draw[slate,line width=0.9pt] (h.east) -- node[above,font=\small,text=ink] {5\%} (hp.west);
\draw[slate,line width=0.9pt] (h.east) -- node[below,font=\small,text=ink] {95\%} (hn.west);
"""
    if worked:
        out += r"""
\node[font=\small,text=cobalt,above=1pt] at (s.north) {10 people}; \node[font=\small,text=cobalt,below=1pt] at (h.south) {990 people};
\node[anchor=west,font=\small,text=vermil] at (sp.east) {\ 9 people};
\node[anchor=west,font=\small,text=slate] at (sn.east) {\ 1 person};
\node[anchor=west,font=\small,text=vermil] at (hp.east) {\ 49.5 people};
\node[anchor=west,font=\small,text=slate] at (hn.east) {\ 940.5 people};
\node[draw=vermil,line width=0.9pt,rounded corners=2pt,font=\small,inner sep=4pt,anchor=north] at (4.4,-2.35) {$P(\text{disease}\mid+)=\dfrac{9}{9+49.5}\approx0.154$};
"""
    return out

FIGS["setup-test"] = test()
FIGS["worked-test"] = test(True)

FIGS["worked-bayes-table"] = r"""
\node[font=\small,inner sep=0pt] {\renewcommand{\arraystretch}{1.3}\begin{tabular}{lcccc}
\textcolor{cobalt}{\sffamily\bfseries Cause} & \textcolor{cobalt}{\sffamily\bfseries Prior} & \textcolor{cobalt}{\sffamily\bfseries Likelihood} & \textcolor{cobalt}{\sffamily\bfseries Product} & \textcolor{cobalt}{\sffamily\bfseries Posterior}\\\hline
S1 & 0.5 & 0.01 & 0.005 & $0.005/0.019\approx0.26$\\
S2 & 0.3 & 0.02 & 0.006 & $0.006/0.019\approx0.32$\\
\textcolor{vermil}{S3} & 0.2 & 0.04 & \textcolor{vermil}{0.008} & \textcolor{vermil}{$\mathbf{0.008/0.019\approx0.42}$}\\\hline
 & & \textcolor{slate}{sum} & \textcolor{magenta}{\textbf{0.019}} & 1.00
\end{tabular}};
"""

for name, body in FIGS.items():
    (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
print("wrote", len(FIGS))
