"""GPT Image panel map and typeset label overlays for the Day 2 teaching figures.

Each usage name in readings.md ('@ wide NAME', '@ cue NAME', '@ example NAME') maps to one cell of a
GPT Image sheet in textbook-designs/: a 2x2 figure sheet (fig-sheet-A..I) or a 3x3 definition-cue
sheet (fig-cues-1..8). The image model draws no text. Labels are typeset in LaTeX at (x, y)
fractions of the inset-cropped panel (y from the top), so subscripts and symbols are real math.
Positions were set on 10 x 10 grid previews of each cropped panel.
"""

SHEETS = {k: (f"fig-sheet-{k}.png", 2) for k in "ABCDEFGHI"}
SHEETS.update({f"K{n}": (f"fig-cues-{n}.png", 3) for n in range(1, 9)})

_CUES = {
    "K1": ["d-wavefn", "well", "d-quantize", "d-degen", "d-classes", "dos", "d-practical", "d-cin", "d-grounded"],
    "K2": ["coupling-cc", "dcac", "d-currentfactor", "acequiv", "phase", "d-reprime", "tube", "dcload", "qpoint"],
    "K3": [None, "d-ordinary", "d-bel", "d-onedb", "d-gains", "d-multistage", "d-couplingdevice", "rccouple", "xfcouple"],
    "K4": ["directcouple", "response", "d-bandwidth", "d-feedback", "fbdivider", "d-fbfactor", "d-osc", "tank", "d-sustained"],
    "K5": ["oscblocks", "hartley", "d-system", "opensys", "walls", "d-macro", "d-extensive", "rain", "d-theories"],
    "K6": ["d-eos", "thermalize", "zeroth", "d-quasistatic", "revirrev", "coins", "multiplicity", "d-ensemble", "d-partition"],
    "K7": ["d-internalU", "firstlaw", "paths", "internalwork", "isochoric", "isobaric", "d-molarC", "molecules", "adiabatic"],
    "K8": ["isoarea", "elastic", None, "expansivity", "compressibility"],
}
PANELS = {name: (sheet, position) for sheet, names in _CUES.items()
          for position, name in enumerate(names) if name}
PANELS.update({
    "wwell": ("A", 0), "wellnum": ("A", 0), "levels": ("A", 1), "wdos": ("A", 2), "box3d": ("A", 3),
    "wpractical": ("B", 0), "bypass": ("B", 1), "wacequiv": ("B", 2), "wphase": ("B", 3),
    "dcline": ("C", 0), "wdivider": ("C", 1), "wloadlines": ("C", 2), "acload": ("C", 2), "wdblog": ("C", 3),
    "wcascade3": ("D", 0), "wresponse": ("D", 1), "wfbdivider": ("D", 2), "wbwfeedback": ("D", 3),
    "wtank": ("E", 0), "whartley": ("E", 1), "wopensys": ("E", 2), "wengine": ("E", 3),
    "wthermalize": ("F", 0), "wrevirrev": ("F", 1), "wcoins": ("F", 2), "wmultiplicity": ("F", 3),
    "hydro": ("G", 0), "canonical": ("G", 1), "wpaths": ("G", 2), "wisochoric": ("G", 3),
    "wadcyl": ("H", 0), "wadiabats": ("H", 1), "wisoarea": ("H", 2), "wslopes": ("H", 3), "slopes": ("H", 3),
    "wmercury": ("I", 0), "wpress": ("I", 1), "dims": ("I", 2), "dotcolour": ("I", 3),
})

# Wider inset for panels whose neighbour bleeds across the cell edge.
CROP = {"dims": 0.09}

_IV = [(0.2, 0.05, r"$I_C$", "ink"), (0.9, 0.97, r"$V_{CE}$", "ink")]
_LOADLINES = _IV + [(0.76, 0.74, "d.c.", "blue"), (0.37, 0.45, "a.c.", "rust"), (0.56, 0.64, r"$Q$", "rust")]
_SLOPES = [(0.8, 0.6, "isotherm", "blue"), (0.34, 0.08, "adiabat", "rust")]

LABELS = {
    "wwell": [(0.75, 0.86, r"$E_1$", "rust"), (0.72, 0.48, r"$E_2=4E_1$", "rust"), (0.5, 0.27, r"$E_3=9E_1$", "rust"),
              (0.07, 0.45, r"$\infty$", "white"), (0.91, 0.45, r"$\infty$", "white"),
              (0.15, 0.98, r"$0$", "ink"), (0.84, 0.98, r"$L$", "ink")],
    "wellnum": [(0.5, 0.86, r"$0.376$ eV", "rust"), (0.72, 0.48, r"$1.50$ eV", "rust"), (0.5, 0.27, r"$3.38$ eV", "rust")],
    "levels": [(0.06, 0.12, r"$14$", "rust"), (0.06, 0.27, r"$12$", "rust"), (0.06, 0.4, r"$11$", "rust"),
               (0.06, 0.57, r"$9$", "rust"), (0.06, 0.72, r"$6$", "rust"), (0.06, 0.87, r"$3$", "rust")],
    "wdos": [(0.33, 0.35, "3D bulk", "ink"), (0.85, 0.32, "2D film", "ink"),
             (0.33, 0.6, "1D wire", "ink"), (0.85, 0.6, "0D dot", "ink")],
    "box3d": [(0.4, 0.06, r"$z$", "blue"), (0.79, 0.6, r"$y$", "blue"), (0.11, 0.72, r"$x$", "blue"),
              (0.97, 0.5, r"$L$", "ink")],
    "wpractical": [(0.85, 0.12, r"$+V_{CC}$", "rust"), (0.27, 0.3, r"$R_1$", "ink"), (0.27, 0.73, r"$R_2$", "ink"),
                   (0.7, 0.27, r"$R_C$", "ink"), (0.46, 0.75, r"$R_E$", "ink"), (0.83, 0.8, r"$C_E$", "ink"),
                   (0.29, 0.44, r"$C_{\rm in}$", "ink"), (0.77, 0.35, r"$C_C$", "ink"), (0.84, 0.53, r"$R_L$", "ink"),
                   (0.12, 0.4, r"$v_s$", "blue")],
    "bypass": [(0.15, 0.5, r"$R_E$", "ink"), (0.87, 0.52, r"$C_E$", "ink"), (0.9, 0.25, r"$i_e$", "rust")],
    "wacequiv": [(0.2, 0.66, r"$R_1$", "ink"), (0.47, 0.66, r"$R_2$", "ink"), (0.66, 0.66, r"$R_C$", "ink"),
                 (0.95, 0.66, r"$R_L$", "ink"), (0.1, 0.3, r"$v_s$", "blue"), (0.62, 0.9, "a.c. ground", "ink")],
    "wphase": [(0.05, 0.2, r"$v_i$", "blue"), (0.04, 0.76, r"$v_o$", "rust"), (0.97, 0.42, r"$t$", "ink"),
               (0.42, 0.42, "input crest", "blue"), (0.42, 0.97, "output trough", "rust")],
    "dcline": [(0.2, 0.05, r"$I_C$", "ink"), (0.96, 0.8, r"$V_{CE}$", "ink"),
               (0.24, 0.27, r"$5$ mA", "rust"), (0.8, 0.97, r"$15$ V", "rust"),
                     (0.72, 0.55, r"$Q\,(9\ \mathrm V,\,2\ \mathrm{mA})$", "rust")],
    "wdivider": [(0.5, 0.1, r"$+V_{CC}$", "rust"), (0.09, 0.33, r"$R_1$", "ink"), (0.09, 0.73, r"$R_2$", "ink"),
                 (0.77, 0.3, r"$R_C$", "ink"), (0.88, 0.72, r"$R_E$", "ink"), (0.27, 0.46, r"$V_B$", "blue")],
    "wloadlines": _LOADLINES,
    "acload": _LOADLINES,
    "wdblog": [(0.1, 0.65, r"$P$", "ink"), (0.2, 0.55, r"$2P$", "ink"), (0.31, 0.4, r"$4P$", "ink"),
               (0.5, 0.12, r"$8P$", "ink"), (0.75, 0.22, r"each step $+3$ dB", "rust")],
    "wcascade3": [(0.19, 0.69, r"$G_1$", "ink"), (0.47, 0.69, r"$G_2$", "ink"), (0.75, 0.69, r"$G_3$", "ink"),
                  (0.05, 0.43, r"$V_S$", "blue"), (0.33, 0.41, r"$G_1V_S$", "blue"), (0.61, 0.41, r"$G_1G_2V_S$", "blue"),
                  (0.9, 0.36, r"$G_1G_2G_3V_S$", "rust")],
    "wresponse": [(0.13, 0.07, r"$A_v$", "ink"), (0.94, 0.7, r"$f$", "ink"), (0.22, 0.84, r"$f_1$", "rust"),
                  (0.72, 0.84, r"$f_2$", "rust"), (0.48, 0.27, "midband", "blue"),
                  (0.48, 0.54, r"$0.707\,A_{\max}$", "rust"), (0.48, 0.68, r"$BW=f_2-f_1$", "ink")],
    "wfbdivider": [(0.12, 0.2, r"$v_s$", "blue"), (0.42, 0.37, r"$A_v$", "white"), (0.62, 0.47, r"$R_2$", "ink"),
                   (0.62, 0.69, r"$R_1$", "ink"), (0.4, 0.54, r"$v_f$", "rust"), (0.75, 0.32, r"$v_0$", "rust"),
                   (0.94, 0.6, r"$R_L$", "ink")],
    "wbwfeedback": [(0.5, 0.14, "no feedback", "blue"), (0.85, 0.5, "with feedback", "rust"), (0.95, 0.73, r"$f$", "ink")],
    "wtank": [(0.08, 0.2, r"$L$", "ink"), (0.4, 0.4, r"$C$", "ink"), (0.55, 0.17, r"$v$", "ink"), (0.97, 0.45, r"$t$", "ink")],
    "whartley": [(0.78, 0.38, r"$L_1$", "ink"), (0.79, 0.6, r"$L_2$", "ink"), (0.94, 0.42, r"$C$", "ink"),
                 (0.46, 0.58, "tap", "rust"), (0.42, 0.25, "RFC", "ink"), (0.52, 0.13, r"$+V_{CC}$", "rust")],
    "wopensys": [(0.19, 0.96, "open", "ink"), (0.55, 0.96, "closed", "ink"), (0.85, 0.96, "isolated", "ink")],
    "wengine": [(0.5, 0.36, r"$p,\ V,\ T$", "ink"), (0.93, 0.6, "piston", "ink"), (0.08, 0.2, "valve", "ink")],
    "wthermalize": [(0.13, 0.6, r"$T_A$", "white"), (0.35, 0.6, r"$T_B$", "white"), (0.58, 0.24, r"$T$", "ink"),
                    (0.96, 0.68, r"$t$", "ink"), (0.92, 0.47, r"$T_{\rm f}$", "rust")],
    "wrevirrev": [(0.25, 0.95, "reversible", "blue"), (0.75, 0.95, "irreversible", "rust")],
    "wcoins": [(0.5, 0.05, "100 coins", "ink")],
    "wmultiplicity": [(0.5, 0.08, r"$\Omega(n)$", "ink"), (0.05, 0.88, r"$0$", "ink"), (0.5, 0.88, r"$50$", "ink"),
                      (0.96, 0.88, r"$100$", "ink")],
    "hydro": [(0.72, 0.18, r"$p$", "rust"), (0.3, 0.08, r"$T$", "rust"), (0.6, 0.72, r"$V$", "rust")],
    "canonical": [(0.5, 0.9, r"heat bath at $T$", "ink")],
    "wpaths": [(0.14, 0.22, r"$A$", "ink"), (0.87, 0.72, r"$B$", "ink"), (0.14, 0.05, r"$p$", "ink"),
               (0.92, 0.97, r"$V$", "ink"), (0.5, 0.24, "path 1", "blue"), (0.45, 0.82, "path 2", "rust")],
    "wisochoric": [(0.2, 0.12, r"constant $V$", "ink"), (0.8, 0.5, r"constant $p$", "ink")],
    "wadcyl": [(0.88, 0.85, "insulation", "ink"), (0.48, 0.75, r"$T$ rises", "white")],
    "wadiabats": [(0.95, 0.73, r"$T_1$", "blue"), (0.95, 0.56, r"$T_2$", "blue"), (0.66, 0.67, "adiabat", "rust"),
                  (0.13, 0.05, r"$p$", "ink"), (0.92, 0.97, r"$V$", "ink")],
    "wisoarea": [(0.31, 0.97, r"$V_1$", "ink"), (0.68, 0.97, r"$V_2$", "ink"), (0.5, 0.75, r"$W$", "ink"),
                 (0.8, 0.58, r"$pV=$ const", "blue"), (0.15, 0.06, r"$p$", "ink")],
    "wslopes": _SLOPES + [(0.92, 0.98, r"$V$", "ink")],
    "slopes": _SLOPES,
    "wmercury": [(0.72, 0.1, r"$p$ rises", "rust"), (0.92, 0.32, r"$T$", "rust")],
    "wpress": [(0.45, 0.06, r"$p$", "rust"), (0.6, 0.68, "block", "ink"), (0.92, 0.65, "pump", "ink")],
    "dotcolour": [(0.15, 0.86, r"small $L$", "ink"), (0.85, 0.86, r"large $L$", "ink")],
    "dcload": [(0.32, 0.17, r"$V_{CC}/R_C$", "rust"), (0.78, 0.95, r"$V_{CC}$", "rust")],
    "qpoint": [(0.6, 0.4, r"$Q$", "rust")],
    "d-bandwidth": [(0.45, 0.64, r"$BW$", "rust")],
    "d-fbfactor": [(0.33, 0.45, r"$A_v$", "white"), (0.57, 0.64, r"$A_{vf}$", "ink")],
}
