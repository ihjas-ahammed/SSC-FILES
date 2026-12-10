"""Image panel and typeset labels for each pictured figure (Day 3 special).

SHEETS: key -> (file relative to textbook-designs, panels per side). PANELS: figure -> (sheet, position).
LABELS: figure -> (x, y, TeX, colour), as fractions of the cropped panel, y from the top.
All four sheets are new for this day. Exact graphs and line drawings are in plots.py, not images.
"""

SHEETS = {
    "A": ("fig-sheet-A.png", 2),
    "B": ("fig-sheet-B.png", 2),
    "K1": ("fig-cues-K1.png", 3),
    "K2": ("fig-cues-K2.png", 3),
}

PANELS = {
    # Rietveld refinement
    "wpowder": ("A", 0), "woverlap": ("A", 1), "witerate": ("A", 2), "x-phase": ("A", 3),
    "c-pattern": ("K1", 0), "c-rietveld": ("K1", 1), "c-profile": ("K1", 2), "c-fwhm": ("K1", 3),
    "c-scale": ("K1", 4), "x-scale": ("K1", 4), "c-background": ("K1", 5), "c-multiplicity": ("K1", 6),
    "c-preferred": ("K1", 7), "c-thermal": ("K1", 8),
    "c-lp": ("K2", 0), "x-lp": ("K2", 0), "c-lsq": ("K2", 1), "c-rfactor": ("K2", 2), "x-indices": ("K2", 2),
    # Williamson-Hall analysis
    "wsize": ("B", 0), "x-strain": ("B", 1), "x-inst": ("B", 2), "wuniform": ("B", 3),
    "c-crystallite": ("K2", 3), "c-microstrain": ("K2", 4), "c-sizebroad": ("K2", 5),
    "c-strainbroad": ("K2", 6), "c-instbroad": ("K2", 7), "c-whplot": ("K2", 8), "x-wh": ("K2", 8),
    "x-scherrer": ("K1", 2),
}

CROP = {}

# figure -> (left, top, right, bottom) as fractions of its cell, in place of the even inset.
CROPBOX = {"witerate": (0.0, 0.3, 1.0, 0.66)}

LABELS = {
    "wpowder": [(0.09, 0.43, "beam", "ink"), (0.24, 0.9, "powder", "ink"), (0.58, 0.1, "cones at $2\\theta$", "blue")],
    "woverlap": [(0.08, 0.06, "$y$", "ink"), (0.95, 0.83, "$2\\theta$", "ink"), (0.5, 0.13, "sum", "blue"),
                 (0.38, 0.62, "peak 1", "ink"), (0.63, 0.62, "peak 2", "ink")],
    "witerate": [(0.15, 0.93, "start", "ink"), (0.5, 0.93, "cycle", "ink"), (0.84, 0.93, "converged", "ink")],
    "x-phase": [(0.37, 0.57, "anatase", "ink"), (0.86, 0.48, "rutile", "ink"), (0.25, 0.94, "mixture", "ink")],
    "x-scale": [(0.24, 0.43, "$s=1$", "ink"), (0.87, 0.24, "$s\\approx2$", "blue")],
    "x-lp": [(0.2, 0.06, "$y$", "ink"), (0.95, 0.88, "$2\\theta$", "ink"), (0.62, 0.24, "LP falls with angle", "rust")],
    "x-indices": [(0.24, 0.65, "$\\chi^2=2.4$", "blue"), (0.72, 0.45, "$R_{wp}=5.45\\%$", "rust")],
    "wsize": [(0.2, 0.89, "many planes", "ink"), (0.67, 0.89, "few planes", "ink"),
              (0.5, 0.12, "narrow", "blue"), (0.88, 0.6, "wide", "blue")],
    "x-strain": [(0.5, 0.1, "squeezed", "ink"), (0.5, 0.82, "stretched", "ink"),
                 (0.5, 0.93, "$\\varepsilon=2.0\\times10^{-3}$", "rust")],
    "x-inst": [(0.15, 0.89, "ideal", "ink"), (0.42, 0.89, "instrument", "ink"), (0.73, 0.89, "measured", "ink"),
               (0.73, 0.57, "$\\beta_{\\rm obs}$", "white")],
    "wuniform": [(0.25, 0.93, "uniform", "ink"), (0.75, 0.93, "non-uniform", "ink")],
    "x-wh": [(0.22, 0.05, "$\\beta\\cos\\theta$", "ink"), (0.88, 0.9, "$4\\sin\\theta$", "ink"),
             (0.33, 0.5, "intercept $K\\lambda/D$", "rust"), (0.55, 0.17, "slope $\\varepsilon$", "blue")],
    "x-scherrer": [(0.5, 0.55, "$\\beta$", "rust"), (0.5, 0.93, "$2\\theta=38.1^\\circ$", "ink")],
}
