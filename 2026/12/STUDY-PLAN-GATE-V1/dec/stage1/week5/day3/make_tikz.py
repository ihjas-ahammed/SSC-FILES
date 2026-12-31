"""Write the exact Week 5, Day 3 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{ink}{HTML}{33261D}\definecolor{qa}{HTML}{0B6F75}\definecolor{qb}{HTML}{A8431B}
\definecolor{qc}{HTML}{2F5DA8}\definecolor{qd}{HTML}{7A2E8E}\definecolor{grey}{HTML}{776E66}
\definecolor{sea}{HTML}{EFE3D0}\definecolor{straw}{HTML}{CFEAEA}\definecolor{rasp}{HTML}{0E8C90}\definecolor{stone}{HTML}{D9D4CC}\definecolor{sky}{HTML}{D3E3F5}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.6mm]},lab/.style={font=\sffamily\small},
 tile/.style={draw=ink,line width=0.9pt},
 pl/.style={circle,draw=ink,line width=1.3pt,minimum size=8.5mm,inner sep=0pt,fill=white},
 lf/.style={rectangle,draw=ink,line width=1.3pt,minimum size=6.6mm,inner sep=1pt,fill=white},
 ln/.style={line width=1.3pt},cutln/.style={line width=1.3pt,dash pattern=on 1.4pt off 2pt}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

# six values; the outer row is 7, larger ones at the right, smaller ones at the left
FIGS["setup-counts"] = r"""
\draw[->,line width=1pt] (-0.4,0)--(8.6,0);
\foreach \v/\x in {3/0.6,7/2.6,9/3.9,11/5.2,14/7.2} {\draw (\x,-0.1)--(\x,0.1);\node[anchor=north] at (\x,-0.18) {$\v$};}
\foreach \x/\y/\c in {0.6/0.32/qc,0.6/0.78/qc,2.6/0.32/qa,3.9/0.32/qb,5.2/0.32/qb,7.2/0.32/qb} {\fill[\c] (\x,\y) circle (0.17);}
\draw[qc,line width=1.3pt,rounded corners=3pt] (0.15,0.06) rectangle (1.05,1.08);\node[text=qc,anchor=south] at (0.6,1.12) {$S=2$};
\draw[qb,line width=1.3pt,rounded corners=3pt] (3.45,0.06) rectangle (7.65,1.08);\node[text=qb,anchor=south] at (5.55,1.12) {$L=3$};
\draw[->,qa,line width=1.2pt] (2.6,1.35)--(2.6,0.62);\node[text=qa,anchor=south,lab] at (2.6,1.38) {outer row};
"""

# y = ln((1+3x^2) cos 2x) and its small model y = x^2, both computed
FIGS["setup-zoom"] = r"""
\begin{scope}[x=5.2cm,y=8.5cm]
\draw[->,line width=0.9pt] (-0.68,0)--(0.7,0) node[anchor=north] {$x$};\draw[->,line width=0.9pt] (0,-0.03)--(0,0.37) node[anchor=south] {$y$};
\draw[qc,line width=1.5pt,dash pattern=on 4pt off 3pt] plot[domain=-0.57:0.57,samples=60] (\x,{\x*\x});
\draw[qb,line width=1.7pt] plot[domain=-0.62:0.62,samples=90] (\x,{ln((1+3*\x*\x)*cos(deg(2*\x)))});
\foreach \v in {-0.3,0.3} {\draw (\v,-0.008)--(\v,0.008);\node[anchor=north] at (\v,-0.012) {$\v$};}
\draw[qa,line width=1.1pt] (0,0) circle [radius=0.75cm];
\node[text=qc,anchor=west] at (0.58,0.32) {$x^2$};
\node[text=qb,anchor=east] at (0.53,-0.2) {$\ln\left((1+3x^2)\cos 2x\right)$};
\node[text=qa,lab,anchor=north] at (0,-0.1) {here they agree};
\end{scope}
"""

# the two columns of a turn are two unit arrows at a right angle
FIGS["setup-columns"] = r"""
\begin{scope}[scale=2.1]
\draw[grey,line width=0.8pt] (0,0) circle (1);\draw[->,line width=0.8pt] (-1.3,0)--(1.4,0);\draw[->,line width=0.8pt] (0,-1.2)--(0,1.3);
\draw[qd,line width=1.1pt] (0.096,0.128)--(-0.032,0.224)--(-0.128,0.096);
\draw[->,qa,line width=2pt] (0,0)--(0.6,0.8);\draw[->,qb,line width=2pt] (0,0)--(-0.8,0.6);
\node[text=qa,anchor=south west] at (0.6,0.8) {$(0.6,\,0.8)$};\node[text=qb,anchor=south east] at (-0.8,0.6) {$(-0.8,\,0.6)$};
\node[anchor=north west] at (1,0) {$1$};
\end{scope}
"""

# the call chain of m(5, 4): inputs down, values up
FIGS["setup-chain"] = r"""
\foreach \i/\a/\v/\w in {0/5/20/{$4+16$},1/4/16/{$2\cdot8$},2/2/8/{$2\cdot4$},3/1/4/{$4+0$},4/0/0/{stop}} {
  \node[draw=qa,line width=1.3pt,minimum size=8mm,inner sep=0pt,text=qa,fill=sea!45] (d\i) at (0,-\i*1.12) {$\a$};
  \node[draw=qb,line width=1.3pt,minimum width=10mm,minimum height=8mm,inner sep=0pt,text=qb,fill=white] (u\i) at (3.1,-\i*1.12) {$\v$};
  \node[anchor=west] at (3.8,-\i*1.12) {\w};}
\foreach \i/\j in {0/1,1/2,2/3,3/4} {\draw[->,qa,line width=1.2pt] (d\i)--(d\j);\draw[->,qb,line width=1.2pt] (u\j)--(u\i);}
\draw[->,line width=1.2pt] (d4)--(u4);
\node[lab,text=qa,anchor=south] at (0,0.5) {inputs, down};\node[lab,text=qb,anchor=south] at (3.1,0.5) {values, up};
"""


FIGS["sol-stock"] = r"""
\foreach \v/\L/\S/\c [count=\i] in {4/5/0/qa,4/5/0/qa,6/4/2/qa,9/1/3/grey,9/1/3/grey,9/1/3/grey,15/0/6/grey} {
  \node[tile,draw=\c,text=\c,minimum size=8mm] at (\i*1.05,0) {$\v$};\node[text=qb] at (\i*1.05,-0.8) {$\L$};\node[text=qc] at (\i*1.05,-1.45) {$\S$};}
\node[lab,anchor=east] at (0.45,0) {qty};\node[lab,text=qb,anchor=east] at (0.45,-0.8) {larger};\node[lab,text=qc,anchor=east] at (0.45,-1.45) {smaller};
"""

FIGS["sol-ratio"] = r"""
\begin{scope}[x=4.2cm,y=1.7cm]
\draw[->,line width=0.9pt] (-1.1,0)--(1.15,0) node[anchor=north] {$x$};\draw[->,line width=0.9pt] (0,-0.1)--(0,2.5);
\draw[qc,line width=1pt,dash pattern=on 4pt off 3pt] (-1,2)--(1,2) node[anchor=west] {$2$};
\draw[qb,line width=1.7pt] plot[domain=0.08:1,samples=60] (\x,{ln(1+\x*\x)/(1-cos(deg(\x)))});
\draw[qb,line width=1.7pt] plot[domain=-1:-0.08,samples=60] (\x,{ln(1+\x*\x)/(1-cos(deg(\x)))});
\draw[qa,line width=1.3pt] (0,2) circle [radius=1.6mm];
\end{scope}
"""

FIGS["sol-columns"] = r"""
\begin{scope}[scale=2.1]
\draw[grey,line width=0.8pt] (0,0) circle (1);\draw[->,line width=0.8pt] (-1.2,0)--(1.4,0);\draw[->,line width=0.8pt] (0,-1.2)--(0,1.3);
\draw[->,qa,line width=2pt] (0,0)--(0.6,-0.8);\draw[->,qb,line width=2pt] (0,0)--(0.8,0.6);
\node[text=qa,anchor=north west] at (0.6,-0.8) {$(0.6,\,-0.8)$};\node[text=qb,anchor=south west] at (0.8,0.6) {$(0.8,\,0.6)$};
\end{scope}
"""

FIGS["sol-chain"] = r"""
\foreach \i/\a/\v in {0/11/72,1/5/24,2/2/8,3/1/6,4/0/2} {
  \node[draw=qa,line width=1.3pt,minimum size=8mm,inner sep=0pt,text=qa,fill=sea!45] (d\i) at (0,-\i*1.1) {$\a$};
  \node[draw=qb,line width=1.3pt,minimum size=8mm,inner sep=0pt,text=qb,fill=white] (u\i) at (2.6,-\i*1.1) {$\v$};}
\foreach \i/\j in {0/1,1/2,2/3,3/4} {\draw[->,qa,line width=1.2pt] (d\i)--(d\j);\draw[->,qb,line width=1.2pt] (u\j)--(u\i);}
\draw[->,line width=1.2pt] (d4)--(u4);
\node[lab,text=qa,anchor=south] at (0,0.5) {inputs};\node[lab,text=qb,anchor=south] at (2.6,0.5) {values};
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
