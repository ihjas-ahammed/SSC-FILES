"""Image panel and typeset labels for each pictured figure (Thermodynamics, Module 1).

SHEETS: key -> (file relative to textbook-designs, panels per side). PANELS: figure -> (sheet, position).
LABELS: figure -> (x, y, TeX, colour), as fractions of the cropped panel, y from the top.
K1 (3x3 cues) and S1 (2x2 scenes) are new for this book. The other sheets are reused from the
Week 1 Day 1 and Day 2 drafts (old_drafts/) and Day 2, where they were made for the same thermodynamics
topics. Every graph a student may redraw (p-V diagrams, isotherms, adiabats, slopes, the gas-thermometer
lines, the multiplicity bars) is an exact drawing in plots.py, not an image.
"""

OLD1 = "../../old_drafts/day1/textbook-designs/"
OLD2 = "../../old_drafts/day2/textbook-designs/"
DAY2 = "../../day2/textbook-designs/"

SHEETS = {
    "K1": ("fig-cues-K1.png", 3),
    "S1": ("fig-sheet-S1.png", 2),
    "o2K5": (OLD2 + "fig-cues-5.png", 3),
    "o2K6": (OLD2 + "fig-cues-6.png", 3),
    "o2K7": (OLD2 + "fig-cues-7.png", 3),
    "o2K8": (OLD2 + "fig-cues-8.png", 3),
    "o1K3": (OLD1 + "fig-cues-3.png", 3),
    "o1K4": (OLD1 + "fig-cues-4.png", 3),
    "N2": (DAY2 + "fig-cues-N2.png", 3),
    "R": (DAY2 + "fig-sheet-R.png", 2),
    "o2E": (OLD2 + "fig-sheet-E.png", 2),
    "o2F": (OLD2 + "fig-sheet-F.png", 2),
    "o2G": (OLD2 + "fig-sheet-G.png", 2),
    "o2H": (OLD2 + "fig-sheet-H.png", 2),
    "o2I": (OLD2 + "fig-sheet-I.png", 2),
    "o1E": (OLD1 + "fig-sheet-E.png", 2),
    "o1F": (OLD1 + "fig-sheet-F.png", 2),
}

PANELS = {
    # Unit 1: systems, points of view, the ideal gas
    "c-system": ("o2K5", 2), "c-open": ("o2E", 2), "c-closed": ("o2E", 2), "c-isolated": ("o2E", 2),
    "c-hydro": ("o2G", 0),
    "c-macro": ("o2K5", 5), "c-micro": ("o2K7", 0), "c-kinetic": ("o2K5", 8), "c-statmech": ("o2K6", 8),
    "w-engine": ("o2E", 3),
    "c-limit": ("o2K5", 7), "c-extensive": ("K1", 0), "c-intensive": ("o2K5", 6),
    "c-idealgas": ("o1K4", 3), "c-eos": ("o2K6", 0),
    # Unit 2: heat and heat capacity
    "c-heat": ("N2", 1), "c-temperature": ("N2", 2), "c-capacity": ("o2K7", 6), "c-specific": ("K1", 1),
    "c-molar": ("o1K3", 8), "w-capacity": ("o1F", 0), "c-cv": ("o2K7", 4), "c-cp": ("o2K7", 5),
    # Unit 3: equilibrium, zeroth law, temperature scale, ensembles
    "c-adwall": ("o2K5", 4), "c-diawall": ("o2K5", 4), "c-thermaleq": ("o2K6", 1),
    "c-zeroth": ("o1E", 1), "w-zeroth": ("S1", 3),
    "c-gasthermo": ("N2", 3), "w-gasthermo": ("R", 1), "c-triple": ("K1", 2), "c-gasscale": ("N2", 3),
    "c-reservoir": ("N2", 0),
    "c-microstate": ("o2K6", 5), "c-macrostate": ("K1", 7), "w-coins": ("o2F", 2),
    "c-multiplicity": ("o2K6", 6), "c-ensemble": ("o2K6", 7), "c-microcan": ("K1", 5),
    "c-canonical": ("o2G", 1), "c-grandcan": ("K1", 6), "c-partition": ("o2K6", 8),
    # Unit 4: equilibrium state, functions of state, solids and liquids
    "c-eqstate": ("o1K4", 3), "c-thermal3": ("o2K6", 2), "c-mech": ("K1", 3), "c-chem": ("K1", 4),
    "c-statefn": ("o1K4", 2), "c-exact": ("o2K7", 2), "c-inexact": ("o1K4", 2),
    "c-expansivity": ("o2K8", 3), "c-compress": ("o2K8", 4), "w-mercury": ("o2I", 0),
    # Unit 5: first law, work, isobaric and isochoric
    "c-internalU": ("o2K7", 0), "c-work": ("o2K7", 1), "c-firstlaw": ("o2K7", 1), "c-thermiso": ("o1K4", 5),
    "c-latent": ("K1", 8), "w-boil": ("S1", 2),
    "c-hydrowork": ("o1F", 3), "c-extwork": ("o2K7", 5), "c-intwork": ("o2K7", 3), "w-press": ("o2I", 1),
    "c-isobaric": ("o2G", 3), "c-isochoric": ("o2G", 3),
    # Unit 6: heat capacities of an ideal gas
    "c-gamma": ("o1F", 0), "c-dof": ("o2K7", 7), "c-monatomic": ("o2K7", 7), "c-diatomic": ("o2K7", 7),
    "w-room": ("S1", 1),
    # Unit 7: reversibility
    "c-quasistatic": ("o1K4", 6), "c-reversible": ("o2K6", 4), "c-irreversible": ("o2K6", 4),
    "w-revirrev": ("o2F", 1),
    # Unit 8: isothermal and adiabatic
    "c-isothermal": ("o2K8", 0), "c-adiathermal": ("o1K4", 5), "c-adiabatic": ("o2K7", 8),
    "w-adcyl": ("o2H", 0), "w-tyre": ("S1", 0),
    "c-bulk": ("o2K8", 1), "c-isoelastic": ("o2K8", 0), "c-adelastic": ("o2K7", 8),
}

CROP = {}

# figure -> (left, top, right, bottom) as fractions of its cell, in place of the even inset.
CROPBOX = {
    "c-open": (0.0, 0.18, 0.41, 0.86), "c-closed": (0.39, 0.34, 0.73, 0.86), "c-isolated": (0.71, 0.22, 0.96, 0.85),
    "c-adwall": (0.08, 0.10, 0.95, 0.48), "c-diawall": (0.08, 0.50, 0.95, 0.90),
    "c-isochoric": (0.02, 0.12, 0.62, 0.92), "c-isobaric": (0.60, 0.0, 0.99, 0.92),
    "c-reversible": (0.0, 0.14, 1.0, 0.47), "c-irreversible": (0.0, 0.48, 1.0, 0.82),
    "c-monatomic": (0.02, 0.25, 0.42, 0.78), "c-diatomic": (0.38, 0.10, 0.98, 0.92),
}

LABELS = {}
