"""Write the exact Week 5, Day 2 diagrams as standalone TikZ files in assets/ (compiled by make_assets.py)."""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
HEAD = r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{fontspec,unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-SemiBold,ItalicFont=*-MediumItalic,Scale=0.92]
\setmathfont{LibertinusMath-Regular.otf}
\definecolor{ink}{HTML}{1D3127}\definecolor{qa}{HTML}{1F6B45}\definecolor{qb}{HTML}{C0341D}
\definecolor{qc}{HTML}{1F5FA8}\definecolor{qd}{HTML}{7A2E8E}\definecolor{grey}{HTML}{6B7687}
\definecolor{sea}{HTML}{DDEBDD}\definecolor{straw}{HTML}{F6CFC5}\definecolor{rasp}{HTML}{E8890C}\definecolor{stone}{HTML}{D3D9E2}\definecolor{sky}{HTML}{D3E3F5}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric}
\begin{document}\begin{tikzpicture}[color=ink,>={Stealth[length=2.6mm]},lab/.style={font=\sffamily\small},
 tile/.style={draw=ink,line width=0.9pt},
 pl/.style={circle,draw=ink,line width=1.3pt,minimum size=8.5mm,inner sep=0pt,fill=white},
 lf/.style={rectangle,draw=ink,line width=1.3pt,minimum size=6.6mm,inner sep=1pt,fill=white},
 ln/.style={line width=1.3pt},cutln/.style={line width=1.3pt,dash pattern=on 1.4pt off 2pt}]
"""
TAIL = "\n\\end{tikzpicture}\\end{document}\n"
FIGS = {}

# the GATE tree of 2026 Q.30, drawn again: MAX triangles up, MIN triangles down
FIGS["gate-tree"] = r"""
\tikzset{mx/.style={regular polygon,regular polygon sides=3,draw=ink,line width=1.1pt,minimum size=7.5mm,inner sep=0pt,fill=white},mn/.style={mx,shape border rotate=180}}
\node[mx] (r) at (0,0) {};\node[anchor=east] at (-4.6,0) {MAX};\node[anchor=east] at (-4.6,-1.7) {MIN};
\foreach \i/\x in {1/-3.4,2/0,3/3.4} {\node[mn] (m\i) at (\x,-1.7) {};}
\draw[->,line width=0.9pt] (r)--(m1) node[midway,above left=-1pt] {1};\draw[->,line width=0.9pt] (r)--(m2) node[midway,left=1pt] {2};\draw[->,line width=0.9pt] (r)--(m3) node[midway,above right=-1pt] {3};
\foreach \i/\x/\a/\b/\c in {1/-3.4/8/6/-1,2/0/1/5/7,3/3.4/-4/-3/-12} {
  \foreach \k/\d/\v in {1/-1.1/\a,2/0/\b,3/1.1/\c} {\node[mx] (l) at (\x+\d,-3.6) {};\node at (\x+\d,-4.25) {$\v$};
    \draw[->,line width=0.9pt] (m\i)--(l);}
  \node at (\x-0.78,-2.5) {1};\node at (\x-0.17,-2.75) {2};\node at (\x+0.78,-2.5) {3};}
"""

# the two groups and the two results, with shares
FIGS["setup-tree"] = r"""
\tikzset{bx/.style={draw=ink,line width=1.1pt,rounded corners=2pt,minimum height=6.5mm,inner xsep=5pt,fill=white,font=\sffamily\small}}
\node[bx] (a) at (0,0) {all};\node[bx] (s) at (2.7,1.1) {sick};\node[bx] (h) at (2.7,-1.1) {healthy};
\draw[ln] (a.east)--(s.west) node[midway,above left=-2pt,text=qa] {$0.04$};\draw[ln] (a.east)--(h.west) node[midway,below left=-2pt] {$0.96$};
\foreach \n/\y/\t/\c in {sp/1.65/{$+$}/qb,sn/0.55/{$-$}/grey,hp/-0.55/{$+$}/qc,hn/-1.65/{$-$}/grey} {\node[draw=\c,circle,line width=1.2pt,minimum size=6.5mm,inner sep=0pt,text=\c] (\n) at (5.6,\y) {\t};}
\draw[ln,qb] (s.east)--(sp) node[midway,above] {$0.75$};\draw[ln,grey] (s.east)--(sn) node[midway,below] {$0.25$};
\draw[ln,qc] (h.east)--(hp) node[midway,above] {$0.125$};\draw[ln,grey] (h.east)--(hn) node[midway,below] {$0.875$};
\node[anchor=west,text=qb] at (6.1,1.65) {$0.03$};\node[anchor=west,text=qc] at (6.1,-0.55) {$0.12$};
\draw[qd,line width=1.2pt] (7.1,1.75)--(7.3,1.75)--(7.3,-0.65)--(7.1,-0.65);\node[anchor=west,text=qd] at (7.4,0.55) {$0.15$};
"""

# recall: the row; precision: the column
FIGS["setup-row-column"] = r"""
\foreach \r/\c/\v/\f in {0/0/21/straw,0/1/7/white,1/0/3/white,1/1/49/sea} {\draw[tile,fill=\f] (\c*1.3,-\r*0.9) rectangle +(1.3,-0.9);\node at (\c*1.3+0.65,-\r*0.9-0.45) {$\v$};}
\node[lab,anchor=base] at (0.65,0.25) {“spam”};\node[lab,anchor=base] at (1.95,0.25) {“normal”};
\node[lab,anchor=east] at (-0.15,-0.45) {spam};\node[lab,anchor=east] at (-0.15,-1.35) {normal};
\draw[qb,line width=1.8pt] (-0.05,0.05) rectangle (2.65,-0.95);\draw[qc,line width=1.8pt] (-0.12,0.1) rectangle (1.35,-1.87);
\node[anchor=west,text=qb] at (2.75,-0.45) {row: $28$};\node[anchor=north,text=qc] at (0.62,-1.95) {column: $24$};
"""

# row minima of the move table
FIGS["setup-minima"] = r"""
\foreach \r/\a/\b/\c in {0/16/12/14,1/22/9/15,2/13/11/18} {\foreach \k/\v in {0/\a,1/\b,2/\c} {\draw[tile,fill=sea!60] (\k*0.95,-\r*0.75) rectangle +(0.95,-0.75);\node at (\k*0.95+0.475,-\r*0.75-0.375) {$\v$};}
  \pgfmathtruncatemacro{\n}{\r+1}\node[anchor=east] at (-0.15,-\r*0.75-0.375) {$\n$};}
\foreach \k in {0,1,2} {\pgfmathtruncatemacro{\n}{\k+1}\node at (\k*0.95+0.475,0.3) {$\n$};}
\foreach \r/\k/\v/\c in {0/1/12/qa,1/1/9/qb,2/1/11/qc} {\draw[\c,line width=1.9pt] (\k*0.95+0.06,-\r*0.75-0.06) rectangle +(0.83,-0.63);
  \draw[->,\c,line width=1pt] (2.95,-\r*0.75-0.375)--(3.5,-\r*0.75-0.375);\node[anchor=west,text=\c] at (3.55,-\r*0.75-0.375) {$\v$};}
\node[anchor=west,text=qd,lab] at (4.25,-0.375) {largest: strategy 1};
"""

# two splits of 126
FIGS["setup-split"] = r"""
\foreach \r/\a/\b/\c/\u/\v/\w/\s in {0/2/9/7/qa/qc/qb/18,1/3/6/7/qa/qa/qb/16} {
  \foreach \k/\d/\q in {0/\a/\u,1/\b/\v,2/\c/\w} {\draw[tile,fill=sea!60] (\k*1.05,-\r*1.05) rectangle +(0.78,-0.78);\node[text=\q,font=\large] at (\k*1.05+0.39,-\r*1.05-0.39) {$\d$};}
  \node[anchor=west] at (3.15,-\r*1.05-0.39) {product $126$, sum $\s$};}
"""


# solution: negative results among 1000 people
FIGS["sol-negative"] = r"""
\tikzset{bx/.style={draw=ink,line width=1.1pt,minimum height=7mm,inner xsep=5pt,fill=white,font=\sffamily\small}}
\node[bx] (a) at (0,0) {1000};\node[bx] (s) at (3,0.9) {sick 250};\node[bx] (h) at (3,-0.9) {healthy 750};
\node[bx,fill=straw] (sn) at (6.6,0.9) {$-$ : 40};\node[bx,fill=sea] (hn) at (6.6,-0.9) {$-$ : 660};
\draw[ln] (a.east)--(s.west);\draw[ln] (a.east)--(h.west);\draw[ln,qb] (s)--(sn) node[midway,above] {$0.16$};\draw[ln,qa] (h)--(hn) node[midway,above] {$0.88$};
\node[anchor=west,text=qd] at (8,0) {$40/700$};
"""

FIGS["sol-spam"] = r"""
\foreach \r/\c/\v/\f in {0/0/45/sea,0/1/5/straw,1/0/15/straw,1/1/135/sea} {\draw[tile,fill=\f] (\c*1.4,-\r*0.9) rectangle +(1.4,-0.9);\node at (\c*1.4+0.7,-\r*0.9-0.45) {$\v$};}
\node[lab,anchor=base] at (0.7,0.25) {“spam”};\node[lab,anchor=base] at (2.1,0.25) {“normal”};
\node[lab,anchor=east] at (-0.15,-0.45) {spam};\node[lab,anchor=east] at (-0.15,-1.35) {normal};
\node[anchor=west] at (2.95,-0.45) {$50$};\node[anchor=west] at (2.95,-1.35) {$150$};\node[anchor=north] at (0.7,-1.9) {$60$};\node[anchor=north] at (2.1,-1.9) {$140$};
"""

FIGS["sol-levels"] = r"""
\tikzset{nd/.style={draw=ink,line width=1.1pt,minimum size=7.5mm,inner sep=1pt,fill=white}}
\node[nd,fill=sea] (r) at (0,0) {6};\node[nd] (a) at (-2.8,-1.3) {4};\node[nd,fill=sea] (b) at (2.8,-1.3) {6};
\node[nd] (c) at (-4.2,-2.6) {7};\node[nd] (d) at (-1.4,-2.6) {4};\node[nd,fill=sea] (e) at (1.4,-2.6) {6};\node[nd] (f) at (4.2,-2.6) {9};
\foreach \x/\y in {r/a,r/b,a/c,a/d,b/e,b/f} \draw[ln] (\x)--(\y);
\foreach \n/\t in {c/{2, 7},d/{4, 1},e/{5, 6},f/{9, 3}} \node[anchor=north,text=grey] at (\n.south) {\t};
\node[anchor=west,lab] at (5.1,0) {MAX};\node[anchor=west,lab] at (5.1,-1.3) {MIN};\node[anchor=west,lab] at (5.1,-2.6) {MAX};
"""

FIGS["sol-splits48"] = r"""
\foreach \r/\a/\b/\c/\s/\f in {0/1/6/8/15/straw,1/2/3/8/13/white,2/2/4/6/12/white,3/3/4/4/11/white} {
  \foreach \k/\d in {0/\a,1/\b,2/\c} {\draw[tile,fill=\f] (\k*0.9,-\r*0.85) rectangle +(0.7,-0.7);\node at (\k*0.9+0.35,-\r*0.85-0.35) {$\d$};}
  \node[anchor=west] at (2.8,-\r*0.85-0.35) {sum $\s$};}
"""


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, body in FIGS.items():
        (ASSETS / f"{name}.tikz.tex").write_text(HEAD + body + TAIL)
    print("wrote", len(FIGS), "TikZ sources")


if __name__ == "__main__":
    main()
