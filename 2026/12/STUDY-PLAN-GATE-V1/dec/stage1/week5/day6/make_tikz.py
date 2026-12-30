"""Write the exact Week 5, Day 6 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{ink}{HTML}{33231C}\definecolor{qa}{HTML}{B3204F}\definecolor{qb}{HTML}{1F5C9E}
\definecolor{qc}{HTML}{1E7A5A}\definecolor{qd}{HTML}{7A3E93}\definecolor{grey}{HTML}{756C66}
\definecolor{sea}{HTML}{DCEBF8}\definecolor{straw}{HTML}{EFE8DF}\definecolor{rasp}{HTML}{C22A5B}\definecolor{stone}{HTML}{DCD6D0}\definecolor{sky}{HTML}{F9DCE6}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.6mm]},lab/.style={font=\sffamily\small},
 tile/.style={draw=ink,line width=0.9pt},
 pl/.style={circle,draw=ink,line width=1.3pt,minimum size=8.5mm,inner sep=0pt,fill=white},
 lf/.style={rectangle,draw=ink,line width=1.3pt,minimum size=6.6mm,inner sep=1pt,fill=white},
 ln/.style={line width=1.3pt},cutln/.style={line width=1.3pt,dash pattern=on 1.4pt off 2pt}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}


# a straight climb from a to b: from the height p to x, from the height 1/2 to the midpoint
FIGS["setup-straight"] = r"""
\begin{scope}[x=0.92cm,y=3.5cm]
\draw[->,line width=1pt] (-0.3,0)--(7.6,0) node[anchor=west] {$x$};\draw[->,line width=1pt] (0,-0.04)--(0,1.2) node[anchor=west] {$F(x)$};
\draw[grey,line width=0.7pt,dash pattern=on 2pt off 2pt] (0,1)--(6.4,1);
\draw[qc,line width=1.3pt] (0,0.3)--(2.5,0.3);\draw[->,qc,line width=1.3pt] (2.5,0.3)--(2.5,0.02);
\draw[grey,line width=1pt] (0,0.5)--(3.7,0.5);\draw[->,grey,line width=1pt] (3.7,0.5)--(3.7,0.02);
\draw[line width=2pt] (0,0)--(0.7,0)--(6.7,1)--(7.3,1);
\fill[qc] (2.5,0.3) circle (2.4pt);\fill[grey] (3.7,0.5) circle (2.4pt);
\node[anchor=east] at (-0.1,1) {$1$};\node[anchor=east,text=qc] at (-0.1,0.3) {$p$};\node[anchor=east] at (-0.1,0.52) {$\frac12$};
\node[anchor=north,text=qa] at (0.7,-0.03) {$a$};\node[anchor=north,text=qb] at (6.7,-0.03) {$b$};\node[anchor=north] at (2.5,-0.03) {$x$};\node[anchor=north] at (3.7,-0.03) {$m$};
\draw (6.7,-0.025)--(6.7,0.025);
\end{scope}
"""

# true value, mean of the predictions, four predictions: bias and variance on one line
FIGS["setup-split"] = r"""
\draw[line width=1pt] (-0.6,0)--(7.4,0);
\draw[qa,line width=1.6pt] (0.5,-0.55)--(0.5,1.3);\draw[qc,line width=1.6pt] (4.3,-0.55)--(4.3,1.3);
\foreach \x in {2.9,3.7,4.8,5.8} {\fill[qb] (\x,0) circle (3.4pt);}
\draw[<->,qa,line width=1.5pt] (0.5,0.95)--(4.3,0.95);\node[lab,text=qa,anchor=south] at (2.4,0.98) {bias};
\draw[<->,qb,line width=1.3pt] (4.3,0.42)--(5.8,0.42);\node[anchor=west,text=qb] at (5.95,0.45) {$\hat y-m$};
\node[anchor=north,text=qa] at (0.5,-0.58) {$t$};\node[anchor=north,text=qc] at (4.3,-0.58) {$m$};
\node[lab,anchor=north] at (0.5,-1.02) {true value};\node[lab,anchor=north] at (4.3,-1.02) {mean prediction};
"""


def _table(cols, rows, w=1.55, h=0.62):
    """a truth table: cols = [(head, colour)], rows = lists of (text, fill)"""
    out = []
    for c, (head, col) in enumerate(cols):
        out.append(r"\node[text=%s] at (%.2f,0) {%s};" % (col, c * w, head))
    for r, row in enumerate(rows, 1):
        for c, (t, fill) in enumerate(row):
            out.append(r"\node[draw=grey!60,line width=0.6pt,minimum width=%.2fcm,minimum height=%.2fcm,inner sep=0pt,fill=%s] at (%.2f,%.2f) {$%s$};" % (w, h, fill, c * w, -r * h, t))
    return "\n".join(out)


BITS = [(0, 0), (0, 1), (1, 0), (1, 1)]
FIGS["setup-arrows"] = _table(
    [("$P$", "qa"), ("$Q$", "qb"), (r"$Q\Rightarrow P$", "ink"), (r"$P\Rightarrow Q$", "ink"), ("both", "ink")],
    [[(p, "white"), (q, "white"), (int(not q or p), "white" if (not q or p) else "sky"), (int(not p or q), "white" if (not p or q) else "sky"), (int(p == q), "sea" if p == q else "white")] for p, q in BITS])

# n^2, then one row of n, one column of n and one corner
FIGS["setup-gap"] = r"""
\begin{scope}[x=0.58cm,y=0.58cm]
\fill[sky] (0,0) rectangle (5,5);\fill[sea] (0,5) rectangle (5,6);\fill[sea] (5,0) rectangle (6,5);\fill[qc!35] (5,5) rectangle (6,6);
\draw[grey!70,line width=0.5pt] (0,0) grid[step=0.58cm] (6,6);
\draw[qa,line width=1.7pt] (0,0) rectangle (5,5);\draw[qb,line width=1.5pt] (0,5) rectangle (5,6);\draw[qb,line width=1.5pt] (5,0) rectangle (6,5);\draw[qc,line width=1.7pt] (5,5) rectangle (6,6);
\node[text=qa,fill=sky,inner sep=2pt] at (2.5,2.5) {$n^2$};
\node[text=qb,anchor=south] at (2.5,6.1) {$n$};\node[text=qb,anchor=west] at (6.15,2.5) {$n$};\node[text=qc,anchor=west] at (6.15,5.6) {$1$};
\end{scope}
"""

# solution of reading 1, problem 2: the straight climb through (6, 1/4) and (12, 3/4)
FIGS["sol-straight"] = r"""
\begin{scope}[x=0.44cm,y=3.2cm]
\draw[->,line width=1pt] (-0.4,0)--(17.6,0) node[anchor=west] {$x$};\draw[->,line width=1pt] (0,-0.04)--(0,1.2) node[anchor=west] {$F(x)$};
\draw[qa,line width=1.1pt,dash pattern=on 2.4pt off 1.6pt] (15,1)--(15,0);
\foreach \x/\y in {6/0.25,12/0.75} {\draw[qb,line width=1pt] (0,\y)--(\x,\y)--(\x,0);}
\draw[line width=2pt] (0,0)--(3,0)--(15,1)--(17,1);
\foreach \x/\y in {6/0.25,12/0.75} {\fill[qb] (\x,\y) circle (2.6pt);}\fill[qa] (15,1) circle (2.6pt);
\foreach \y/\t in {0.25/\frac14,0.75/\frac34,1/1} {\node[anchor=east] at (-0.2,\y) {$\t$};\draw (-0.12,\y)--(0.12,\y);}
\foreach \x in {3,6,9,12} {\node[anchor=north] at (\x,-0.03) {$\x$};\draw (\x,-0.02)--(\x,0.02);}\node[anchor=north,text=qa] at (15,-0.03) {$15$};
\end{scope}
"""

# solution of reading 2, problem 2: 36(1-s)^2, 12 s^2 and their sum
FIGS["sol-shrink"] = r"""
\begin{scope}[x=6.4cm,y=0.1cm]
\draw[->,line width=1pt] (-0.03,0)--(1.2,0) node[anchor=west] {$s$};\draw[->,line width=1pt] (0,-1)--(0,40);
\draw[qa,line width=1.6pt] plot[domain=0:1.1,samples=50] (\x,{36*(1-\x)^2});
\draw[qb,line width=1.6pt] plot[domain=0:1.1,samples=50] (\x,{12*\x*\x});
\draw[line width=2pt] plot[domain=0:1.1,samples=60] (\x,{36*(1-\x)^2+12*\x*\x});
\draw[grey,line width=0.9pt,dash pattern=on 2pt off 2pt] (0.75,0)--(0.75,9);\fill (0.75,9) circle (2.6pt);\draw[fill=white,line width=1pt] (1,12) circle (2.4pt);
\node[anchor=north] at (0.75,-0.6) {$0.75$};\node[anchor=north] at (1,-0.6) {$1$};\node[anchor=north] at (0,-0.9) {$0$};
\foreach \y in {12,36} {\draw (-0.012,\y)--(0.012,\y);\node[anchor=east] at (-0.02,\y) {$\y$};}
\node[anchor=south] at (0.75,10) {$9$};\node[anchor=south] at (1,13.2) {$12$};
\node[lab,text=qa,anchor=west] at (0.03,8) {squared bias};\node[lab,text=qb,anchor=west] at (1.12,14.5) {variance};\node[lab,anchor=west] at (0.32,24) {sum};
\end{scope}
"""

# solution of reading 3, problem 3: the sentence and the four formulas, row by row
FIGS["sol-rows"] = _table(
    [("$K$", "ink"), ("$O$", "ink"), (r"\textsf{\small sentence}", "qb"), ("(A)", "ink"), ("(B)", "ink"), ("(C)", "ink"), ("(D)", "ink")],
    [[(k, "white"), (o, "white")] + [(int(v), ("sea" if v else "white") if i == 0 or v == (k == o) else "sky") for i, v in enumerate(
        (k == o, (not k or o) and (not o or k), k and o, (not k) == (not o), (k and o) or (not k and not o)))] for k, o in BITS], w=1.3)

# solution of reading 4, problem 4: the last digits of the squares
FIGS["sol-digits"] = "\n".join(
    r"\node[draw=%s,line width=%s,minimum size=6.2mm,inner sep=0pt,fill=%s] at (%.2f,0) {$%d$};\node[draw=%s,line width=%s,minimum size=6.2mm,inner sep=0pt,fill=%s] at (%.2f,-1.25) {$%d$};\draw[->,%s,line width=1pt] (%.2f,-0.36)--(%.2f,-0.88);"
    % (("qa", "1.6pt", "sky", 0.76 * d, d, "qa", "1.6pt", "sky", 0.76 * d, d * d % 10, "qa", 0.76 * d, 0.76 * d) if d * d % 10 == d else
       ("grey!60", "0.7pt", "white", 0.76 * d, d, "grey!60", "0.7pt", "white", 0.76 * d, d * d % 10, "grey!60", 0.76 * d, 0.76 * d)) for d in range(10)) + r"""
\node[lab,anchor=east] at (-0.45,0) {digit};\node[lab,anchor=east] at (-0.45,-1.25) {square ends in};
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
