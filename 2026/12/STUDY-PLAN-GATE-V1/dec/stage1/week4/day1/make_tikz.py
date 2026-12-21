"""Write the exact Week 4, Day 1 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{ink}{HTML}{23262B}\definecolor{oxblood}{HTML}{7A1F2B}\definecolor{verdigris}{HTML}{2E7D6F}
\definecolor{gold}{HTML}{A9862F}\definecolor{grey}{HTML}{858A96}
\usetikzlibrary{arrows.meta,calc,positioning}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.4mm]},lab/.style={font=\sffamily\small}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

# x = (2, 4, 9): bars, the mean 5, and the centered vector Mx = (-3, -1, 4)  (centering, topic 1)
FIGS["setup-centering"] = r"""
\def\u{0.42}
% left: x and its mean
\draw[grey] (-0.4,0) -- (3.6,0);
\foreach \i/\v in {1/2,2/4,3/9} {
  \fill[gold!35,draw=ink,line width=0.7pt] ({\i-0.32},0) rectangle ({\i+0.32},{\v*\u});
  \node[above,font=\small] at (\i,{\v*\u}) {$\v$};
  \node[below,lab] at (\i,0) {$x_{\i}$};}
\draw[oxblood,dashed,line width=1.2pt] (0.3,{5*\u}) -- (3.7,{5*\u}) node[right,font=\small,text=oxblood] {$\bar x=5$};
\node[lab,anchor=south] at (2,4.35) {$x=(2,4,9)$};
% arrow
\draw[->,line width=1pt] (5.0,1.9) -- (6.4,1.9) node[midway,above,font=\small] {$M$} node[midway,below,lab] {subtract 5};
% right: Mx
\begin{scope}[xshift=7.2cm,yshift=1.9cm]
\draw[grey] (-0.4,0) -- (3.6,0) node[right,font=\small,text=grey] {$0$};
\foreach \i/\v in {1/-3,2/-1,3/4} {
  \pgfmathsetmacro{\c}{\v<0 ? 1 : 0}
  \ifdim\v pt<0pt \def\col{oxblood}\else\def\col{verdigris}\fi
  \fill[\col!30,draw=ink,line width=0.7pt] ({\i-0.32},0) rectangle ({\i+0.32},{\v*\u});
  \ifdim\v pt<0pt \node[below,font=\small] at (\i,{\v*\u}) {$\v$};\else\node[above,font=\small] at (\i,{\v*\u}) {$\v$};\fi}
\node[lab,anchor=south] at (2,2.45) {$Mx=(-3,-1,4)$};
\node[lab,text=grey,anchor=north] at (2,-1.55) {sum $=0$};
\end{scope}
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
