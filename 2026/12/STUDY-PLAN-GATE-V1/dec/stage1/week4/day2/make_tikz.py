"""Write the exact Week 4, Day 2 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{ink}{HTML}{16293B}\definecolor{prussian}{HTML}{0B3C6B}\definecolor{cerulean}{HTML}{2A8CC4}
\definecolor{sand}{HTML}{F3DDB3}\definecolor{copper}{HTML}{C4570F}\definecolor{grey}{HTML}{7D8A96}
\usetikzlibrary{arrows.meta,calc,positioning}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.4mm]},lab/.style={font=\sffamily\small}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

# [2, 4, x, 9, 7]: the total number of swaps in each gap (inversions, topic 3)
FIGS["setup-gaps"] = r"""
\draw[line width=1.1pt,->] (-0.4,0) -- (11.4,0) node[right,font=\small] {$x$};
\foreach \p/\k in {2/2,4.2/4,6.6/7,8.8/9} {\draw[line width=1.1pt] (\p,-0.14) -- (\p,0.14); \node[below=3pt] at (\p,-0.1) {$\k$};}
\foreach \a/\b/\t/\c in {0/2/3/grey,2/4.2/2/copper,4.2/6.6/1/grey,6.6/8.8/2/copper,8.8/10.8/3/grey} {
  \fill[\c!22,draw=\c,line width=0.8pt] ({\a+0.12},0.35) rectangle ({\b-0.12},1.15);
  \node at ({(\a+\b)/2},0.75) {\textbf{\t}};}
\node[lab,anchor=south] at (5.4,1.35) {swaps needed to sort $[2,\,4,\,x,\,9,\,7]$ for $x$ in each gap};
"""

# the unit circle for the centering matrix of order 2: value 0 along (1,1), value 1 across it (unit-vectors, topic 2)
FIGS["setup-circle"] = r"""
\def\R{2.3}
\draw[grey,->] (-3,0) -- (3.1,0) node[right,font=\small,text=ink] {$x_1$};
\draw[grey,->] (0,-2.8) -- (0,3.0) node[above,font=\small,text=ink] {$x_2$};
\draw[prussian,line width=1.3pt] (0,0) circle (\R);
\draw[grey,dashed,line width=0.8pt] (-2.35,-2.35) -- (1.63,1.63);
\draw[cerulean!80!black,->,line width=1.8pt] (0,0) -- (45:\R);
\draw[copper,->,line width=1.8pt] (0,0) -- (-45:\R);
\draw[line width=0.8pt] (45:0.32) -- ($(45:0.32)+(-45:0.32)$) -- (-45:0.32);
\node[anchor=west,align=left] at (2.55,1.75) {$\frac{1}{\sqrt2}(1,1)$: value $0$};
\node[anchor=west,align=left] at (2.55,-1.75) {$\frac{1}{\sqrt2}(1,-1)$: value $1$};
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
