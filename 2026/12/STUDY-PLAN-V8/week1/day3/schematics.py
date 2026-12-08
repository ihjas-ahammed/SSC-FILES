"""Exam-style line diagrams (circuitikz/TikZ) used instead of rendered pictures.

The three coupled amplifiers copy Mehta Figs 9.18, 9.24 and 9.28, so a student can
reproduce them in an exam. A name listed here replaces the image panel of the same name.
"""

# One CE stage with divider bias. x = position of the divider, transistor 2 units to the right.
def _stage(x, name, rc=True, divider=True):
    q = x + 2.1
    code = rf"""
\node[npn,tr circle] ({name}) at ({q},3) {{}};
\draw ({name}.E) -- ({q},1.9) node[circ]{{}} to[R,l_=$R_E$,-*] ({q},0);
\draw ({q},1.9) -- ({q + 0.95},1.9) to[C,l=$C_E$,-*] ({q + 0.95},0);
"""
    if divider:  # R1-R2 with their junction on the base lead
        code += rf"""
\draw ({x},6) to[R,l_=$R_1$,*-*] ({x},3) to[R,l_=$R_2$,-*] ({x},0);
\draw ({x},3) -- ({name}.B);
"""
    if rc:
        code += rf"""
\draw ({q},6) to[R,l_=$R_C$,*-] ({q},4.1) node[circ]{{}} -- ({name}.C);
"""
    return code


_SOURCE = r"""
\draw (0,0) to[sV,l=signal] (0,3);
"""

RC_COUPLED = (
    _SOURCE
    + r"""
\draw (0,3) to[C,l=$C_{in}$] (1.5,3);
\draw (0,0) -- (11.4,0);
\draw (1,6) -- (9.6,6) node[midway,above] {$+V_{CC}$};
"""
    + _stage(1.5, "Q1") + _stage(6.4, "Q2")
    + r"""
\draw (3.6,4.1) to[C,l=$C_C$] (5.3,4.1) -- (5.3,3) -- (6.4,3);
\draw (8.5,4.1) to[C,l=$C_C$] (10.4,4.1) to[short,-o] (11.4,4.1);
\draw (11.4,0) node[ocirc]{};
\draw[<->,>=stealth] (11.4,0.12) -- node[fill=white] {output} (11.4,3.98);
"""
)

TRANSFORMER_COUPLED = (
    _SOURCE
    + r"""
\draw (0,3) to[C,l=$C_{in}$] (1.5,3);
\draw (0,0) -- (10.55,0);
\draw (1,6) -- (10.1,6) node[pos=.45,above] {$+V_{CC}$};
"""
    + _stage(1.5, "Q1", rc=False) + _stage(7.0, "Q2", rc=False, divider=False)
    + r"""
% coupling transformer: P is the collector load of stage 1
\draw (3.6,6) node[circ]{} -- (3.6,5.5) to[L,l_=$P$] (3.6,4.3) -- (Q1.C);
\draw (4.35,4.3) to[L,l_=$S$] (4.35,5.5);
\draw[thick] (3.9,4.35) -- (3.9,5.45) (4.05,4.35) -- (4.05,5.45);
% second divider: its junction is above the base lead and feeds the secondary
\draw (7.0,6) to[R,l_=$R_1$,*-*] (7.0,3.8) to[R,l_=$R_2$,-*] (7.0,0);
% secondary: one end to the divider junction, the other to the second base
\draw (4.35,5.5) -- (5.6,5.5) -- (5.6,3.8) -- (7.0,3.8);
\draw (4.35,4.3) -- (5.0,4.3) -- (5.0,3) -- (6.85,3) arc (180:0:0.15) -- (Q2.B);
% output transformer
\draw (9.1,6) node[circ]{} -- (9.1,5.5) to[L] (9.1,4.3) -- (Q2.C);
\draw (9.85,4.3) to[L] (9.85,5.5);
\draw[thick] (9.4,4.35) -- (9.4,5.45) (9.55,4.35) -- (9.55,5.45);
\draw (9.85,5.5) to[short,-o] (10.9,5.5) (9.85,4.3) to[short,-o] (10.9,4.3);
\node[right] at (10.95,4.9) {output};
\node[align=center] at (4.0,7.2) {coupling transformer};
\node[align=center] at (10.0,7.2) {output transformer};
"""
)

# Mehta Fig. 9.28: three stages, npn - pnp - npn, collector wired straight to the next base.
DIRECT_COUPLED = r"""
\draw (0.9,6) -- (7.6,6) node[midway,above] {$+V_{CC}$};
\draw (0,0) -- (9.3,0);
\node[npn,tr circle] (T1) at (2,2.2) {};
\node[pnp,tr circle] (T2) at (4.6,3.6) {};
\node[npn,tr circle] (T3) at (7.2,2.2) {};
\node[right] at (2.55,2.2) {$T_1$};
\node[right] at (5.15,3.6) {$T_2$};
\node[right] at (7.75,2.2) {$T_3$};
\draw (2,6) node[circ]{} to[R,l_=$R_C$] (2,3.6) node[circ]{} -- (T1.C);
\draw (2,3.6) -- (T2.B);
\draw (T1.E) -- (2,0) node[circ]{};
\draw (4.6,6) node[circ]{} -- (T2.E);
\draw (T2.C) -- (4.6,2.2) node[circ]{} to[R,l_=$R_C$,-*] (4.6,0);
\draw (4.6,2.2) -- (T3.B);
\draw (7.2,6) node[circ]{} to[R,l_=$R_C$] (7.2,3.6) node[circ]{} -- (T3.C);
\draw (T3.E) -- (7.2,0) node[circ]{};
\draw (7.2,3.6) to[short,-o] (9.3,3.6);
\draw (9.3,0) node[ocirc]{};
\draw[<->,>=stealth] (9.3,0.12) -- node[fill=white] {output} (9.3,3.48);
\draw (T1.B) to[short,-o] (0,2.2);
\draw (0,0) node[ocirc]{};
\draw[<->,>=stealth] (0,0.12) -- node[fill=white] {signal} (0,2.08);
"""

STM = r"""
% tip and sample
\draw[thick,fill=black!8] (1.35,4.3) -- (2.25,4.3) -- (1.8,2.75) -- cycle;
\draw[thick,fill=black!8] (0.4,1.5) rectangle (3.2,2.25);
\node at (1.8,1.87) {sample};
\node[right] at (2.15,3.9) {tip};
\draw[<->,>=stealth] (2.35,2.27) -- (2.35,2.73) node[midway,right] {$d$};
\draw (1.8,2.75) -- (2.5,2.75);
% bias battery and ammeter close the loop
\draw (1.8,4.3) -- (1.8,4.8) -- (-0.8,4.8) to[rmeter,t=A,l_=$I$] (-0.8,2.6) to[battery1,l_=$V$] (-0.8,0.7) -- (1.8,0.7) -- (1.8,1.5);
% current against gap
\draw[->,>=stealth] (4.6,1.2) -- (8.3,1.2) node[below] {$d$};
\draw[->,>=stealth] (4.6,1.2) -- (4.6,4.6) node[left] {$I$};
\draw[very thick] plot[domain=4.85:8,samples=60] (\x,{1.3+3.0*exp(-1.35*(\x-4.85))});
\node at (6.9,3.2) {$I\propto e^{-2\kappa d}$};
"""


def _amp(x, y, name):
    return rf"\draw[thick,fill=black!6] ({x},{y - 0.6}) -- ({x},{y + 0.6}) -- ({x + 1.1},{y}) -- cycle;" \
           + (rf"\node at ({x + 0.38},{y}) {{{name}}};" if name else "")


CASCADE = (
    _amp(1.2, 0, "$G_1$") + _amp(3.7, 0, "$G_2$") + _amp(6.2, 0, "$G_3$")
    + r"""
\draw[->,>=stealth,thick] (0,0) -- (1.2,0);
\draw[->,>=stealth,thick] (2.3,0) -- (3.7,0);
\draw[->,>=stealth,thick] (4.8,0) -- (6.2,0);
\draw[->,>=stealth,thick] (7.3,0) -- (8.5,0);
\node[above] at (0.45,0.1) {$V_S$};
\node[above] at (3,0.1) {$G_1V_S$};
\node[above] at (5.5,0.1) {$G_1G_2V_S$};
\node[above] at (8.3,0.1) {$G_1G_2G_3V_S$};
"""
)

# Small symbols for the margin of a definition. Text is kept to a minimum so it stays legible.
_BOX = r"\draw[thick,fill=black!6] ({x},-0.55) rectangle ({x}+0.9,0.55);"


def _two_stages(middle):
    return _BOX.replace("{x}", "0") + _BOX.replace("{x}", "2.5") + middle


SMALL = {
    "gain": _amp(0.9, 0, "$A$") + r"\draw[->,>=stealth,thick] (0,0) -- (0.9,0);\draw[->,>=stealth,thick] (2,0) -- (2.9,0);"
            r"\node[above] at (0.35,0.05) {in};\node[above] at (2.55,0.05) {out};",
    "multistage": _amp(0.45, 0, "1") + _amp(2.0, 0, "2") + _amp(3.55, 0, "3")
                  + r"\draw[thick] (0,0) -- (0.45,0) (1.55,0) -- (2,0) (3.1,0) -- (3.55,0);\draw[->,>=stealth,thick] (4.65,0) -- (5.1,0);",
    "single": _amp(0.8, 0, "") + r"\draw[thick] plot[domain=0:0.8,samples=40] (\x,{0.14*sin(\x*900)});"
              r"\draw[thick] plot[domain=1.9:3.0,samples=60] (\x,{0.42*sin((\x-1.9)*655)});",
    "coupling": _two_stages(r"\draw[thick] (0.9,0) -- (1.35,0) (2.05,0) -- (2.5,0);\draw[thick,dashed] (1.35,-0.3) rectangle (2.05,0.3);\node at (1.7,0) {?};"),
    "capacitor": _two_stages(r"\draw (0.9,0) to[C,l=$C_C$] (2.5,0);"),
    "direct": _two_stages(r"\draw[thick] (0.9,0) -- (2.5,0);"),
    "transformer": _two_stages(r"\draw (1.35,-0.45) to[L] (1.35,0.45);\draw (2.05,-0.45) to[L,mirror] (2.05,0.45);"
                               r"\draw[thick] (0.9,0.45) -- (1.35,0.45) (0.9,-0.45) -- (1.35,-0.45);"
                               r"\draw[thick] (2.05,0.45) -- (2.5,0.45) (2.05,-0.45) -- (2.5,-0.45);"
                               r"\draw[thick] (1.62,-0.4) -- (1.62,0.4) (1.78,-0.4) -- (1.78,0.4);"),
    "matching": r"""
\draw (0,-0.8) to[L,l=$N_P$] (0,0.8);
\draw (0.9,0.8) to[L,l=$N_S$,mirror] (0.9,-0.8);
\draw[thick] (0.38,-0.7) -- (0.38,0.7) (0.52,-0.7) -- (0.52,0.7);
\draw (0.9,0.8) -- (2.3,0.8) to[R,l=$R_L$] (2.3,-0.8) -- (0.9,-0.8);
\draw (0,0.8) to[short,-o] (-0.6,0.8) (0,-0.8) to[short,-o] (-0.6,-0.8);
""",
}

# figure name -> TikZ code
SCHEMATICS = {
    "wrc2": RC_COUPLED, "wxfmr": TRANSFORMER_COUPLED, "wdirect": DIRECT_COUPLED, "wstm": STM,
    "wcascade3": CASCADE,
    "x-cascade3": SMALL["multistage"], "d-gains": SMALL["gain"], "d-multistage": SMALL["multistage"],
    "d-vgain": SMALL["single"], "d-couplingdevice": SMALL["coupling"], "c-ccap": SMALL["capacitor"],
    "rccouple": SMALL["capacitor"], "directcouple": SMALL["direct"], "xfcouple": SMALL["transformer"],
    "c-xfmatch": SMALL["matching"], "x-xfmr": SMALL["matching"],
}


# Full circuits are shrunk to fit a column, so they start with larger type and heavier lines.
_LARGE = {"wrc2": r"\Large", "wxfmr": r"\Large", "wdirect": r"\large", "wstm": r"\large"}


def tikz(name):
    options = rf",line width=0.7pt,font={_LARGE[name]}" if name in _LARGE else ""
    return r"\begin{circuitikz}[american,line cap=round" + options + r"]\ctikzset{bipoles/length=9mm}" + SCHEMATICS[name] + r"\end{circuitikz}"
