"""Write the exact Week 3, Day 1 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=4pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{XCharter}[Extension=.otf,UprightFont=*-Roman,BoldFont=*-Bold,ItalicFont=*-Italic,BoldItalicFont=*-BoldItalic]
\setsansfont{Montserrat}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic]
\setmathfont{XCharter-Math.otf}
\definecolor{indigo}{HTML}{3B2F7A}\definecolor{coral}{HTML}{D9472F}\definecolor{saffron}{HTML}{E5A82E}
\definecolor{teal}{HTML}{23806F}\definecolor{slate}{HTML}{5E6170}\definecolor{ink}{HTML}{22212B}
\definecolor{lav}{HTML}{E6E1F4}\definecolor{paleteal}{HTML}{DCEFEA}\definecolor{cream}{HTML}{FBF3DE}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric,shapes.misc,patterns,decorations.markings}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.2mm]},lab/.style={font=\sffamily\small},
  ent/.style={draw=indigo,line width=1.1pt,fill=lav,minimum width=17mm,minimum height=7mm,font=\sffamily\bfseries\small,text=indigo},
  att/.style={ellipse,draw=teal,line width=0.8pt,fill=white,inner sep=1.5pt,minimum height=5.5mm,font=\small},
  mv/.style={att,double,double distance=1.3pt},
  rel/.style={diamond,aspect=1.9,draw=coral,line width=1.1pt,fill=coral!10,inner sep=1.5pt,font=\sffamily\small,text=coral!80!black}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

FIGS["setup-patient"] = r"""
\node[ent] (p) at (0,0) {patient};
\node[att] (a) at (-2.6,1.2) {\underline{pid}};
\node[att] (b) at (-0.9,1.6) {pname};
\node[att] (c) at (0.9,1.6) {city};
\node[mv] (d) at (2.6,1.2) {phone};
\foreach \x in {a,b,c,d} {\draw[teal,line width=0.8pt] (p) -- (\x);}
\node[lab,text=slate,font=\sffamily\scriptsize,anchor=north] at (0,-0.55) {underline: primary key\quad double ellipse: multivalued};
"""

FIGS["setup-clubs"] = r"""
\node[lab,text=indigo,font=\sffamily\bfseries\small] at (0,2.75) {teacher};
\node[lab,text=teal,font=\sffamily\bfseries\small] at (3.6,2.75) {club};
\foreach \n/\y in {t1/2,t2/1,t3/0} {\node[circle,draw=indigo,fill=lav,line width=1pt,minimum size=7mm,font=\small] (\n) at (0,\y) {$\n$};}
\foreach \n/\y in {c1/2.25,c2/1.25,c3/0.25,c4/-0.75} {\node[circle,draw=teal,fill=paleteal,line width=1pt,minimum size=7mm,font=\small] (\n) at (3.6,\y) {$\n$};}
\foreach \a/\b in {t1/c1,t1/c2,t2/c2,t3/c3} {\draw[coral,line width=1.3pt] (\a) -- (\b);}
\node[lab,text=slate,font=\sffamily\scriptsize,anchor=west] at (4.05,-0.75) {no line};
"""

def table(x, y, name, cols, rows, widths, shade=(), color="indigo", nameabove=True):
    """A small table drawn cell by cell; shade = set of (row, col) to tint coral."""
    out = []
    total = sum(widths)
    h = 0.5
    if nameabove:
        out.append(r"\node[anchor=south west,font=\sffamily\bfseries\small,text=%s] at (%g,%g) {%s};" % (color, x, y + 0.02, name))
    out.append(r"\fill[%s!14] (%g,%g) rectangle (%g,%g);" % (color, x, y, x + total, y - h))
    cx = x
    for k, (c, w) in enumerate(zip(cols, widths)):
        out.append(r"\node[font=\sffamily\footnotesize\bfseries,text=%s] at (%g,%g) {%s};" % (color, cx + w / 2, y - h / 2, c))
        cx += w
    for r, row in enumerate(rows):
        cx = x
        for k, (v, w) in enumerate(zip(row, widths)):
            top = y - h * (r + 1)
            if (r, k) in shade:
                out.append(r"\fill[coral!22] (%g,%g) rectangle (%g,%g);" % (cx, top, cx + w, top - h))
            out.append(r"\node[font=\small] at (%g,%g) {%s};" % (cx + w / 2, top - h / 2, v))
            cx += w
    n = len(rows) + 1
    out.append(r"\draw[%s,line width=0.9pt] (%g,%g) -- (%g,%g);" % (color, x, y, x + total, y))
    out.append(r"\draw[%s!60,line width=0.5pt] (%g,%g) -- (%g,%g);" % (color, x, y - h, x + total, y - h))
    out.append(r"\draw[%s,line width=0.9pt] (%g,%g) -- (%g,%g);" % (color, x, y - n * h, x + total, y - n * h))
    return "\n".join(out)


FIGS["setup-repeat-rows"] = table(0, 0, "teacher, with the club folded in", ["tid", "tname", "club"],
                                  [["t1", "Rao", "c1"], ["t1", "Rao", "c2"], ["t2", "Sen", "c2"], ["t3", "Iyer", "c3"]],
                                  [1.3, 1.6, 1.3], shade={(0, 0), (0, 1), (1, 0), (1, 1)}) + r"""
\draw[coral,line width=1pt] (4.4,-0.55) -- (4.4,-1.45);
\node[lab,text=coral,anchor=west,align=left,font=\sffamily\scriptsize] at (4.5,-1.0) {t1 twice:\\tid is no\\longer a key};
"""

FIGS["setup-shop"] = r"""
\node[ent] (cu) at (0,0) {customer};
\node[rel] (pl) at (2.9,0) {places};
\node[ent] (or) at (5.8,0) {order};
\node[rel] (co) at (5.8,-1.9) {contains};
\node[ent] (pr) at (5.8,-3.8) {product};
\draw[->,indigo,line width=1pt] (pl) -- (cu);
\draw[indigo,line width=0.8pt,double,double distance=1.6pt] (or) -- (pl);
\draw[indigo,line width=1pt] (or) -- (co);
\draw[indigo,line width=1pt] (co) -- (pr);
\node[att] (a1) at (-0.9,1.25) {\underline{cid}}; \node[att] (a2) at (0.9,1.25) {cname};
\node[att] (b1) at (4.9,1.25) {\underline{oid}}; \node[att] (b2) at (6.7,1.25) {odate};
\node[att] (q) at (7.8,-1.9) {qty};
\node[att] (c1) at (3.8,-3.8) {\underline{pcode}}; \node[att] (c2) at (5.8,-5.0) {pname}; \node[mv] (c3) at (7.9,-3.8) {colour};
\foreach \e/\a in {cu/a1,cu/a2,or/b1,or/b2,co/q,pr/c1,pr/c2,pr/c3} {\draw[teal,line width=0.8pt] (\e) -- (\a);}
\node[lab,text=slate,font=\sffamily\scriptsize,anchor=north west,align=left] at (-0.9,-0.75) {arrow: at most one customer\\double line: every order takes part\\double ellipse: multivalued};
"""

FIGS["worked-shop"] = "\n".join([
    table(0, 0, "customer", ["cid", "cname"], [], [1.3, 1.6]),
    table(3.6, 0, "order", ["oid", "odate", "cid"], [], [1.2, 1.4, 1.2], shade={(-1, 2)}),
    table(0, -1.4, "product", ["pcode", "pname"], [], [1.5, 1.6]),
    table(3.6, -1.4, "product\\_colour", ["pcode", "colour"], [], [1.5, 1.6], color="teal"),
    table(0, -2.8, "contains", ["oid", "pcode", "qty"], [], [1.2, 1.5, 1.1], color="coral"),
]) + r"""
\node[lab,text=slate,font=\sffamily\scriptsize,anchor=north west,align=left] at (4.2,-2.85) {cid in order: places is folded in\\(many to one, order total)};
"""

FIGS["setup-venn-pq"] = r"""
\fill[indigo!12] (0,0) circle (1.25); \fill[teal!14] (1.6,0) circle (1.25);
\begin{scope}\clip (0,0) circle (1.25); \fill[saffron!45] (1.6,0) circle (1.25);\end{scope}
\draw[indigo,line width=1.2pt] (0,0) circle (1.25); \draw[teal,line width=1.2pt] (1.6,0) circle (1.25);
\node[font=\sffamily\bfseries,text=indigo] at (-0.85,1.15) {$P$}; \node[font=\sffamily\bfseries,text=teal] at (2.45,1.15) {$Q$};
\node at (-0.45,0.35) {$1$}; \node at (-0.45,-0.4) {$2$}; \node at (0.8,0) {$5$};
\node at (2.05,0.35) {$6$}; \node at (2.05,-0.4) {$8$};
\draw[slate,line width=0.6pt] (-1.75,-1.6) rectangle (3.35,1.6);
"""

FIGS["look-cover-region"] = r"""
\def\A{(0,0.55) circle (1.2)}\def\B{(-0.75,-0.65) circle (1.2)}\def\C{(0.75,-0.65) circle (1.2)}
\fill[coral!55] \A;
\fill[white] \B; \fill[white] \C;
\draw[indigo,line width=1.2pt] \A; \draw[teal,line width=1.2pt] \B; \draw[saffron!85!black,line width=1.2pt] \C;
\node[font=\sffamily\bfseries,text=indigo] at (0,1.95) {$A$};
\node[font=\sffamily\bfseries,text=teal] at (-2.15,-0.9) {$B$};
\node[font=\sffamily\bfseries,text=saffron!75!black] at (2.15,-0.9) {$C$};
\node[text=coral!80!black,font=\Large\bfseries] at (0,1.15) {$\times$};
\node[lab,text=coral!80!black,anchor=west,align=left,font=\sffamily\scriptsize] at (1.3,1.35) {$A\setminus(B\cup C)$:\\must be empty};
"""

FIGS["setup-course-tables"] = "\n".join([
    table(0, 0, "Course", ["code"], [["C1"], ["C2"], ["C3"]], [1.3]),
    table(2.1, 0, "Lecture", ["code", "room"], [["C1", "R4"], ["C2", "R7"]], [1.2, 1.2], color="teal"),
    table(5.2, 0, "Lab", ["code", "bench"], [["C3", "B2"], ["C2", "B5"]], [1.2, 1.3], color="coral"),
])

FIGS["setup-hops"] = r"""
\draw[->,slate,line width=0.8pt] (-0.4,0) -- (6.9,0) node[right,text=ink] {$x$};
\foreach \k/\g in {0/1,1/4,2/2,3/6} {
  \draw[slate] (2*\k,0.08) -- (2*\k,-0.08) node[below,text=ink,font=\small] {$x_{\k}=\k$};
  \draw[indigo!35,dashed] (2*\k,0) -- (2*\k,0.4+0.4*\g);
  \fill[indigo] (2*\k,0.4+0.4*\g) circle (2.4pt);
  \node[font=\small,text=indigo,anchor=north west] at (2*\k+0.04,0.32+0.4*\g) {$g=\g$};}
\draw[->,coral,line width=1.2pt,shorten <=3pt,shorten >=3pt] (0,0.8) to[bend left=40] node[above,font=\small\bfseries,text=coral] {$+3$} (2,2.0);
\draw[->,coral,line width=1.2pt,shorten <=3pt,shorten >=3pt] (2,2.0) to[bend left=40] node[above,font=\small\bfseries,text=coral] {$-2$} (4,1.2);
\draw[->,coral,line width=1.2pt,shorten <=3pt,shorten >=3pt] (4,1.2) to[bend left=40] node[above left,font=\small\bfseries,text=coral] {$+4$} (6,2.8);
"""

FIGS["look-bound-bars"] = r"""
\draw[->,slate,line width=0.7pt] (0,0) -- (7.4,0) node[right,text=ink,font=\small] {$n$};
\draw[->,slate,line width=0.7pt] (0,0) -- (0,4.5) node[above,text=ink,font=\small] {bound};
\foreach \y in {1,2,3,4} {\draw[slate] (0,\y) -- (-0.08,\y) node[left,font=\footnotesize,text=slate] {\y};}
\foreach \n in {1,...,6} {
  \pgfmathsetmacro{\b}{4/\n}
  \fill[indigo] ({1.1*\n-0.38},0) rectangle ({1.1*\n-0.02},\b);
  \fill[saffron] ({1.1*\n+0.02},0) rectangle ({1.1*\n+0.38},2);
  \node[below,font=\footnotesize,text=slate] at ({1.1*\n},0) {\n};}
\fill[indigo] (4.2,4.25) rectangle (4.45,4.45); \node[anchor=west,font=\sffamily\scriptsize] at (4.5,4.35) {$p=2$: $4/n$};
\fill[saffron] (4.2,3.85) rectangle (4.45,4.05); \node[anchor=west,font=\sffamily\scriptsize] at (4.5,3.95) {$p=1$: always $2$};
\node[anchor=west,font=\sffamily\scriptsize,text=slate] at (4.2,3.5) {$C=1$ on $[0,2]$};
"""

FIGS["setup-line"] = r"""
\draw[->,slate,line width=0.7pt] (0,0) -- (3.1,0) node[right,text=ink] {$x$};
\draw[->,slate,line width=0.7pt] (0,0) -- (0,3.3) node[above,text=ink] {$y$};
\foreach \x in {0.5,1} {\draw[slate] (2.6*\x,0) -- (2.6*\x,-0.07) node[below,font=\footnotesize,text=slate] {\x};}
\foreach \y in {1,2,3,4,5} {\draw[slate] (0,0.56*\y) -- (-0.07,0.56*\y) node[left,font=\footnotesize,text=slate] {\y};}
\draw[teal,line width=1.6pt] (0,0) -- (2.6,2.8) node[right,font=\small,text=teal] {$y=5x$};
\draw[coral,dashed,line width=0.9pt] (2.6,0) -- (2.6,2.8);
"""

FIGS["setup-sandwich"] = r"""
\draw[->,slate,line width=0.7pt] (-2.6,0) -- (2.7,0) node[right,text=ink] {$x$};
\draw[->,slate,line width=0.7pt] (0,0) -- (0,4.4) node[above,text=ink] {$y$};
\foreach \y in {1,2,3,4} {\draw[slate] (0,\y) -- (-0.07,\y) node[left,font=\footnotesize,text=slate] {\y};}
\foreach \x in {-1,1} {\draw[slate] (1.8*\x,0) -- (1.8*\x,-0.07) node[below,font=\footnotesize,text=slate] {\x};}
\draw[indigo,line width=1.4pt,domain=-1.3:1.3,samples=80,smooth] plot ({1.8*\x},{2+\x*\x}) node[right,font=\small,text=indigo] {$y=2+x^{2}$};
\draw[teal,line width=1.4pt,domain=-1.3:1.3,samples=80,smooth] plot ({1.8*\x},{2-\x*\x}) node[right,font=\small,text=teal] {$y=2-x^{2}$};
\draw[coral,line width=1.2pt,domain=-1.3:1.3,samples=200,smooth] plot ({1.8*\x},{2+0.7*\x*\x*sin(330*\x)});
\node[font=\small,text=coral] at (-2.1,2.35) {$u(x)$};
\fill[ink] (0,2) circle (1.8pt);
"""

def arrows_plane(body, lim=1.25, ticks=True):
    s = r"""
\draw[->,slate,line width=0.7pt] (-%(l)g,0) -- (%(l)g,0) node[right,text=ink] {$x_1$};
\draw[->,slate,line width=0.7pt] (0,-0.3) -- (0,%(l)g) node[above,text=ink] {$x_2$};
""" % {"l": lim * 2.4}
    return s + body


FIGS["setup-q-pair"] = arrows_plane(r"""
\draw[slate!50,dashed] (0,0) circle (2.4);
\draw[->,indigo,line width=1.6pt] (0,0) -- (1.44,1.92) node[above right,font=\small,text=indigo] {$q_1=(0.6,\,0.8)$};
\draw[->,coral,line width=1.6pt] (0,0) -- (-1.92,1.44) node[above left,font=\small,text=coral] {$q_2=(-0.8,\,0.6)$};
\draw[ink,line width=0.6pt] (0.18,0.24) -- ++(-0.24,0.18) -- ++(-0.18,-0.24);
\node[font=\scriptsize,text=slate] at (2.05,-0.25) {$1$};
""")

FIGS["setup-skew-basis"] = r"""
\draw[step=1,slate!25,line width=0.4pt] (-0.4,-0.4) grid (4.4,2.6);
\draw[->,slate,line width=0.7pt] (-0.4,0) -- (4.5,0) node[right,text=ink] {$x_1$};
\draw[->,slate,line width=0.7pt] (0,-0.4) -- (0,2.7) node[above,text=ink] {$x_2$};
\draw[->,indigo,line width=1.6pt] (0,0) -- (1,0) node[below,font=\small,text=indigo] {$v_1$};
\draw[->,teal,line width=1.6pt] (0,0) -- (1,1) node[above left,font=\small,text=teal] {$v_2$};
\draw[->,teal!60,line width=1.1pt,dashed] (1,0) -- (2,1);
\draw[->,teal!60,line width=1.1pt,dashed] (2,1) -- (3,2);
\fill[coral] (3,2) circle (2.5pt) node[right,font=\small,text=coral] {$v=(3,2)$};
\node[font=\scriptsize,text=slate,anchor=west] at (2.3,0.45) {1 step of $v_1$, 2 steps of $v_2$};
"""

FIGS["look-turned-frames"] = r"""
\draw[->,slate,line width=0.6pt] (-2.6,0) -- (2.8,0);
\draw[->,slate,line width=0.6pt] (0,-0.3) -- (0,2.8);
\foreach \t/\c/\l in {0/indigo/0^{\circ},30/teal/30^{\circ},60/coral/60^{\circ}} {
  \draw[->,\c,line width=1.5pt] (0,0) -- ({2.2*cos(\t)},{2.2*sin(\t)});
  \draw[->,\c,line width=1.5pt] (0,0) -- ({-2.2*sin(\t)},{2.2*cos(\t)});
  \node[font=\small,text=\c] at ({2.6*cos(\t+9)},{2.6*sin(\t+9)}) {$\l$};}
\draw[slate!50,dashed] (2.2,0) arc (0:180:2.2);
"""

for name, body in FIGS.items():
    (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
