"""Write the exact Week 3, Day 3 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=5pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmonofont{Inconsolatazi4}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{forest}{HTML}{1F4D2E}\definecolor{terra}{HTML}{C2522D}\definecolor{ochre}{HTML}{C98F1E}
\definecolor{slate}{HTML}{4F6F94}\definecolor{ink}{HTML}{2A2620}\definecolor{grey}{HTML}{8A8278}
\usetikzlibrary{arrows.meta,calc,positioning,decorations.pathreplacing}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.4mm]},lab/.style={font=\sffamily\small},
  filled/.style={circle,fill=#1,draw=#1,inner sep=0pt,minimum size=2.2mm}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

# Emp -> Dept schema diagram (fk-safe, after the two schemas)
FIGS["setup-fk-arrow"] = r"""
\draw[forest,line width=1pt,fill=forest!6] (0,0) rectangle (3.0,-2.1);
\node[anchor=south west,font=\sffamily\bfseries,text=forest] at (0,0.05) {Emp};
\node[anchor=west] at (0.2,-0.38) {\underline{eid}};
\draw[forest!70] (0,-0.72) -- (3.0,-0.72);
\node[anchor=west] at (0.2,-1.08) {ename};
\node[anchor=west,text=terra] (fk) at (0.2,-1.66) {\textbf{dno}};
\draw[slate,line width=1pt,fill=slate!8] (5.6,0) rectangle (8.4,-1.45);
\node[anchor=south west,font=\sffamily\bfseries,text=slate] at (5.6,0.05) {Dept};
\node[anchor=west] (pk) at (5.8,-0.38) {\underline{dno}};
\draw[slate!70] (5.6,-0.72) -- (8.4,-0.72);
\node[anchor=west] at (5.8,-1.08) {dname};
\draw[->,terra,line width=1.3pt] (fk.east) to[out=0,in=180] node[pos=0.62,above=4pt,font=\sffamily\footnotesize,text=terra] {foreign key} (5.6,-0.38);
\node[font=\sffamily\footnotesize,text=grey,anchor=north] at (1.5,-2.2) {referencing};
\node[font=\sffamily\footnotesize,text=grey,anchor=north] at (7.0,-1.55) {referenced};
"""

# graph of |x - 1| (combine-diff)
FIGS["setup-corner"] = r"""
\draw[->,grey] (-1.4,0) -- (3.6,0) node[right,lab] {$x$};
\draw[->,grey] (0,-0.4) -- (0,2.6) node[above,lab] {$y$};
\foreach \x in {-1,1,2,3} \draw[grey] (\x,0.06) -- (\x,-0.06) node[below,font=\footnotesize] {$\x$};
\foreach \y in {1,2} \draw[grey] (0.06,\y) -- (-0.06,\y) node[left,font=\footnotesize] {$\y$};
\draw[forest,line width=1.8pt] (-1.2,2.2) -- (1,0) -- (3.2,2.2);
\node[filled=terra] at (1,0) {};
\draw[terra,->] (1.9,0.75) -- (1.12,0.12); \node[font=\sffamily\footnotesize,text=terra,anchor=west] at (1.9,0.75) {corner at $x=1$};
\node[font=\sffamily\footnotesize,text=forest,anchor=east] at (-0.75,0.95) {slope $-1$};
\node[font=\sffamily\footnotesize,text=forest,anchor=west] at (2.35,1.25) {slope $+1$};
\node[font=\small,text=forest,anchor=south] at (1,2.25) {$y=|x-1|$};
"""

# box diagonal (ball-plane, Just look on length)
FIGS["look-box-diagonal"] = r"""
\coordinate (O) at (0,0); \coordinate (X) at (3.2,0); \coordinate (Y) at (1.5,1.0);
\coordinate (F) at ($(X)+(Y)$); \coordinate (U) at (0,2.2);
\coordinate (P) at ($(F)+(U)$);
\draw[grey!70,dashed] (O) -- (Y) -- (F); \draw[grey!70] (O) -- (X) -- (F);
\draw[grey!60] (X) -- ($(X)+(U)$) -- (P) -- ($(Y)+(U)$) -- (U) -- cycle;
\draw[grey!60] (U) -- ($(X)+(U)$); \draw[grey!60,dashed] (Y) -- ($(Y)+(U)$);
\draw[slate,line width=1.5pt] (O) -- (F) node[midway,below right=-1pt,font=\small,text=slate] {$d_1$};
\draw[ochre,line width=1.5pt] (F) -- (P) node[midway,right,font=\small,text=ochre!80!black] {$x_3$};
\draw[terra,line width=1.8pt,->] (O) -- (P) node[midway,above left=-1pt,font=\small,text=terra] {$\|x\|$};
\draw[ink] ($(F)+(0,0.22)$) -- ($(F)+(-0.2,0.15)$) -- ($(F)+(-0.2,-0.07)$);
\node[filled=ink] at (O) {}; \node[below left,font=\footnotesize] at (O) {$0$};
\node[filled=terra] at (P) {}; \node[above right,font=\footnotesize] at (P) {$(x_1,x_2,x_3)$};
\node[below,font=\footnotesize,text=grey] at ($(O)!0.5!(X)$) {$x_1$};
\node[right,font=\footnotesize,text=grey] at ($(X)!0.5!(F)$) {$x_2$};
"""

# side view of a sliced ball (ball-plane, plane off the centre)
FIGS["look-slice-triangle"] = r"""
\fill[terra!12] (0,0) circle (2.2); \draw[terra,line width=1.2pt] (0,0) circle (2.2);
\draw[ochre,line width=2.2pt] (-1.67,1.43) -- (1.67,1.43);
\draw[ochre!80!black,dashed] (-2.9,1.43) -- (-1.67,1.43) (1.67,1.43) -- (2.9,1.43);
\node[font=\sffamily\footnotesize,text=ochre!80!black,anchor=west] at (2.0,1.68) {plane};
\node[filled=ink] (C) at (0,0) {}; \node[below,font=\footnotesize] at (0,-0.05) {centre};
\draw[slate,line width=1.4pt] (0,0) -- (0,1.43) node[midway,left,font=\small,text=slate] {$d$};
\draw[forest,line width=1.4pt] (0,1.43) -- (1.67,1.43) node[midway,above,font=\small,text=forest] {$\rho$};
\draw[terra,line width=1.4pt] (0,0) -- (1.67,1.43) node[midway,below right=-2pt,font=\small,text=terra] {$r$};
\draw[ink] (0.2,1.43) -- (0.2,1.23) -- (0,1.23);
\node[font=\small,anchor=north] at (0,-2.35) {$\rho^{2}+d^{2}=r^{2}$};
"""

def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)

if __name__ == "__main__":
    main()
