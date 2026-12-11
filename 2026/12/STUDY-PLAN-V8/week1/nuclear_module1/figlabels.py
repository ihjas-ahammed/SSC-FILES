"""Image panel and typeset labels for each pictured figure (Nuclear and Particle Physics, Module 1).

SHEETS: key -> (file relative to textbook-designs, panels per side). PANELS: figure -> (sheet, position).
LABELS: figure -> (x, y, TeX, colour), as fractions of the cropped panel, y from the top.
Sheets A-E and cue sheets K1-K6 are new for this book. N1 and Q are reused from Day 2, where they were
made for the same binding-energy readings. Exact graphs and line drawings are in plots.py, not images.
Panel E3 is not used: it paired a proton with a neutron. K5 cell 2 shows like-with-like pairs instead.
"""

SHEETS = {
    "A": ("fig-sheet-A.png", 2),
    "B": ("fig-sheet-B.png", 2),
    "C": ("fig-sheet-C.png", 2),
    "D": ("fig-sheet-D.png", 2),
    "E": ("fig-sheet-E.png", 2),
    "K1": ("fig-cues-K1.png", 3),
    "K2": ("fig-cues-K2.png", 3),
    "K3": ("fig-cues-K3.png", 3),
    "K4": ("fig-cues-K4.png", 3),
    "K5": ("fig-cues-K5.png", 3),
    "K6": ("fig-cues-K6.png", 3),
    "N1": ("../../day2/textbook-designs/fig-cues-N1.png", 3),
    "Q": ("../../day2/textbook-designs/fig-sheet-Q.png", 2),
}

PANELS = {
    # Unit 1-2: the nuclear atom, size
    "w-thomson": ("A", 0), "w-foil": ("A", 1), "w-scale": ("A", 2), "x-electron": ("A", 3),
    "c-pe": ("K1", 0), "c-pn": ("K1", 1), "c-zan": ("K1", 2), "c-isotope": ("K1", 3), "c-isobars": ("K1", 4),
    "c-isotone": ("K1", 5), "c-mirror": ("K1", 6), "c-closest": ("K1", 7), "c-radius": ("K1", 8),
    # Unit 3: binding energy (Day 2 sheets)
    "c-nucleus": ("N1", 0), "c-massdefect": ("N1", 1), "c-binding": ("N1", 2), "c-bea": ("N1", 3),
    "c-packing": ("N1", 4), "c-amu": ("N1", 5), "c-separation": ("N1", 6), "c-stability": ("N1", 7),
    "c-density": ("N1", 8),
    "wbalance": ("Q", 0), "x-balance": ("Q", 0), "x-becurve": ("Q", 1), "x-separate": ("Q", 3),
    # Unit 4: spin, parity, moments
    "x-moment": ("C", 0), "w-shapes": ("C", 1), "w-parity": ("C", 2), "x-exchange": ("C", 3),
    "c-ev": ("K2", 0), "c-spin": ("K2", 1), "c-parity": ("K2", 2), "c-boson": ("K2", 3), "c-fermion": ("K2", 4),
    "c-magmoment": ("K2", 5), "c-magneton": ("K2", 6), "c-quadrupole": ("K2", 7), "c-shape": ("K2", 8),
    # Unit 5: nuclear force
    "w-throw": ("D", 0), "x-pion": ("D", 1), "x-saturation": ("D", 2),
    "c-shortrange": ("K3", 0), "c-chargeind": ("K3", 1), "c-saturation": ("K3", 2), "c-exchange": ("K3", 3),
    "c-pion": ("K3", 4),
    # Unit 6: liquid drop
    "w-drop": ("B", 0), "x-surface": ("B", 1), "x-coulomb": ("B", 2), "w-asym": ("B", 3),
    "c-ldm": ("K3", 5), "c-volume": ("K3", 6), "c-surface": ("K3", 7), "c-coulomb": ("K3", 8),
    "c-asym": ("K4", 0), "c-pairing": ("K4", 1), "c-semf": ("K4", 2), "c-stableisobar": ("K4", 3),
    "c-nzline": ("K4", 4), "x-pairing": ("K5", 2),
    # Unit 7: shell model
    "w-shelves": ("E", 0), "w-pauli": ("E", 1), "w-spinorbit": ("E", 2),
    "c-magic": ("K4", 5), "c-doublymagic": ("K4", 6), "c-shell": ("K4", 7), "c-meanpot": ("K4", 8),
    "x-ho": ("K4", 3),
    "c-ee": ("K6", 0), "c-oddA": ("K6", 1), "c-oo": ("K6", 2), "c-prolate": ("K6", 3), "c-oblate": ("K6", 4),
    "c-jplus": ("K6", 5), "c-jminus": ("K6", 6), "c-evenpar": ("K6", 7), "c-oddpar": ("K6", 8),
    "c-spinorbit": ("K5", 0), "c-config": ("K5", 1), "c-oddnucleon": ("K5", 2), "c-pauli": ("K5", 3),
}

CROP = {}

# figure -> (left, top, right, bottom) as fractions of its cell, in place of the even inset.
CROPBOX = {"w-spinorbit": (0.04, 0.14, 0.96, 0.96)}

LABELS = {
    "w-foil": [(0.25, 0.08, "turned back", "ink"), (0.82, 0.2, "deflected", "ink"),
               (0.12, 0.86, "$\\alpha$ beam", "ink"), (0.55, 0.93, "gold foil", "ink")],
    "w-scale": [(0.5, 0.56, "nucleus", "ink"), (0.5, 0.95, "atom, radius $\\sim10^{-10}$ m", "ink")],
    "wbalance": [(0.2, 0.975, "separate nucleons", "ink"), (0.82, 0.68, "bound nucleus", "ink")],
    "w-drop": [(0.25, 0.77, "water drop", "ink"), (0.73, 0.77, "nucleus", "ink")],
    "w-asym": [(0.2, 0.965, "protons", "ink"), (0.75, 0.965, "neutrons", "ink")],
    "w-shapes": [(0.15, 0.93, "prolate", "ink"), (0.43, 0.93, "sphere", "ink"), (0.78, 0.93, "oblate", "ink")],
    "w-spinorbit": [(0.25, 0.97, "$j=\\ell+\\frac12$", "ink"), (0.75, 0.97, "$j=\\ell-\\frac12$", "ink")],
    "w-throw": [(0.16, 0.83, "nucleon", "ink"), (0.84, 0.83, "nucleon", "ink"), (0.5, 0.25, "meson", "ink")],
}
