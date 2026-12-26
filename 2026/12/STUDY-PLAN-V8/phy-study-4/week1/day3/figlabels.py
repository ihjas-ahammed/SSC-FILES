"""Image panels and typeset labels for the pictured figures of Week 1, Day 3 (Semester IV).

SHEETS: key -> (file relative to textbook-designs, panels per side). PANELS: figure -> (sheet, position).
LABELS: figure -> list of (x, y, TeX, colour), as fractions of the cropped panel, y from the top.
Sheets A-C are 2x2 teaching sheets, G and H single cues, K1-K5 are 3x3 cue sheets, all made for this day by
GPT Image. Exam-drawable figures (graphs, paths, orbits, timing devices) are TikZ in plots.py.
"""

SHEETS = {
    "A": ("fig-sheet-A.png", 2),
    "B": ("fig-sheet-B.png", 2),
    "C": ("fig-sheet-C.png", 2),
    "G": ("fig-cue-G.png", 1),
    "H": ("fig-cue-H.png", 1),
    **{f"K{n}": (f"fig-cues-K{n}.png", 3) for n in range(1, 6)},
}


def _cells(sheet, names, first=0):
    return {name: (sheet, first + i) for i, name in enumerate(names.split())}


PANELS = {
    # cell 3 of K2 (flux) is replaced by the single cue H
    **_cells("K1", "k-product k-along k-quotient k-five k-laplacian k-veclap k-mixed k-identity k-line"),
    **_cells("K2", "k-loop k-da k-flux-unused k-closed k-volume k-ftc k-pathind m-energy m-radial"),
    **_cells("K3", "m-veff m-barrier m-gravterm m-diagram m-turning m-bound m-unbound m-conic", first=1),
    **_cells("K4", "m-order m-separate m-quadrature m-invert m-constants m-parabolic p-galilean p-frames p-device"),
    **_cells("K5", "p-addlaw p-limit p-lowspeed p-inverse p-doppler p-medium p-proper p-redshift p-blueshift"),
    "p-shift": ("G", 0),
    "k-flux": ("H", 0),
    **_cells("A", "w-push w-rain w-tower x-bowl"),
    **_cells("B", "x-siren x-back x-probe x-galaxy"),
    **_cells("C", "x-comet w-ship w-well w-balloon"),
}

CROP = {}

# figure -> (left, top, right, bottom) as fractions of its cell, in place of the even inset.
CROPBOX = {
    # (x0, y0, x1, y1) as fractions of the cell, for scenes that reach past the usual inset
    "x-back": (-0.02, 0.2, 1.0, 0.8),
    "x-probe": (-0.02, 0.2, 0.95, 0.8),
    "x-galaxy": (-0.02, 0.2, 1.0, 0.8),
    "p-doppler": (-0.05, 0.12, 0.93, 0.88),
    "p-medium": (-0.07, 0.15, 1.0, 0.85),
    "k-flux": (0.0, 0.0, 1.0, 1.0),
}

LABELS = {}
