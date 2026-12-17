"""Write the exact Week 3, Day 2 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=4pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmonofont{Inconsolatazi4}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{plum}{HTML}{5B1F5E}\definecolor{sky}{HTML}{1F5FB0}\definecolor{tang}{HTML}{E8701A}
\definecolor{olive}{HTML}{6E8B2A}\definecolor{slate}{HTML}{5C6170}\definecolor{ink}{HTML}{1F1D26}
\definecolor{palesky}{HTML}{E7EEF9}\definecolor{paleplum}{HTML}{F4EAF4}\definecolor{paleolive}{HTML}{EEF3E2}
\usetikzlibrary{arrows.meta,calc,positioning,decorations.pathreplacing}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.2mm]},lab/.style={font=\sffamily\small},
  filled/.style={circle,fill=#1,draw=#1,inner sep=0pt,minimum size=2.2mm},
  hollow/.style={circle,fill=white,draw=#1,line width=1pt,inner sep=0pt,minimum size=2.2mm}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}


def table(x, y, name, cols, rows, widths, shade=(), color="plum"):
    """A small table drawn cell by cell; shade = set of (row, col) to tint orange."""
    out = []
    total = sum(widths)
    h = 0.5
    out.append(r"\node[anchor=south west,font=\sffamily\bfseries\small,text=%s] at (%g,%g) {%s};" % (color, x, y + 0.02, name))
    out.append(r"\fill[%s!12] (%g,%g) rectangle (%g,%g);" % (color, x, y, x + total, y - h))
    cx = x
    for c, w in zip(cols, widths):
        out.append(r"\node[font=\sffamily\footnotesize\bfseries,text=%s] at (%g,%g) {%s};" % (color, cx + w / 2, y - h / 2, c))
        cx += w
    for r, row in enumerate(rows):
        cx = x
        for k, (v, w) in enumerate(zip(row, widths)):
            top = y - h * (r + 1)
            if (r, k) in shade:
                out.append(r"\fill[tang!22] (%g,%g) rectangle (%g,%g);" % (cx, top, cx + w, top - h))
            out.append(r"\node[font=\small] at (%g,%g) {%s};" % (cx + w / 2, top - h / 2, v))
            cx += w
    n = len(rows) + 1
    out.append(r"\draw[%s,line width=0.9pt] (%g,%g) -- (%g,%g);" % (color, x, y, x + total, y))
    out.append(r"\draw[%s!55,line width=0.5pt] (%g,%g) -- (%g,%g);" % (color, x, y - h, x + total, y - h))
    out.append(r"\draw[%s,line width=0.9pt] (%g,%g) -- (%g,%g);" % (color, x, y - n * h, x + total, y - n * h))
    return "\n".join(out)


# ---------- z-score ----------
FIGS["setup-marks-line"] = r"""
\draw[->,line width=0.9pt,slate] (-0.3,0) -- (8.4,0) node[right,lab,text=slate] {mark};
\foreach \v/\x in {20/0,30/1.3,40/2.6,50/3.9,60/5.2,70/6.5,80/7.8} {\draw[slate] (\x,0.08) -- (\x,-0.08) node[below,font=\small] {\v};}
\draw[plum,line width=1.6pt] (3.9,0.45) -- (3.9,-0.05);
\node[lab,text=plum,above] at (3.9,0.45) {mean 50};
\draw[sky,line width=1.1pt,|-|] (3.9,0.95) -- (5.2,0.95) node[midway,above,font=\sffamily\footnotesize,text=sky] {$\sigma=10$};
\draw[sky,line width=1.1pt,|-|] (2.6,0.95) -- (3.9,0.95) node[midway,above,font=\sffamily\footnotesize,text=sky] {$\sigma=10$};
\node[font=\sffamily\footnotesize,text=slate,below] at (2.6,-0.5) {$-1\sigma$};
\node[font=\sffamily\footnotesize,text=slate,below] at (5.2,-0.5) {$+1\sigma$};
"""

FIGS["look-shift-scale"] = r"""
\begin{scope}
\draw[slate,line width=0.8pt] (0,0) -- (5.6,0);
\foreach \x/\l in {1.0/{\bar A-\sigma},2.8/{\bar A},4.6/{\bar A+\sigma}} {\draw (\x,0.08)--(\x,-0.08) node[below,font=\footnotesize] {$\l$};}
\node[filled=tang] at (4.15,0) {};\node[above,font=\footnotesize,text=tang] at (4.15,0.05) {$v$};
\node[lab,anchor=east,text=plum] at (-0.15,0) {value};
\end{scope}
\draw[->,olive,line width=1pt] (2.8,-0.55) -- (2.8,-1.05) node[midway,right,font=\sffamily\scriptsize,text=olive] {shift: $-\bar A$};
\begin{scope}[yshift=-1.75cm]
\draw[slate,line width=0.8pt] (0,0) -- (5.6,0);
\foreach \x/\l in {1.0/{-\sigma},2.8/{0},4.6/{\sigma}} {\draw (\x,0.08)--(\x,-0.08) node[below,font=\footnotesize] {$\l$};}
\node[filled=tang] at (4.15,0) {};
\node[lab,anchor=east,text=plum] at (-0.15,0) {deviation};
\end{scope}
\draw[->,olive,line width=1pt] (2.8,-2.3) -- (2.8,-2.8) node[midway,right,font=\sffamily\scriptsize,text=olive] {scale: $\div\sigma$};
\begin{scope}[yshift=-3.5cm]
\draw[slate,line width=0.8pt] (0,0) -- (5.6,0);
\foreach \x/\l in {1.0/{-1},2.8/{0},4.6/{1}} {\draw (\x,0.08)--(\x,-0.08) node[below,font=\footnotesize] {$\l$};}
\node[filled=tang] at (4.15,0) {};\node[above,font=\footnotesize,text=tang] at (4.15,0.05) {$z$};
\node[lab,anchor=east,text=plum] at (-0.15,0) {z-score};
\end{scope}
"""

# ---------- relational algebra ----------
FIGS["setup-flight"] = table(0, 0, "Flight", ["fno", "src", "dst", "fare"],
                             [["F1", "COK", "DEL", "6000"], ["F2", "COK", "BLR", "2500"],
                              ["F3", "BOM", "DEL", "4500"], ["F4", "COK", "DEL", "3900"]], [1.1, 1.3, 1.3, 1.3])
FIGS["setup-visit"] = table(0, 0, "Visit", ["pid", "doctor", "day"],
                            [["P1", "Rao", "Mon"], ["P2", "Rao", "Tue"], ["P1", "Sen", "Tue"], ["P3", "Rao", "Mon"]],
                            [1.1, 1.5, 1.2])
FIGS["setup-enrol"] = (table(0, 0, "Student", ["sid", "sname"], [["S1", "Ira"], ["S2", "Jay"], ["S3", "Kim"]], [1.1, 1.4])
                       + "\n" + table(3.4, 0, "Enrol", ["sid", "cid"], [["S1", "C1"], ["S1", "C2"], ["S3", "C1"]],
                                      [1.1, 1.1], color="sky"))
FIGS["setup-chain"] = (table(0, 0, "Student", ["sid", "sname"], [["S1", "Ira"], ["S2", "Jay"], ["S3", "Kim"]], [1.0, 1.3])
                       + "\n" + table(2.9, 0, "Enrol", ["sid", "cid"],
                                      [["S1", "C1"], ["S2", "C2"], ["S3", "C3"], ["S2", "C3"]], [1.0, 1.0], color="sky")
                       + "\n" + table(5.5, 0, "Course", ["cid", "title", "dept"],
                                      [["C1", "DBMS", "CS"], ["C2", "Optics", "PHY"], ["C3", "Networks", "CS"]],
                                      [0.9, 1.7, 1.0], color="olive"))

# ---------- piecewise ----------
AX = r"""
\draw[->,slate,line width=0.7pt] (%(x0)g,0) -- (%(x1)g,0) node[right,font=\small] {$x$};
\draw[->,slate,line width=0.7pt] (0,%(y0)g) -- (0,%(y1)g) node[above,font=\small] {$y$};
"""
FIGS["setup-step-g"] = AX % dict(x0=-1.8, x1=3.4, y0=-0.4, y1=3.7) + r"""
\foreach \x in {1,2,3} {\draw[slate] (\x,0.06)--(\x,-0.06) node[below,font=\footnotesize] {\x};}
\foreach \y in {1,2,3} {\draw[slate] (0.06,\y)--(-0.06,\y) node[left,font=\footnotesize] {\y};}
\draw[sky,line width=1.5pt] (-1.5,-0.5+0) -- (1,2);
\draw[plum,line width=1.5pt] (1,3) -- (3.2,3);
\node[hollow=sky] at (1,2) {};\node[filled=plum] at (1,3) {};
\draw[slate,dotted] (1,0) -- (1,3);
\node[font=\small,text=sky,anchor=east] at (-0.15,0.75) {$x+1$};
\node[font=\small,text=plum,above] at (2.4,3) {$3$};
\node[font=\sffamily\scriptsize,text=slate,anchor=west] at (1.15,2) {left out};
\node[font=\sffamily\scriptsize,text=slate,anchor=north west] at (1.1,2.95) {included};
"""
FIGS["setup-smooth-v"] = AX % dict(x0=-1.6, x1=2.8, y0=-0.4, y1=3.9) + r"""
\foreach \x in {1,2} {\draw[slate] (\x,0.06)--(\x,-0.06) node[below,font=\footnotesize] {\x};}
\foreach \y in {1,2,3} {\draw[slate] (0.06,\y)--(-0.06,\y) node[left,font=\footnotesize] {\y};}
\draw[sky,line width=1.5pt,domain=-1.4:1,samples=60,smooth] plot (\x,{\x*\x});
\draw[plum,line width=1.5pt] (1,1) -- (2.4,3.8);
\node[filled=plum] at (1,1) {};
\node[font=\small,text=sky] at (-1.15,2.45) {$x^{2}$};
\node[font=\small,text=plum,anchor=west] at (2.05,2.7) {$2x-1$};
\node[font=\sffamily\scriptsize,text=slate,anchor=north west] at (1.08,0.92) {both slopes 2 at $x=1$};
"""
FIGS["setup-seam-z"] = AX % dict(x0=-2.2, x1=2.8, y0=-0.4, y1=4.6) + r"""
\foreach \y in {1,2,3} {\draw[slate] (0.06,\y)--(-0.06,\y) node[left,font=\footnotesize] {\y};}
\draw[sky,line width=1.5pt] (-2,3) -- (0,3);
\draw[plum,line width=1.5pt,dashed,domain=0:2.2,samples=40,smooth] plot (\x,{3+0.25*\x*\x});
\node[filled=plum] at (0,3) {};
\node[font=\small,text=sky,above] at (-1.1,3) {$3$};
\node[font=\small,text=plum,anchor=west] at (1.25,4.3) {$mx^{2}+nx+3$\ ?};
\node[font=\sffamily\scriptsize,text=slate,below right] at (0,2.95) {seam $x=0$};
"""
FIGS["setup-two-seams"] = AX % dict(x0=-1.8, x1=6.0, y0=-0.4, y1=3.6) + r"""
\foreach \x in {2,4} {\draw[slate] (\x,0.06)--(\x,-0.06) node[below,font=\footnotesize] {\x};}
\foreach \y in {1,2} {\draw[slate] (0.06,\y)--(-0.06,\y) node[left,font=\footnotesize] {\y};}
\draw[sky,line width=1.5pt] (-1.6,2) -- (0,2);
\draw[sky,line width=1.5pt] (4,2) -- (5.6,2);
\draw[plum,line width=1.5pt,dashed] (0,2) .. controls (1.2,2.9) and (2.8,1.2) .. (4,2);
\draw[slate,dotted] (4,0) -- (4,2);
\node[filled=plum] at (0,2) {};\node[filled=plum] at (4,2) {};
\node[font=\small,text=plum] at (2.0,2.9) {$ax^{2}+bx+c$\ ?};
\node[font=\small,text=sky,above] at (-0.9,2) {$2$};\node[font=\small,text=sky,above] at (4.9,2) {$2$};
\node[font=\sffamily\scriptsize,text=slate] at (0,-0.75) {seam};\node[font=\sffamily\scriptsize,text=slate] at (4,-0.75) {seam};
"""


# ---------- binary search ----------
def cells(vals, y=0, x0=0, w=0.8, idx=True, hi=(), dim=(), color="plum"):
    out = []
    for i, v in enumerate(vals):
        x = x0 + i * w
        fill = "tang!30" if i in hi else ("slate!12" if i in dim else "white")
        out.append(r"\draw[%s,line width=0.8pt,fill=%s] (%g,%g) rectangle (%g,%g);" % (color, fill, x, y, x + w, y + 0.6))
        if v != "":
            out.append(r"\node[font=\small] at (%g,%g) {%s};" % (x + w / 2, y + 0.3, v))
        if idx:
            out.append(r"\node[font=\sffamily\scriptsize,text=slate] at (%g,%g) {%d};" % (x + w / 2, y + 0.85, i))
    return "\n".join(out)


FIGS["setup-array9"] = cells([3, 8, 11, 17, 24, 31, 40, 52, 66], w=0.85) + r"""
\node[font=\sffamily\scriptsize,text=slate,anchor=east] at (-0.1,0.85) {index};
\node[font=\sffamily\small\bfseries,text=plum,anchor=east] at (-0.1,0.3) {data};
"""
FIGS["look-sides"] = (cells([""] * 8, y=1.6, hi=(3,), w=0.6) + "\n" + cells([""] * 7, y=0, hi=(3,), w=0.6) + r"""
\draw[decorate,decoration={brace,mirror,amplitude=4pt},sky,line width=0.9pt] (0,1.5) -- (1.8,1.5) node[midway,below=4pt,font=\sffamily\scriptsize,text=sky] {3};
\draw[decorate,decoration={brace,mirror,amplitude=4pt},sky,line width=0.9pt] (2.4,1.5) -- (4.8,1.5) node[midway,below=4pt,font=\sffamily\scriptsize,text=sky] {$4=\lfloor 8/2\rfloor$};
\draw[decorate,decoration={brace,mirror,amplitude=4pt},sky,line width=0.9pt] (0,-0.1) -- (1.8,-0.1) node[midway,below=4pt,font=\sffamily\scriptsize,text=sky] {3};
\draw[decorate,decoration={brace,mirror,amplitude=4pt},sky,line width=0.9pt] (2.4,-0.1) -- (4.2,-0.1) node[midway,below=4pt,font=\sffamily\scriptsize,text=sky] {$3=\lfloor 7/2\rfloor$};
\node[font=\sffamily\scriptsize,text=tang] at (2.1,2.65) {mid};\node[font=\sffamily\scriptsize,text=tang] at (2.1,-0.95) {mid};
\node[font=\sffamily\small,text=plum,anchor=east] at (-0.15,1.9) {$m=8$};
\node[font=\sffamily\small,text=plum,anchor=east] at (-0.15,0.3) {$m=7$};
""")
FIGS["look-halving-chain"] = "\n".join(
    [r"\node[draw=plum,line width=1pt,fill=%s,minimum width=9mm,minimum height=8mm,font=\small] (b%d) at (%g,0) {%s};"
     % ("tang!25" if v == "0" else "paleplum", i, i * 1.55, v) for i, v in enumerate(["16", "8", "4", "2", "1", "0"])]
    + [r"\draw[->,olive,line width=1pt] (b%d) -- (b%d) node[midway,above,font=\sffamily\scriptsize,text=olive] {+1};" % (i, i + 1)
       for i in range(5)]
    + [r"\node[font=\sffamily\scriptsize,text=slate] at (3.9,-0.85) {candidates left after each failed comparison: 5 comparisons};"])

for name, body in FIGS.items():
    (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
