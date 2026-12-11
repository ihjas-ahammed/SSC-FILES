"""Image panels and typeset labels for the pictured figures of Week 1, Day 1 (Semester IV).

SHEETS: key -> (file relative to textbook-designs, panels per side). PANELS: figure -> (sheet, position).
LABELS: figure -> list of (x, y, TeX, colour), as fractions of the cropped panel, y from the top.
Sheets A-C are 2x2 teaching sheets and K1-K4 are 3x3 cue sheets, all made for this day by GPT Image.
Exam-drawable figures (vector diagrams, orbits, frames, the interferometer) are TikZ in plots.py.
"""

SHEETS = {
    "A": ("fig-sheet-A.png", 2),
    "B": ("fig-sheet-B.png", 2),
    "C": ("fig-sheet-C.png", 2),
    "K1": ("fig-cues-K1.png", 3),
    "K2": ("fig-cues-K2.png", 3),
    "K3": ("fig-cues-K3.png", 3),
    "K4": ("fig-cues-K4.png", 3),
}

PANELS = {
    # Electrodynamics I: vectors
    "w-walk": ("A", 0), "x-wrench": ("A", 1), "x-box": ("A", 2), "x-bulb": ("A", 3),
    "c-scalar": ("K1", 0), "c-vector": ("K1", 1), "c-minus": ("K1", 2), "c-unit": ("K1", 3), "c-comp": ("K1", 4),
    "c-dot": ("K1", 5), "c-cross": ("K1", 6), "c-rhr": ("K1", 7), "c-rhaxes": ("K1", 8),
    "c-stp": ("K2", 0), "c-vtp": ("K2", 1), "c-pos": ("K2", 2), "c-disp": ("K2", 3), "c-sep": ("K2", 4),
    "c-source": ("K2", 5), "c-field": ("K2", 6),
    # Mechanics II: central forces and Kepler
    "w-whirl": ("B", 0), "w-sunforce": ("B", 1), "w-plane": ("B", 2), "x-saturn": ("B", 3),
    "c-central": ("K2", 7), "c-pe": ("K2", 8),
    "c-angmom": ("K3", 0), "c-torque": ("K3", 1), "c-cons": ("K3", 2), "c-circ": ("K3", 3), "c-ellipse": ("K3", 4),
    "c-semimajor": ("K3", 5), "c-period": ("K3", 6), "c-areal": ("K3", 7), "c-primary": ("K3", 8),
    # Modern Physics: frames and Michelson-Morley
    "w-train": ("C", 0), "x-merry": ("C", 1), "x-swim": ("C", 2), "w-mm": ("C", 3),
    "c-frame": ("K4", 0), "c-event": ("K4", 1), "c-inertial": ("K4", 2), "c-noninertial": ("K4", 3),
    "c-galilean": ("K4", 4), "c-ether": ("K4", 5), "c-splitter": ("K4", 6), "c-fringes": ("K4", 7), "c-null": ("K4", 8),
}

CROP = {}

# figure -> (left, top, right, bottom) as fractions of its cell, in place of the even inset.
CROPBOX = {}

LABELS = {
    "w-walk": [(0.11, 0.53, "4 mi N", "ink"), (0.52, 0.33, "3 mi E", "ink"), (0.56, 0.67, "5 mi", "ink")],
    "x-wrench": [(0.84, 0.33, "$\\mathbf A$", "ink"), (0.52, 0.12, "$\\mathbf A\\times\\mathbf B$", "blue")],
    "x-box": [(0.36, 0.93, "$\\mathbf B$", "rust"), (0.33, 0.66, "$\\mathbf A$", "ink"), (0.1, 0.5, "$\\mathbf C$", "ink")],
    "x-bulb": [(0.25, 0.6, "$\\mathbf r'$", "blue"), (0.75, 0.6, "$\\mathbf r$", "blue"),
               (0.5, 0.31, "$\\boldsymbol{\\mathscr R}$", "rust"), (0.5, 0.95, "origin", "ink"),
               (0.12, 0.77, "lamp", "ink"), (0.86, 0.77, "meter", "ink")],
    "w-whirl": [(0.24, 0.31, "peg", "ink"), (0.82, 0.74, "ball", "ink"), (0.6, 0.52, "pull", "blue")],
    "w-sunforce": [(0.55, 0.66, "Sun", "ink"), (0.9, 0.62, "planet", "ink"), (0.74, 0.43, "$\\mathbf F$", "rust")],
    "w-plane": [(0.59, 0.15, "$\\mathbf l$", "rust"), (0.8, 0.72, "orbit", "blue")],
    "x-saturn": [(0.73, 0.27, "Dione", "ink"), (0.87, 0.82, "Rhea", "ink"), (0.5, 0.67, "Saturn", "ink")],
    "w-train": [(0.86, 0.43, "$u$", "blue")],
    "x-swim": [(0.67, 0.39, "current $u$", "white")],
    "w-mm": [(0.13, 0.32, "S", "ink"), (0.58, 0.37, "A", "ink"), (0.8, 0.33, "B", "ink"), (0.55, 0.08, "C", "ink"),
             (0.55, 0.66, "T", "ink"), (0.14, 0.88, "mercury", "ink")],
    "c-comp": [(0.55, 0.36, "$\\mathbf A$", "rust"), (0.04, 0.42, "$A_z$", "blue"), (0.5, 0.74, "$A_y$", "blue"),
               (0.14, 0.82, "$A_x$", "blue")],
    "c-cross": [(0.62, 0.92, "$\\mathbf A$", "rust"), (0.3, 0.42, "$\\mathbf B$", "blue"),
                (0.34, 0.1, "$\\mathbf A\\times\\mathbf B$", "ink")],
    "c-rhaxes": [(0.1, 0.72, "$x$", "rust"), (0.93, 0.66, "$y$", "blue"), (0.38, 0.06, "$z$", "ink")],
    "c-sep": [(0.14, 0.45, "$\\mathbf r'$", "ink"), (0.86, 0.45, "$\\mathbf r$", "ink"),
              (0.5, 0.12, "$\\boldsymbol{\\mathscr R}$", "rust")],
    "c-semimajor": [(0.73, 0.44, "$a$", "rust")],
}
