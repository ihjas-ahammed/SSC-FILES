"""Write the exact Week 5, Day 1 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{ink}{HTML}{13294B}\definecolor{qa}{HTML}{1746A2}\definecolor{qb}{HTML}{B45309}
\definecolor{qc}{HTML}{0F766E}\definecolor{qd}{HTML}{7A2E8E}\definecolor{grey}{HTML}{6B7687}
\definecolor{sea}{HTML}{CFE0F7}\definecolor{straw}{HTML}{FBD38A}\definecolor{rasp}{HTML}{E8890C}\definecolor{stone}{HTML}{D3D9E2}\definecolor{sky}{HTML}{CDEBE7}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.6mm]},lab/.style={font=\sffamily\small},
 tile/.style={draw=ink,line width=0.9pt},
 pl/.style={circle,draw=ink,line width=1.3pt,minimum size=8.5mm,inner sep=0pt,fill=white},
 lf/.style={rectangle,draw=ink,line width=1.3pt,minimum size=6.6mm,inner sep=1pt,fill=white},
 ln/.style={line width=1.3pt},cutln/.style={line width=1.3pt,dash pattern=on 1.4pt off 2pt}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

# larger than the maximum = larger than all three
FIGS["setup-over"] = r"""
\begin{scope}[x=0.125cm]
\draw[qc,line width=5pt,opacity=.35] (62,0)--(84,0);\draw[ln,->] (32,0)--(86,0) node[right] {points};
\foreach \x in {40,48,62} {\draw[ln] (\x,-0.16)--(\x,0.16);\fill[qa] (\x,0) circle (2.6pt);\node[text=qa] at (\x,-0.5) {$\x$};}
\draw[qb,line width=1.5pt] (62,-0.2)--(62,0.75);\node[text=qb,anchor=south] at (62,0.75) {$m=62$};
\draw[draw=qc,fill=white,line width=1.4pt] (62,0) circle (3.4pt);\node[text=qc,anchor=south] at (74,0.2) {$x>m$};
\end{scope}
"""

# x^3 - 12x + 5 on [-5, 5]: three pieces, three roots
FIGS["setup-roots"] = r"""
\begin{scope}[x=0.62cm,y=0.035cm]
\draw[grey,->] (-5.7,0)--(5.9,0) node[right,text=ink] {$x$};\draw[grey,->] (0,-68)--(0,82) node[above,text=ink] {$f(x)$};
\draw[qb,dashed,line width=0.9pt] (-2,-62)--(-2,74) (2,-62)--(2,74);
\draw[qa,line width=1.8pt,domain=-5:5,samples=90] plot (\x,{\x*\x*\x-12*\x+5});
\fill[qa] (-5,-60) circle (2.6pt) (5,70) circle (2.6pt);
\fill[qb] (-2,21) circle (2.8pt) (2,-11) circle (2.8pt);
\foreach \r in {-3.6614,0.4231,3.2383} {\draw[draw=ink,fill=straw,line width=1pt] (\r,0) circle (3pt);}
\node[anchor=west,font=\footnotesize] at (-4.95,-60) {$-60$};\node[anchor=east,font=\footnotesize] at (4.85,70) {$70$};
\node[anchor=south west,font=\footnotesize] at (-2.05,24) {$21$};\node[anchor=north west,font=\footnotesize] at (2.05,-13) {$-11$};
\node[text=qb,font=\footnotesize,anchor=north] at (-2,-62) {$-2$};\node[text=qb,font=\footnotesize,anchor=north] at (2,-62) {$2$};
\end{scope}
"""

# the system of the back substitution box
FIGS["setup-system"] = r"""
\foreach \r/\a/\b/\c/\d in {0/{$x$}/{$+2y$}/{$-z$}/5,1/{}/{$2y$}/{$+z$}/8,2/{}/{}/{$3z$}/6} {
  \foreach \k in {0,1,2} {\ifnum\k<\r \fill[stone!45] (\k*1.15,-\r*0.8) rectangle +(1.15,-0.8);\else \fill[sea] (\k*1.15,-\r*0.8) rectangle +(1.15,-0.8);\fi \draw[tile] (\k*1.15,-\r*0.8) rectangle +(1.15,-0.8);}
  \node at (0.575,-\r*0.8-0.4) {\a};\node at (1.725,-\r*0.8-0.4) {\b};\node at (2.875,-\r*0.8-0.4) {\c};\node[anchor=west] at (3.6,-\r*0.8-0.4) {$=\d$};}
\draw[qb,line width=1.6pt,->] (5.1,-2.1)--(5.1,-0.3);\node[text=qb,lab,anchor=west,align=left] at (5.25,-1.2) {solve\\upwards};
\foreach \r in {1,2} \foreach \k in {0,1} {\ifnum\k<\r \node[text=grey] at (\k*1.15+0.575,-\r*0.8-0.4) {$0$};\fi}
"""

# two staircases make a rectangle of 5 by 4
FIGS["setup-stairs"] = r"""
\foreach \r in {1,...,4} \foreach \c in {1,...,5} {
  \pgfmathtruncatemacro{\s}{\c>\r?1:0}
  \ifnum\s=1 \fill[sky] (\c*0.62,-\r*0.62) rectangle +(0.62,0.62);\else \fill[straw] (\c*0.62,-\r*0.62) rectangle +(0.62,0.62);\fi
  \draw[tile] (\c*0.62,-\r*0.62) rectangle +(0.62,0.62);}
\node[text=qb,anchor=east,align=right] at (0.5,-1.0) {$1+2+3+4$};\node[text=qc,anchor=west] at (3.85,-1.0) {$4+3+2+1$};
\draw[<->,ink] (0.62,0.2)--(3.72,0.2) node[midway,above] {$n=5$};\node[text=qd,anchor=north] at (2.17,-2.55) {$n-1=4$ rows, $20$ tiles, half of them: $10$};
"""

# the comparisons of three passes over four keys
FIGS["setup-passes"] = r"""
\foreach \p/\n/\c in {0/3/qa,1/2/qb,2/1/qc} {
  \foreach \k in {0,...,3} {\pgfmathtruncatemacro{\u}{\k>\n?1:0}
    \ifnum\u=1 \draw[tile,fill=stone!60] (\k*1.0,-\p*1.25) rectangle +(0.62,0.42);\else \draw[tile,fill=sea] (\k*1.0,-\p*1.25) rectangle +(0.62,0.42);\fi}
  \foreach \k in {1,...,\n} \draw[\c,line width=1.6pt] (\k*1.0-0.69,-\p*1.25+0.46) .. controls +(0.15,0.38) and +(-0.15,0.38) .. (\k*1.0+0.31,-\p*1.25+0.46);
  \node[text=\c,anchor=west] at (4.0,-\p*1.25+0.2) {$\n$};}
\node[lab,text=grey] at (1.8,-2.9) {grey: at its place already};
"""


# worked solutions: the rents between the two inner numbers
FIGS["sol-between"] = r"""
\begin{scope}[x=0.42cm]
\fill[sky] (24,-0.12) rectangle (33,0.12);\draw[ln,->] (16.5,0)--(38,0) node[right] {rent};
\foreach \x in {18,21,24,33,36} {\fill[grey] (\x,0) circle (2.6pt);\node[text=grey] at (\x,-0.5) {$\x$};}
\foreach \x in {27,30} {\fill[qc] (\x,0) circle (3.4pt);\node[text=qc] at (\x,-0.5) {$\x$};}
\draw[qa,line width=1.5pt] (24,-0.22)--(24,0.7) node[above] {first number $24$};
\draw[qb,line width=1.5pt] (33,-0.22)--(33,0.7) node[above] {second number $33$};
\end{scope}
"""

# x^3 - 12x: the lift c must keep the hump above the axis and the hollow below it
FIGS["sol-shift"] = r"""
\begin{scope}[x=0.72cm,y=0.055cm]
\draw[grey,->] (-4.6,0)--(4.8,0) node[right,text=ink] {$x$};
\draw[qa,line width=1.8pt,domain=-4.25:4.25,samples=80] plot (\x,{\x*\x*\x-12*\x});
\draw[qb,<->,line width=1.2pt] (-2,1)--(-2,15.2) node[midway,right] {$16$};\draw[qb,<->,line width=1.2pt] (2,-1)--(2,-15.2) node[midway,left] {$16$};
\fill[qb] (-2,16) circle (2.8pt) (2,-16) circle (2.8pt);
\node[anchor=south] at (-2,17.5) {$f(-2)=16+c$};\node[anchor=north] at (2,-17.5) {$f(2)=-16+c$};
\end{scope}
"""

# two triangles of products
FIGS["sol-two"] = r"""
\foreach \r in {0,...,4} \foreach \c in {0,...,4} {
  \ifnum\c<\r \fill[straw] (\c*0.5,-\r*0.5) rectangle +(0.5,-0.5);\fi \ifnum\c=\r \fill[stone!60] (\c*0.5,-\r*0.5) rectangle +(0.5,-0.5);\fi
  \ifnum\c>\r \fill[sky] (4+\c*0.5,-\r*0.5) rectangle +(0.5,-0.5);\fi \ifnum\c=\r \fill[stone!60] (4+\c*0.5,-\r*0.5) rectangle +(0.5,-0.5);\fi
  \draw[tile] (\c*0.5,-\r*0.5) rectangle +(0.5,-0.5) (4+\c*0.5,-\r*0.5) rectangle +(0.5,-0.5);}
\node at (1.25,0.35) {$Lc=b$};\node at (5.25,0.35) {$Ux=c$};
\node[text=qb] at (1.25,-2.95) {$\frac{n(n-1)}{2}$ products};\node[text=qc] at (5.25,-2.95) {$\frac{n(n-1)}{2}$ products};
\draw[qb,->,line width=1.4pt] (-0.35,-0.2)--(-0.35,-2.3);\draw[qc,->,line width=1.4pt] (6.85,-2.3)--(6.85,-0.2);
"""

# 2 3 1 4 5: three passes with a stop
FIGS["sol-stop"] = r"""
\foreach \p/\n/\a/\b/\c/\d/\e/\t in {0/4/2/3/1/4/5/{one swap},1/3/2/1/3/4/5/{one swap},2/2/1/2/3/4/5/{no swap: stop}} {
  \foreach \k/\v in {0/\a,1/\b,2/\c,3/\d,4/\e} {\pgfmathtruncatemacro{\u}{\k>\n?1:0}
    \ifnum\u=1 \draw[tile,fill=stone!60] (\k,-\p*1.35) rectangle +(0.66,0.5);\else \draw[tile,fill=sea] (\k,-\p*1.35) rectangle +(0.66,0.5);\fi
    \node at (\k+0.33,-\p*1.35+0.25) {$\v$};}
  \foreach \k in {1,...,\n} \draw[qa,line width=1.5pt] (\k-0.67,-\p*1.35+0.54) .. controls +(0.15,0.36) and +(-0.15,0.36) .. (\k+0.33,-\p*1.35+0.54);
  \node[anchor=west,text=qa] at (5,-\p*1.35+0.25) {$\n$};\node[lab,anchor=west,text=qb] at (5.5,-\p*1.35+0.25) {\t};}
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
