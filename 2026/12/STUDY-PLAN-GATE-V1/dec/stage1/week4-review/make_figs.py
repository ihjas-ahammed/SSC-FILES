"""Exact teaching figures of the Week 4 review (TikZ, compiled with xelatex) -> diagrams/<name>.pdf.

Every figure here has values, curves or labels that must be exact, so none of them is a generated image.
Run: python3 make_figs.py            (all)
     python3 make_figs.py fig-signs     (only the named ones)
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "diagrams"

HEAD = r"""\documentclass[border=4pt]{standalone}
\usepackage{fontspec}
\usepackage{unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,ItalicFont=*-Italic,BoldItalicFont=*-BoldItalic]
\setmathfont{LibertinusMath-Regular.otf}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,calc,matrix,positioning}
\definecolor{ink}{HTML}{1F2B26}\definecolor{moss}{HTML}{1F4033}\definecolor{cop}{HTML}{B8692E}
\definecolor{aub}{HTML}{6B4A80}\definecolor{gr}{HTML}{8B938C}\definecolor{leaf}{HTML}{CFE0D2}\definecolor{peach}{HTML}{F3DCC3}
% the quantity colours of the Just look boxes: the light values of --qa, --qb, --qc in build_review_app.py
\definecolor{qa}{HTML}{1B4F8A}\definecolor{qb}{HTML}{B03A1E}\definecolor{qc}{HTML}{7B2F8E}
\begin{document}
"""

F = {}

# 1.1: rows of X and their witnesses in Y
F["fig-witness"] = r"""
\begin{tikzpicture}[x=1cm,y=0.8cm,>=Stealth,c/.style={draw=ink,minimum width=1.9cm,minimum height=6.4mm,inner sep=0pt}]
\node at (0,0.85) {\textbf{X}: rows to test}; \node at (6,0.85) {\textbf{Y}: possible witnesses};
\foreach \k/\t in {0/P1,1/P2} \node[c,fill=leaf] (x\k) at (0,-1.4*\k-0.5) {\t};
\node[c,fill=white,text=gr] (x2) at (0,-3.3) {P3};
\node[c,fill=leaf] (y0) at (6,0) {P1, 10};\node[c,fill=leaf] (y1) at (6,-1) {P1, 15};
\node[c,fill=leaf] (y2) at (6,-2) {P2, 20};\node[c,fill=white,text=gr] (y3) at (6,-3.3) {P3, 1};
\draw[qa,very thick] (x0.east)--(y0.west) (x0.east)--(y1.west) (x1.east)--(y2.west);
\draw[qb,thick,dashed] (x2.east)--node[above,qb] {$1>1$ is false} (y3.west);
\node[left,qa] at (-1.1,-0.5) {kept once}; \node[left,qa] at (-1.1,-1.9) {kept}; \node[left,qb] at (-1.1,-3.3) {dropped};
\end{tikzpicture}
"""

# 1.2: two passes of three sorts on 2 6 3 1 5; the marked places are settled
def _bars(y, name, rows, col):
    out = "\\node[left,font=\\bfseries] at (-0.6,%g) {%s};\n" % (y - 0.95, name)
    for i, (label, keys, lo, hi) in enumerate(rows):
        yy = y - 0.95 * i
        out += "\\node[right,gr,font=\\small] at (5.2,%g) {%s};\n" % (yy, label)
        for k, v in enumerate(keys):
            out += "\\node[draw=ink,minimum size=8mm,inner sep=0pt,fill=%s] at (%d,%g) {%d};\n" % (col if lo <= k < hi else "white", k, yy, v)
    return out


F["fig-three-sorts"] = "\\begin{tikzpicture}[x=0.95cm,y=0.95cm]\n" + \
    _bars(0, "Insertion", (("start", (2, 6, 3, 1, 5), 0, 0), ("pass 1", (2, 6, 3, 1, 5), 0, 2), ("pass 2: in order, not final", (2, 3, 6, 1, 5), 0, 3)), "peach") + \
    _bars(-3.3, "Selection", (("start", (2, 6, 3, 1, 5), 0, 0), ("pass 1", (1, 6, 3, 2, 5), 0, 1), ("pass 2: front is final", (1, 2, 3, 6, 5), 0, 2)), "leaf") + \
    _bars(-6.6, "Bubble", (("start", (2, 6, 3, 1, 5), 0, 0), ("pass 1", (2, 3, 1, 5, 6), 4, 5), ("pass 2: end is final", (2, 1, 3, 5, 6), 3, 5)), "leaf") + "\\end{tikzpicture}\n"

# 1.3: f = x^4/4 - 2x^3/3 - 3x^2/2 with the signs of its slope
F["fig-signs"] = r"""
\begin{tikzpicture}[x=1.35cm,y=0.28cm,>=Stealth]
\draw[gr,->] (-2.3,0)--(4.7,0) node[right,black] {$x$};
\draw[moss,very thick,domain=-1.95:4.35,samples=120] plot (\x,{\x*\x*\x*\x/4-2*\x*\x*\x/3-3*\x*\x/2});
\fill[qa] (-1,-0.583) circle (2.6pt); \node[qa,below] at (-1,-0.9) {min}; \fill[qb] (0,0) circle (2.6pt); \node[qb,above] at (0.1,0.2) {max}; \fill[qa] (3,-11.25) circle (2.6pt) node[below=2pt] {min};
\begin{scope}[yshift=-4.6cm]
\draw[ink,thick] (-2.3,0)--(4.7,0); \node[left] at (-2.4,0) {$f'$};
\foreach \x in {-1,0,3} {\draw[ink,thick] (\x,-0.7)--(\x,0.7); \node[below] at (\x,-0.8) {$\x$};}
\node[qb,font=\large] at (-1.6,1.4) {$-$};\node[qa,font=\large] at (-0.5,1.4) {$+$};\node[qb,font=\large] at (1.5,1.4) {$-$};\node[qa,font=\large] at (3.9,1.4) {$+$};
\draw[qb,->,thick] (-1.9,-1.2)--(-1.4,-3.6);\draw[qa,->,thick] (-0.75,-3.6)--(-0.25,-1.2);\draw[qb,->,thick] (1.2,-1.2)--(1.8,-3.6);\draw[qa,->,thick] (3.6,-3.6)--(4.2,-1.2);
\end{scope}
\end{tikzpicture}
"""

# 1.4: shadow Pv and mirror image Av = 2Pv - v
F["fig-shadow-mirror"] = r"""
\begin{tikzpicture}[x=1.4cm,y=1.1cm,>=Stealth]
\draw[gr,thick] (-0.5,0)--(4.3,0) node[right,black] {the line};
\draw[gr,dashed] (3,2)--(3,-2); \draw[gr] (3,0.22) -| (2.82,0);
\draw[ink,very thick,->] (0,0)--(3,2) node[right] {$v=(3,2)$};
\draw[qa,ultra thick,->] (0,0)--(3,0); \node[qa,below left] at (2.95,-0.05) {$Pv=(3,0)$};
\draw[qb,very thick,->] (0,0)--(3,-2) node[right] {$Av=(3,-2)$};
\fill (0,0) circle (1.8pt);
\end{tikzpicture}
"""

# 2.1: the exam cubic on [-8, 0] with its candidates
F["fig-candidates"] = r"""
\begin{tikzpicture}[x=1.05cm,y=0.15cm,>=Stealth]
\draw[gr,->] (-8.7,34)--(0.9,34) node[right,black] {$x$};
\draw[moss,very thick,domain=-8:0,samples=100] plot (\x,{\x*\x*\x/3+3.5*\x*\x+10*\x+66.5});
\foreach \x/\y in {-8/39.833,-5/62.333,-2/57.833,0/66.5} {\draw[gr,dotted] (\x,34)--(\x,\y); \node[below] at (\x,34) {$\x$};}
\fill[qb] (-8,39.833) circle (3pt) node[left=2pt] {smallest $39.8$};
\fill[ink] (-5,62.333) circle (2.4pt) node[above=1pt] {$62.3$}; \fill[ink] (-2,57.833) circle (2.4pt) node[below right] {$57.8$};
\fill[qa] (0,66.5) circle (3pt) node[above] {largest $66.5$};
\end{tikzpicture}
"""

# 2.3: the subsets of {1,2,3}
F["fig-subsets"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm,s/.style={draw=ink,minimum height=8mm,minimum width=1.5cm,inner sep=2pt}]
\node[s,fill=white,text=gr,dashed] at (0,0) {$\{\,\}$}; \node[gr,below] at (0,-0.45) {not allowed};
\foreach \k/\t in {0/{\{1\}},1/{\{3\}},2/{\{1,3\}}} \node[s,fill=peach] at (2.4+1.7*\k,0) {$\t$};
\node[qb,below] at (4.1,-0.45) {only odd numbers: odd product};
\foreach \k/\t in {0/{\{2\}},1/{\{1,2\}},2/{\{2,3\}},3/{\{1,2,3\}}} \node[s,fill=leaf] at (0.6+1.7*\k,-1.9) {$\t$};
\node[qa,below] at (3.15,-2.35) {the number 2 is in: even product};
\end{tikzpicture}
"""

# 2.4: value of x^T A x as a mixture of the eigenvalues 3 and 1
F["fig-mix"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm,>=Stealth]
\foreach \k/\a/\b/\t/\v in {0/4/0/{x=\frac{1}{\sqrt2}(1,1)}/3,1/2/2/{x=(1,0)}/2,2/0/4/{x=\frac{1}{\sqrt2}(1,-1)}/1} {
  \node[left] at (-0.2,-1.15*\k) {$\t$};
  \fill[qa!28] (0,-1.15*\k-0.32) rectangle (\a,-1.15*\k+0.32); \fill[qb!28] (\a,-1.15*\k-0.32) rectangle (\a+\b,-1.15*\k+0.32);
  \draw[ink] (0,-1.15*\k-0.32) rectangle (4,-1.15*\k+0.32);
  \node[right] at (4.3,-1.15*\k) {value $\v$};}
\node[qa] at (2,0) {100\,\% of 3}; \node[qa] at (1,-1.15) {50\,\% of 3}; \node[qb] at (3,-1.15) {50\,\% of 1}; \node[qb] at (2,-2.3) {100\,\% of 1};
\draw[ink] (2,-1.47)--(2,-0.83);
\end{tikzpicture}
"""

# 3.4: X = [2 1; 1 2] sends the unit circle to an ellipse with half axes 3 and 1
F["fig-stretch"] = r"""
\begin{tikzpicture}[x=0.85cm,y=0.85cm,>=Stealth]
\draw[gr,->] (-1.5,0)--(1.7,0); \draw[gr,->] (0,-1.5)--(0,1.7);
\draw[ink,thick] (0,0) circle (1); \draw[qa,very thick,->] (0,0)--(45:1); \draw[qb,very thick,->] (0,0)--(-45:1);
\node at (0,-2.4) {all $z$ with length 1};
\draw[ink,thick,->] (2.2,0)--node[above] {$X$} (3.3,0);
\begin{scope}[xshift=6.2cm]
\draw[gr,->] (-2.7,0)--(2.9,0); \draw[gr,->] (0,-2.7)--(0,2.9);
\draw[ink,thick,rotate=45] (0,0) ellipse (3 and 1);
\draw[qa,very thick,->] (0,0)--(45:3) node[right=2pt] {$\sigma_1=3$}; \draw[qb,very thick,->] (0,0)--(-45:1) node[below right] {$\sigma_2=1$};
\node at (0.3,-3.2) {all $Xz$};
\end{scope}
\end{tikzpicture}
"""

# 4.3: the tree of the 2024 sample question, as printed
F["fig-tree31"] = r"""
\begin{tikzpicture}[x=0.95cm,y=1.25cm,n/.style={circle,draw=ink,thick,minimum size=7mm,inner sep=0pt,fill=white}]
\foreach \k/\t in {0/MAX,1/MIN,2/MAX,3/MIN,4/MAX} \node[gr,left] at (-0.8,-\k) {\t};
\node[n] (a) at (4,0) {a}; \node[n] (b) at (1.5,-1) {b}; \node[n] (c) at (4.2,-1) {c}; \node[n] (d) at (7,-1) {d};
\node[n] (e) at (0.8,-2) {e}; \node[n,label=below:2] (f) at (2.2,-2) {f}; \node[n,label=below:6] (g) at (3.5,-2) {g}; \node[n] (h) at (4.9,-2) {h}; \node[n,label=below:1] (i) at (6.3,-2) {i}; \node[n] (j) at (7.7,-2) {j};
\node[n,label=below:3] (k) at (0.1,-3) {k}; \node[n,label=below:0] (l) at (1.5,-3) {l}; \node[n] (m) at (4.2,-3) {m}; \node[n,label=below:6] (nn) at (5.6,-3) {n}; \node[n,label=below:2] (o) at (7,-3) {o}; \node[n,label=below:15] (p) at (8.4,-3) {p};
\node[n,label=below:1] (q) at (3.6,-4) {q}; \node[n,label=below:6] (r) at (4.8,-4) {r};
\draw[thick] (a)--(b) (a)--(c) (a)--(d) (b)--(e) (b)--(f) (c)--(g) (c)--(h) (d)--(i) (d)--(j) (e)--(k) (e)--(l) (h)--(m) (h)--(nn) (j)--(o) (j)--(p) (m)--(q) (m)--(r);
\end{tikzpicture}
"""

# B3: flat without an extreme, a product that heals the corner, and the corner itself
F["fig-flat-corner"] = r"""
\begin{tikzpicture}[>=Stealth]
\begin{scope}[x=0.75cm,y=0.11cm]
\draw[gr,->] (-1.4,0)--(4.4,0); \draw[moss,very thick,domain=-1.15:4.1,samples=100] plot (\x,{\x*\x*\x*\x-4*\x*\x*\x});
\fill[qb] (0,0) circle (2.6pt) node[above right] {flat, no extreme}; \fill[qa] (3,-27) circle (2.6pt) node[below] {min at 3}; \node at (1.4,-38) {$x^{4}-4x^{3}$};
\end{scope}
\begin{scope}[xshift=6.3cm,yshift=-0.9cm,x=1.1cm,y=1.1cm]
\draw[gr,->] (-1.5,0)--(1.6,0); \draw[moss,very thick,domain=-1.3:0,samples=40] plot (\x,{-\x*\x}); \draw[moss,very thick,domain=0:1.3,samples=40] plot (\x,{\x*\x});
\fill[qa] (0,0) circle (2.6pt) node[above left] {slope 0}; \node at (0,-3) {$x\,|x|$};
\end{scope}
\begin{scope}[xshift=10.6cm,yshift=-0.9cm,x=1.1cm,y=1.1cm]
\draw[gr,->] (-1.5,0)--(1.6,0); \draw[moss,very thick] (-1.3,1.3)--(0,0)--(1.3,1.3);
\fill[qb] (0,0) circle (2.6pt) node[below] {corner: slopes $-1$ and $1$}; \node at (0,-3) {$|x|$};
\end{scope}
\end{tikzpicture}
"""

# 3.3: the height at -2 is what the height at 2 leaves up to 1
F["fig-half-turn"] = r"""
\begin{tikzpicture}[>=Stealth,x=0.95cm,y=3.3cm]
\draw[gr,dashed] (-4.2,1)--(4.4,1) node[right,ink] {1};
\draw[gr,->] (-4.4,0)--(4.6,0) node[right] {$x$}; \draw[gr,->] (0,0)--(0,1.15);
\draw[moss,very thick,domain=-4.2:4.2,samples=90] plot (\x,{1/(1+exp(-\x))});
\draw[qa,line width=2.4pt] (-2,0)--(-2,0.119); \draw[qa,line width=2.4pt] (2,0.881)--(2,1);
\draw[qb,line width=2.4pt] (2,0)--(2,0.881);
\fill[ink] (0,0.5) circle (2.4pt) node[right=2pt] {$\frac12$};
\node[qa,above left] at (-1.7,0.13) {$f(-2)=0.119$}; \node[qa,above] at (2,1.01) {the same 0.119}; \node[qb,right] at (2.05,0.45) {$f(2)=0.881$};
\node[below] at (-2,0) {$-2$}; \node[below] at (2,0) {$2$};
\end{tikzpicture}
"""

# 3.4: X stretches the unit square to area 3; X^T stretches that by 3 again
F["fig-area-twice"] = r"""
\begin{tikzpicture}[>=Stealth,x=0.62cm,y=0.62cm]
\draw[ink,fill=leaf,thick] (0,0) rectangle (1,1); \node at (0.5,-0.6) {area 1};
\draw[->,qb,very thick] (1.7,0.5)--node[above] {$X$} (3.3,0.5);
\begin{scope}[xshift=2.4cm]
\draw[ink,fill=peach,thick] (0,0)--(2,1)--(3,3)--(1,2)--cycle; \node at (1.4,-0.6) {area \textcolor{qb}{3}};
\end{scope}
\draw[->,qa,very thick] (7.4,1.2)--node[above] {$X^T$} (9,1.2);
\begin{scope}[xshift=5.9cm]
\draw[ink,fill=peach,thick] (0,0)--(5,4)--(9,9)--(4,5)--cycle; \node[right] at (3.4,1.5) {area $\textcolor{qb}{3}\cdot\textcolor{qa}{3}=9$};
\end{scope}
\end{tikzpicture}
"""

# 4.4: the best line passes through the point of the means; measured from there, it is a line through the origin
F["fig-shift-origin"] = r"""
\begin{tikzpicture}[>=Stealth,x=1.5cm,y=0.62cm]
\draw[gr,->] (0,0)--(4.1,0) node[right] {$x$}; \draw[gr,->] (0,-1.3)--(0,8) node[left] {$y$};
\draw[moss,very thick] (0,-1)--(3.5,7.75);
\draw[gr,dashed,thick] (0.5,4)--(3.9,4) node[right] {$y=\bar y$}; \draw[gr,dashed,thick] (2,-0.6)--(2,7.6) node[above] {$x=\bar x$};
\foreach \x/\y in {1/2,2/3,3/7} \fill[ink] (\x,\y) circle (2.4pt);
\fill[qb] (2,4) circle (3.2pt) node[above left] {$(\bar x,\bar y)=(2,4)$};
\draw[->,qc,very thick] (2,4.0)--(3,4.0) node[below,midway] {$+1$}; \draw[->,qa,very thick] (3,4)--(3,6.95) node[right,midway] {$+3$};
\node[below] at (1,0) {1}; \node[below right] at (2,0) {2}; \node[below] at (3,0) {3}; \node[left] at (0,-1) {$a=-1$};
\end{tikzpicture}
"""


def build(name, body):
    with tempfile.TemporaryDirectory() as tmp:
        tex = Path(tmp) / "f.tex"
        tex.write_text(HEAD + body + "\n\\end{document}\n")
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "f.tex"], cwd=tmp,
                           capture_output=True, text=True)
        if r.returncode:
            print(r.stdout[-2500:])
            sys.exit("figure %s failed" % name)
        shutil.copyfile(Path(tmp) / "f.pdf", OUT / f"{name}.pdf")
    print("built", name)


def main():
    OUT.mkdir(exist_ok=True)
    names = sys.argv[1:] or list(F)
    for n in names:
        build(n, F[n])


if __name__ == "__main__":
    main()
