"""Image panels and typeset labels for the pictured figures of Week 1, Day 2 (Semester IV).

SHEETS: key -> (file relative to textbook-designs, panels per side). PANELS: figure -> (sheet, position).
LABELS: figure -> list of (x, y, TeX, colour), as fractions of the cropped panel, y from the top.
Sheets A-D are 2x2 teaching sheets, F is a 2x2 fix-up sheet, G a single fix-up cue, K1-K4 are 3x3 cue sheets, all made for this
day by GPT Image. Exam-drawable figures (graphs, field plots, vector and clock diagrams) are TikZ in plots.py.
"""

SHEETS = {
    "A": ("fig-sheet-A.png", 2),
    "B": ("fig-sheet-B.png", 2),
    "C": ("fig-sheet-C.png", 2),
    "D": ("fig-sheet-D.png", 2),
    "F": ("fig-sheet-F.png", 2),
    "G": ("fig-cue-G.png", 1),
    "K1": ("fig-cues-K1.png", 3),
    "K2": ("fig-cues-K2.png", 3),
    "K3": ("fig-cues-K3.png", 3),
    "K4": ("fig-cues-K4.png", 3),
}

PANELS = {
    # Electrodynamics I: gradient and del
    "w-hill": ("A", 0), "x-room": ("A", 3), "x-hiker": ("D", 0),
    "c-deriv": ("K1", 0), "c-sfield": ("K1", 1), "c-partial": ("K1", 2), "c-gradient": ("K1", 3),
    "c-contour": ("K1", 4), "c-summit": ("K1", 5), "c-valley": ("K1", 6), "c-saddle": ("K1", 7), "c-del": ("K1", 8),
    # Electrodynamics I: divergence and curl
    "w-pond": ("A", 1), "w-paddle": ("A", 2), "x-whirl": ("D", 1),
    "c-vfield": ("K2", 0), "c-div": ("K2", 1), "c-dsource": ("K2", 2), "c-sink": ("K2", 3), "c-curl": ("K2", 4),
    "c-irrot": ("K2", 5),
    # Mechanics II: two bodies
    "c-twobody": ("K2", 6), "c-relpos": ("K2", 7), "c-com": ("K2", 8), "c-isolated": ("K3", 0), "c-redmass": ("F", 0),
    "x-dumbbell": ("B", 1), "x-binary": ("B", 0),
    # Mechanics II: polar equations of motion
    "c-polar": ("K3", 2), "c-rhat": ("K3", 3), "c-thetahat": ("F", 1), "c-coupled": ("K3", 5), "c-decouple": ("K3", 6),
    "c-lagrangian": ("F", 2), "c-ignorable": ("K3", 8), "x-turntable": ("B", 2), "x-spring": ("B", 3),
    # Modern Physics: postulates and time
    "c-relprin": ("K4", 0), "c-constc": ("K4", 1), "c-lightclock": ("K4", 2), "c-propertime": ("K4", 3),
    "c-dilation": ("K4", 4), "x-observers": ("C", 0), "w-muon": ("C", 1), "x-capsule": ("D", 2),
    # Modern Physics: length
    "c-properlength": ("K4", 6), "c-contraction": ("K4", 7), "c-transverse": ("G", 0),
    "w-rocket": ("F", 3), "x-rocketfast": ("D", 3), "x-muonframe": ("C", 1), "x-platform": ("C", 3),
}

CROP = {}

# figure -> (left, top, right, bottom) as fractions of its cell, in place of the even inset.
CROPBOX = {}

LABELS = {}
