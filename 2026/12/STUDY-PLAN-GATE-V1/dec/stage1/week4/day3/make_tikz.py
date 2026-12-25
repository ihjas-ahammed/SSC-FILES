"""Write the exact Week 4, Day 3 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{ink}{HTML}{241F3A}\definecolor{qa}{HTML}{5A3FA8}\definecolor{qb}{HTML}{1C6B49}
\definecolor{qc}{HTML}{B14A0A}\definecolor{qd}{HTML}{A3246B}\definecolor{grey}{HTML}{7D7A8C}
\definecolor{lav}{HTML}{C9B8F0}\definecolor{mint}{HTML}{A9E3C2}\definecolor{amber}{HTML}{F5A623}\definecolor{pew}{HTML}{B9B7C4}
\usetikzlibrary{arrows.meta,calc,positioning}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.6mm]},lab/.style={font=\sffamily\small},pane/.style={draw=ink,line width=1.1pt}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

# 12 samples, 4 folds: the four splits
FIGS["setup-folds"] = r"""
\foreach \s in {0,1,2,3} {
  \foreach \i in {0,...,11} {
    \pgfmathtruncatemacro{\f}{int(\i/3)}
    \ifnum\f=\s \fill[amber] (\i*0.5,-\s*0.8) rectangle +(0.5,0.55); \else \fill[mint] (\i*0.5,-\s*0.8) rectangle +(0.5,0.55); \fi
    \draw[ink,line width=0.6pt] (\i*0.5,-\s*0.8) rectangle +(0.5,0.55);}
  \foreach \f in {0,...,3} {\draw[pane] (\f*1.5,-\s*0.8) rectangle +(1.5,0.55);}
  \pgfmathtruncatemacro{\n}{\s+1}\node[lab,anchor=east] at (-0.15,{-\s*0.8+0.27}) {split \n};}
\node[lab,text=qc,anchor=west] at (0,-3.0) {\rule{2.2mm}{2.2mm} validates (3)};
\node[lab,text=qb,anchor=west] at (3.0,-3.0) {\rule{2.2mm}{2.2mm} trains (9)};
"""

# LOOCV on 9 of 10 samples; the test sample stands apart
FIGS["setup-loo"] = r"""
\foreach \s in {0,...,8} {
  \foreach \i in {0,...,8} {
    \ifnum\i=\s \fill[amber] (\i*0.46,-\s*0.46) rectangle +(0.46,0.46); \else \fill[mint] (\i*0.46,-\s*0.46) rectangle +(0.46,0.46); \fi
    \draw[ink,line width=0.7pt] (\i*0.46,-\s*0.46) rectangle +(0.46,0.46);}
  \pgfmathtruncatemacro{\n}{\s+1}\node[lab,anchor=east,font=\sffamily\footnotesize] at (-0.1,{-\s*0.46+0.23}) {\n};}
\draw[ink,line width=3pt] (4.5,0.6) -- (4.5,-3.82);
\fill[lav] (4.86,-1.84) rectangle +(0.46,0.46);\draw[ink,line width=0.9pt] (4.86,-1.84) rectangle +(0.46,0.46);
\node[lab,align=center,text=qd] at (5.1,-2.2) {test};
\node[lab] at (2.07,0.78) {9 samples take part};
\node[lab,rotate=90] at (-0.75,-1.6) {9 splits};
"""

# Book x Sale: 12 pairs, four with equal ID
FIGS["setup-pairs"] = r"""
\foreach \b/\n [count=\r from 0] in {1/Atlas,2/Birds,3/Comet} {
  \node[anchor=east,text=qa] at (-0.12,{-\r*0.85+0.42}) {\n, ID \b};
  \foreach \t [count=\c from 0] in {1,3,2,3} {
    \ifnum\b=\t \fill[amber] (\c*1.15,-\r*0.85) rectangle +(1.15,0.85); \node at ({\c*1.15+0.575},{-\r*0.85+0.42}) {$\b=\t$};
    \else \fill[pew!28] (\c*1.15,-\r*0.85) rectangle +(1.15,0.85); \node[text=grey] at ({\c*1.15+0.575},{-\r*0.85+0.42}) {$\b\ne\t$}; \fi
    \draw[pane] (\c*1.15,-\r*0.85) rectangle +(1.15,0.85);}}
\foreach \t [count=\c from 0] in {1,3,2,3} {\pgfmathtruncatemacro{\n}{\c+1}
  \node[text=qb,align=center,anchor=south,font=\small] at ({\c*1.15+0.575},0.9) {sale \n\\ID \t};}
"""

# a bar of height 1 cut at f, and the rectangle f x (1 - f)
FIGS["setup-bars"] = r"""
\foreach \f/\g/\s/\x in {0.1/0.9/0.09/0,0.4/0.6/0.24/3.0,0.5/0.5/0.25/6.0} {
  \fill[lav] (\x,0) rectangle +(0.42,{2.6*\f});\fill[mint] (\x,{2.6*\f}) rectangle +(0.42,{2.6*\g});
  \draw[pane] (\x,0) rectangle +(0.42,2.6);\draw[pane] (\x,{2.6*\f}) -- +(0.42,0);
  \fill[amber] ({\x+0.75},0) rectangle +({2.6*\f},{2.6*\g});\draw[pane] ({\x+0.75},0) rectangle +({2.6*\f},{2.6*\g});
  \node[anchor=north,align=left,font=\small] at ({\x+0.95},-0.12) {$\textcolor{qa}{\f}\cdot\textcolor{qb}{\g}=\textcolor{qc}{\s}$};}
"""

# the sigmoid and three tangent lines
FIGS["setup-sigmoid"] = r"""
\begin{scope}[x=0.95cm,y=3.3cm]
\draw[grey!60] (-4.4,0.5) -- (4.4,0.5);\draw[grey,->] (-4.6,0) -- (4.8,0) node[right,font=\small,text=ink] {$x$};
\draw[grey,dashed] (-4.4,1) -- (4.4,1);
\draw[grey] (0,0) -- (0,1);
\foreach \a/\s/\h/\c in {-2.1972/0.09/0.1/qb,0/0.25/0.5/qc,2.1972/0.09/0.9/qb} {
  \draw[\c,line width=2.1pt] ({\a-1.35},{\h-1.35*\s}) -- ({\a+1.35},{\h+1.35*\s});}
\draw[qa,line width=1.7pt,domain=-4.4:4.4,samples=120] plot (\x,{1/(1+exp(-\x))});
\foreach \a/\h in {-2.1972/0.1,0/0.5,2.1972/0.9} {\fill[ink] (\a,\h) circle (2.4pt);}
\node[font=\small,anchor=south east] at (-2.15,0.17) {height $0.1$, slope \textcolor{qb}{$0.09$}};
\node[font=\small,anchor=west] at (0.35,0.42) {height $0.5$, slope \textcolor{qc}{$0.25$}};
\node[font=\small,anchor=north west] at (1.75,0.8) {height $0.9$, slope \textcolor{qb}{$0.09$}};
\node[font=\small,anchor=east] at (-4.45,1) {$1$};\node[font=\small,anchor=east] at (-4.7,0) {$0$};
\end{scope}
"""

# Xz as z1 x1 + z2 x2 with its length: x1 = (1,0), x2 = (1,1), z = (1,1)
FIGS["setup-energy"] = r"""
\begin{scope}[scale=1.9]
\draw[grey!45] (-0.15,-0.15) grid (2.3,1.3);
\draw[qa,->,line width=1.9pt] (0,0) -- (1,0) node[midway,below] {$z_1x_1$};
\draw[qa,->,line width=1.9pt] (1,0) -- (2,1) node[midway,below right] {$z_2x_2$};
\draw[qb,->,line width=2.4pt] (0,0) -- (2,1) node[midway,above left] {$Xz$};
\node[text=qc,anchor=west,align=left] at (2.35,0.72) {length $\sqrt5$\\squared: $5$};
\end{scope}
"""

# unit eigenvectors of [2 1; 1 2] on the unit circle
FIGS["setup-eigen"] = r"""
\def\R{1.05}
\draw[grey,->] (-1.7,0) -- (2.9,0);\draw[grey,->] (0,-1.7) -- (0,2.9);
\draw[ink,line width=1.2pt] (0,0) circle (\R);
\draw[qc,->,line width=1.5pt] (0,0) -- (45:3*\R) node[right] {$Av=3v$};
\draw[qa,->,line width=2.6pt] (0,0) -- (45:\R);\node[text=qa] at (0.32,0.78) {$v$};
\draw[qa,->,line width=2.6pt] (0,0) -- (-45:\R);
\node[anchor=west,align=left] at (0.95,-0.85) {here $Av=v$: value \textcolor{qc}{$1$}};
\node[anchor=west,align=left] at (1.35,1.0) {value \textcolor{qc}{$3$}};
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
