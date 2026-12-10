# Writes content.json for the Week 1 (Days 2-3) gamify-duo study game.
# Facts and numbers follow week1/day2/readings.md and week1/day3/readings.md.
# Never change a concept id once published: saved progress is keyed on ids.
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

config = {
    "title": "Week 1 Quest",
    "logo": "W1",
    "key": "fyugPhyWeek1Quest.v1",
    # theory images are served from GitHub (public repo), so the site hosts only the page
    "imgBase": "https://raw.githubusercontent.com/ihjas-ahammed/SSC-FILES/main/2026/12/STUDY-PLAN-V8/week1/game/",
    "boss": "The Exciton",
    "intro": "I’m Dee, a deuteron held together by just 2.22 MeV. Days 2 and 3 give you {n} ideas from four courses. Let’s make them stick.",
    "search": "A Duolingo-style study game for CU-FYUGP Semester VI Physics, Week 1 Days 2 and 3: tunnelling, confined electrons, excitons, multistage amplifiers, decibels, frequency response, thermodynamic systems and equilibrium, ensembles and nuclear binding energy. One-word recall questions, hearts, streaks, arcade modes and an exam map of the past-paper questions. Built for phones.",
}

units = [
    {"k": "w", "n": "Steps and tunnels", "g": "Explain reflection at a potential step and tunnelling through a barrier.",
     "nuc": ["V₀", "R+T", "κ", "STM"], "fact": "An STM gap change of 0.1 nm changes the tunnelling current by a factor of about 9.",
     "glyph": "<path d=\"M6 44h18V18h12v26h18\"/><path d=\"M6 32c4-8 8-8 12 0s8 8 12 0\" opacity=\".7\"/><path d=\"M40 38c3-4 6-4 9 0\"/>"},
    {"k": "b", "n": "Boxes, sheets and dots", "g": "Find the energies of electrons confined in wells, sheets, wires and dots.",
     "nuc": ["E₁", "n²", "XYZ", "2D", "0D"], "fact": "Halve a box and every level rises four times.",
     "glyph": "<path d=\"M14 10v40M46 10v40M14 50h32\"/><path d=\"M14 40c8-14 24-14 32 0\"/><path d=\"M14 26c4-10 12-10 16 0s12 10 16 0\" opacity=\".7\"/>"},
    {"k": "x", "n": "Excitons and confinement", "g": "Explain the quantum confinement effect and the blue shift it causes.",
     "nuc": ["e–h", "μ*", "aB*", "blue"], "fact": "A CdS exciton is about 6 nm across: fifty hydrogen atoms wide.",
     "glyph": "<circle cx=\"30\" cy=\"30\" r=\"20\"/><circle class=\"f\" cx=\"18\" cy=\"26\" r=\"5\"/><circle cx=\"42\" cy=\"34\" r=\"5\"/><path d=\"M23 27l14 6\"/>"},
    {"k": "m", "n": "Stages and decibels", "g": "Find the gain of a cascade and express it in decibels.",
     "nuc": ["G₁G₂", "C꜀", "dB", "1 dB"], "fact": "Each doubling of power adds 3 dB; each tenfold step adds 10 dB.",
     "glyph": "<path d=\"M8 18l14 12-14 12zM26 18l14 12-14 12z\"/><path d=\"M40 30h14\"/><path class=\"f\" d=\"M44 26l6 4-6 4z\"/>"},
    {"k": "f", "n": "Response and RC coupling", "g": "Read a frequency-response curve and explain the RC-coupled amplifier.",
     "nuc": ["f₁", "BW", "f₂", "RC"], "fact": "The cut-offs are the half-power points: the voltage gain is 70.7% of its maximum.",
     "glyph": "<path d=\"M6 48C12 20 16 16 22 16h16c6 0 10 4 16 32\"/><path d=\"M6 22h48\" stroke-dasharray=\"3 3\" opacity=\".7\"/>"},
    {"k": "s", "n": "Systems and equilibrium", "g": "Name systems, coordinates and walls, and state the zeroth law.",
     "nuc": ["sys", "pVT", "Q", "walls", "0th"], "fact": "A thermometer works only because of the zeroth law.",
     "glyph": "<rect x=\"8\" y=\"16\" width=\"18\" height=\"28\" rx=\"3\"/><rect x=\"34\" y=\"16\" width=\"18\" height=\"28\" rx=\"3\"/><path d=\"M30 12v36\" stroke-dasharray=\"3 3\"/>"},
    {"k": "e", "n": "Scales and ensembles", "g": "Use the ideal-gas scale and reservoirs, and pick the right ensemble.",
     "nuc": ["273.16", "bath", "p const", "Ω", "Z"], "fact": "For 100 coins there are about 1.27 × 10³⁰ microstates.",
     "glyph": "<circle cx=\"18\" cy=\"20\" r=\"7\"/><circle class=\"f\" cx=\"42\" cy=\"20\" r=\"7\"/><circle class=\"f\" cx=\"18\" cy=\"42\" r=\"7\"/><circle cx=\"42\" cy=\"42\" r=\"7\"/>"},
    {"k": "n", "n": "Binding energy", "g": "Calculate mass defect, binding energy and separation energies.",
     "nuc": ["Δm", "B/A", "¹²C", "⁵⁶Fe", "Sₙ"], "fact": "Iron-56 sits near the top of the binding-energy curve, at about 8.8 MeV per nucleon.",
     "glyph": "<path d=\"M6 50C10 20 18 14 30 13s20 4 24 10\"/><circle class=\"f\" cx=\"30\" cy=\"13\" r=\"4\"/>"},
]

bank = {
    "S": [
        "True or false: a quantum particle is fully reflected at a step even if it has enough energy to pass it (E › V₀). [C 20228 Q.9]",
        "What is quantum-mechanical tunnelling? Explain tunnelling current. [C 20663 Q.5, C 20228 Q.12]",
        "Define zero-dimensional nanostructures. [C 20228 Q.13]",
        "Name two applications of the Schrödinger equation. [C 20228 Q.15]",
        "What is a multistage transistor amplifier? How does it differ from a single-stage one? RC coupling is used for ___ amplification. [D 30198 Q.6, D 92479 Q.14]",
        "What is the role of a coupling capacitor in a multistage transistor amplifier? [D 10684 Q.5]",
        "Define bel power gain. Explain the decibel system and define voltage gain in decibels. [D 10684 Q.4, D 10246 Q.17, D 152330 Q.3]",
        "A 1 dB change corresponds to what percentage change in power, and in voltage or current? [D 10246 Q.8, D 30198 Q.7]",
        "Explain the terms gain, frequency response, decibel gain and bandwidth. [D 10246 Q.24, C 4395 Q.19, C 4395 Q.8, D 30587 Q.7]",
        "Explain the 3 dB cut-off frequency. Why 3 dB and not 1 dB? [D 72981 Q.4]",
        "What is a thermodynamic system? Explain open and closed systems. [C 20224 Q.8, Q.10; D 120204 Q.2; D 53687 Q.5]",
        "What are thermodynamic (macroscopic) coordinates and their general characteristics? Which are needed to describe the mixture in an automobile cylinder? [C 20658 Q.7, D 120204 Q.11, C 40625 Q.7, D 32383 Q.5, D 53687 Q.6]",
        "Define intensive and extensive properties with examples. [D 140214 Q.4]",
        "Write the equation of state of an ideal gas. [D 140214 Q.8]",
        "Explain the concepts of heat and temperature. [D 13612 Q.7]",
        "Distinguish systems separated by adiabatic walls from those separated by diathermic walls. [C 40625 Q.8]",
        "What is the condition for thermodynamic equilibrium? Explain thermal equilibrium. [D 40049 Q.12, C 80281 Q.8, C 20658 Q.9, D 112416 Q.7]",
        "State and explain the zeroth law of thermodynamics. [C 60055 Q.14, D 40049 Q.11, C 20658 Q.8, D 120204 Q.4, D 140214 Q.1]",
        "What is the ideal-gas temperature scale? [D 140214 Q.3]",
        "What is a reservoir in thermodynamics? [D 53527 Q.12]",
        "What is an isobaric process? Which quantity stays constant? [C 80281 Q.10, D 40049 Q.1, D 73173 Q.16, D 53687 Q.11]",
        "Distinguish between microstates and macrostates. [C 20224 Q.12]",
        "Distinguish the microcanonical, canonical and grand canonical ensembles. [C 80281 Q.17, C 60055 Q.16, C 20224 Q.7]",
        "Explain mass defect, binding energy and packing fraction. When nucleons form a nucleus, binding energy is ___; the minimum energy to pull a nucleus apart is called ___. [C 2227 Q.17, C 80283 Q.23, D 140216 Q.1, D 141431 Q.7, C 80924 Q.16, C 60057 Q.9–10]",
    ],
    "P": [
        "Derive an energy expression for an electron trapped in a nanosheet. [C 20228 Q.31]",
        "Explain the quantum confinement effect in nanomaterials. [C 20228 Q.22, C 20663 Q.14]",
        "Describe the classification of nanomaterials according to their dimension. [C 20228 Q.19]",
        "Find the gain in dB for (i) a voltage gain of 30 and (ii) a power gain of 100. [D 10246 Q.30, D 30198 Q.29]",
        "Estimate the binding energy of ¹²C and its density. Find B and B/A of ³¹P (30.9737634 u). [D 40051 Q.25, C 20660 Q.13, C 41239 Q.18, D 122705 Q.7, PHY3C10-2019 Q.20]",
        "Sketch and explain the binding-energy curve. Explain nuclear stability and binding energy. [D 31198 Q.1, C 20660 Q.2, D 120206 Q.13, D 140853 Q.1]",
        "Explain proton and neutron separation energies. Find the binding energy of the last neutron in ⁷Li (⁷Li 7.016004 u, ⁶Li 6.015125 u, n 1.008665 u) in u, MeV and J. [D 120206 Q.14, C 2227 Q.23, D 91052 Q.3, D 51329 Q.13]",
    ],
    "E": [
        "What is an infinite square-well potential? Obtain the eigenfunctions and eigenvalues of a particle confined in it. [C 20663 Q.21]",
        "With a figure, explain the RC-coupled amplifier: circuit, working, frequency response and merits. Explain the working of a CE amplifier and its frequency response. [D 30198 Q.35, C 4172 Q.22, C 30816 Q.27, D 152330 Q.4, D 91757 Q.30, D 10684 Q.3]",
    ],
}

# id, unit, symbol, question, answers, distractors, clue, definition, bank refs, extras
C = []
def c(id, t, s, q, a, o, h, x, e, **kw):
    d = {"id": id, "t": t, "s": s, "q": q, "a": a, "o": o, "h": h, "x": x, "e": e}
    d.update(kw)
    C.append(d)

# ── Unit w: steps and tunnels (Nanoscience A1, A2) ──
c("w1", "w", "V₀", "A potential V(x) that jumps abruptly from one constant value to another is a potential ___?",
  ["step"], ["well", "barrier", "box"], "Think of a single stair.",
  "A potential step: for example V = 0 for x ‹ 0 and V = V₀ for x › 0. Where V is constant the kinetic energy is E − V, and that decides whether ψ oscillates (E › V) or decays (E ‹ V).", "S1, S4")
c("w2", "w", "ψ′", "At a finite potential step, ψ must be continuous. What else must be continuous: its slope or its curvature?",
  ["slope", "dψ/dx", "first derivative", "derivative"], ["curvature", "phase", "energy"], "Integrate the Schrödinger equation across a very thin slice.",
  "Integrating ψ″ = (2m/ħ²)(V − E)ψ across a slice of width 2ε gives a jump in ψ′ that vanishes as ε → 0, because V and ψ are finite. So ψ′ (the slope) is continuous; ψ″ jumps because V jumps.", "S1, E1", d="slope")
c("w3", "w", "k₂", "For an upward step with E › V₀, the wave number beyond the step is k₂ = √(2m(E − V₀))/ħ. Is k₂ larger or smaller than k₁?",
  ["smaller", "less", "lower"], ["larger", "equal", "zero"], "Compare the kinetic energies E and E − V₀.",
  "k₁ = √(2mE)/ħ and k₂ = √(2m(E − V₀))/ħ. The kinetic energy drops from E to E − V₀, so k₂ ‹ k₁ and the wavelength gets longer past the step.", "S1")
c("w4", "w", "R", "A particle with E › V₀ meets an upward step. Is it fully reflected, partly reflected or fully transmitted?",
  ["partly reflected", "partly", "partially reflected", "partially", "partial"], ["fully reflected", "fully transmitted", "absorbed"], "Classically it would always get through. Quantum waves behave differently at a sudden change.",
  "Partly reflected. R = [(k₁ − k₂)/(k₁ + k₂)]² is nonzero because k₂ ≠ k₁, and T = 1 − R. So the C 20228 statement that the particle is ‘fully reflected’ even with E › V₀ is false.", "S1", d="partly")
c("w5", "w", "1/9", "Upward step with E = 4V₀/3, so k₂ = k₁/2. What is the reflection probability R? (decimal)",
  ["0.11", "0.111", "1/9"], ["0.89", "0.33", "0.25"], "R = [(k₁ − k₂)/(k₁ + k₂)]².",
  "R = [(1 − ½)/(1 + ½)]² = (1/3)² = 1/9 ≈ 0.11, and T = 1 − R = 8/9 ≈ 0.89. Reflection and transmission share the incident probability current.", "S1", n=[0.105, 0.115], d="0.11", k="Step reflection")
c("w6", "w", "j", "j = (ħk/m)|A|² measures how much probability crosses a section per unit time. It is the probability ___?",
  ["current", "flux", "probability current"], ["density", "amplitude", "density of states"], "It flows, like charge in a wire.",
  "The probability current j = (ħk/m)|A|² for a wave Ae^{ikx}. Transmission is T = j_tra/j_inc = (k₂/k₁)|t|², not just |t|², because k changes across the step. R + T = 1 checks that no probability is lost.", "S1", d="current")
c("w7", "w", "κ", "Inside a barrier where E ‹ V₀, ψ is a sum of e^{+κx} and e^{−κx}, not a wave. What does the wave do inside the barrier?",
  ["decays", "decay", "decreases", "falls"], ["oscillates", "reflects", "stays constant"], "The opposite of growing.",
  "Inside the barrier ψ″ = +κ²ψ with κ = √(2m(V₀ − E))/ħ, so the solutions are real exponentials and the wave decays across the barrier. Its amplitude falls by a factor of about e^{−κd} over the width d.", "S2", d="decays")
c("w8", "w", "⇝", "Transmission through a finite region where E is less than V(x), so a wave emerges on the far side, is called?",
  ["tunnelling", "tunneling", "quantum tunnelling", "tunnel effect"], ["reflection", "diffraction", "scattering"], "A ghost walking through a wall.",
  "Tunnelling: the decaying wave still has a nonzero amplitude at the far edge of a barrier of finite width, so a travelling wave leaves the other side. Classically the particle could never cross.", "S2, S4")
c("w9", "w", "d", "For a thick barrier, T ≈ [16E(V₀ − E)/V₀²] e^{−2κd}. What physical quantity is d?",
  ["width", "barrier width", "thickness"], ["height", "energy", "decay constant"], "Measured in nanometres along x.",
  "d is the barrier width. When κd ≫ 1, sinh κd ≈ e^{κd}/2, which gives T ≈ [16E(V₀ − E)/V₀²] e^{−2κd}. The factor e^{−2κd} is the square of the amplitude decay across the width.", "S2")
c("w10", "w", "5.12", "An electron has V₀ − E = 1.0 eV. Find κ = √(2m(V₀ − E))/ħ in nm⁻¹.",
  ["5.12", "5.1"], ["2.56", "10.2", "0.512"], "Work in SI units, then divide by 10⁹.",
  "κ = √(2 × 9.11×10⁻³¹ × 1.602×10⁻¹⁹)/1.055×10⁻³⁴ = 5.12×10⁹ m⁻¹ = 5.12 nm⁻¹. For d = 0.50 nm, e^{−2κd} = e^{−5.12} ≈ 6.0×10⁻³.", "S2", n=[5.0, 5.25], k="Decay constant κ")
c("w11", "w", "e⁻²", "Thick barrier with κ = 5 nm⁻¹. The width grows by 0.20 nm. By what factor does T change?",
  ["0.135", "0.14"], ["0.368", "2.0", "0.018"], "The prefactor cancels in the ratio.",
  "T_new/T_old = e^{−2κΔd} = e^{−2 × 5 × 0.20} = e^{−2} = 0.135. The prefactor 16E(V₀ − E)/V₀² stays the same, so it cancels.", "S2", n=[0.13, 0.14], k="Transmission ratio")
c("w12", "w", "STM", "Which microscope images a surface using the tunnelling current across a gap between a sharp tip and the sample? (abbreviation)",
  ["STM", "scanning tunnelling microscope", "scanning tunneling microscope"], ["AFM", "SEM", "TEM"], "Its name contains the effect it uses.",
  "The scanning tunnelling microscope. Since I ∝ T ∝ e^{−2κd}, a tiny change in the gap d changes the current by a large factor, which gives atomic height resolution. It is a key application of the Schrödinger equation.", "S2, S4")
c("w13", "w", "ln10", "In an STM, κ = 11 nm⁻¹. By how many nm must the gap shrink to make the current ten times larger?",
  ["0.105", "0.10", "0.1"], ["0.21", "0.0105", "1.05"], "Solve 10 = e^{2κΔd}.",
  "10 = e^{2κΔd}, so Δd = ln 10/(2κ) = 2.303/22 = 0.105 nm. The tip moves closer.", "S2", n=[0.1, 0.11], k="STM gap change")
c("w14", "w", "0", "E ‹ V₀ at a step that stays high for all x › 0 (no far side). What is the transmitted current: zero or nonzero?",
  ["zero", "0", "none"], ["nonzero", "infinite", "half"], "Is there a far edge for the wave to leave from?",
  "A decaying tail enters the step region, but no wave leaves, so the transmitted current is zero and R = 1. Tunnelling needs a barrier of finite width, so the tail can reach the far boundary.", "S2", d="zero")

# ── Unit b: boxes, sheets and dots (Nanoscience A3, A4, A5, A6, A8) ──
c("b1", "b", "∞|∞", "A region with V = 0 inside and V → ∞ outside, so the particle can never leave, is an infinite potential ___?",
  ["well", "square well", "box"], ["step", "barrier", "hill"], "The particle sits at the bottom of a bottomless pit… turned upside down.",
  "An infinite potential well (particle in a box) of width L: V = 0 for 0 ‹ x ‹ L and V → ∞ outside, so ψ = 0 outside and at both walls. Only standing waves that fit exactly between the walls are allowed.", "E1, S4", d="well")
c("b2", "b", "kL", "Inside the well, ψ = A sin kx (B = 0 from ψ(0) = 0). The condition ψ(L) = 0 means sin kL = 0. So kL = n times what constant?",
  ["pi", "π"], ["2pi", "e", "h"], "Where does the sine graph cross zero?",
  "sin kL = 0 gives kL = nπ, n = 1, 2, 3, … The value n = 0 gives ψ = 0 everywhere (no particle) and negative n gives the same states, so they are excluded.", "E1", d="π", k="Well boundary condition")
c("b3", "b", "n²", "Eₙ = n²h²/8mL². How many times E₁ is the energy E₃?",
  ["9", "nine"], ["3", "6", "27"], "Square the quantum number.",
  "Eₙ = n²h²/8mL² = n²π²ħ²/2mL². So E₂ = 4E₁ and E₃ = 9E₁: the levels rise as 1 : 4 : 9.", "E1", n=[9, 9], k="Level ratio")
c("b4", "b", "E₁≠0", "The lowest energy E₁ = h²/8mL² of a confined particle is not zero. It is called the ___ energy?",
  ["zero-point", "zero point", "zeropoint"], ["Fermi", "binding", "ionization"], "Even at absolute zero it remains.",
  "The zero-point energy: a confined particle can never be completely at rest. For an electron in a 1.0 nm well, E₁ = 0.376 eV.", "E1")
c("b5", "b", "0.376", "An electron is in an infinite well of width 1.0 nm. Find E₁ = h²/8mL² in eV.",
  ["0.376", "0.38"], ["1.50", "3.38", "0.094"], "h² = 4.39×10⁻⁶⁷; divide by 8 m L², then by 1.602×10⁻¹⁹.",
  "E₁ = (6.626×10⁻³⁴)²/(8 × 9.11×10⁻³¹ × (10⁻⁹)²) = 6.02×10⁻²⁰ J = 0.376 eV. Then E₂ = 4E₁ = 1.50 eV and E₃ = 9E₁ = 3.38 eV.", "E1", n=[0.37, 0.385], k="E₁ in a 1 nm well")
c("b6", "b", "×4", "The width of an infinite well is halved. By what factor does each energy level change?",
  ["4", "four"], ["2", "0.5", "8"], "E depends on 1/L².",
  "Eₙ ∝ 1/L², so halving L multiplies every level, and every gap (2n + 1)h²/8mL², by 4. In a large box the levels crowd together; in a nanometre box they are widely spaced.", "E1, P1", n=[4, 4], k="Size dependence")
c("b7", "b", "√2/L", "ψₙ = A sin(nπx/L) in a well of width L. Normalization gives A² × (L/2) = 1. What is A²?",
  ["2/L"], ["1/L", "L/2", "2L"], "Solve for A².",
  "∫₀ᴸ A² sin²(nπx/L) dx = A²L/2 = 1, so A² = 2/L and A = √(2/L). Then ψₙ = √(2/L) sin(nπx/L) — the normalized eigenfunctions.", "E1", k="Normalization")
c("b8", "b", "XYZ", "Writing ψ = X(x)Y(y)Z(z) to split the 3D Schrödinger equation into three 1D equations is called separation of ___?",
  ["variables"], ["constants", "energies", "states"], "Each factor depends on one coordinate only.",
  "Separation of variables: substitute ψ = XYZ and divide by XYZ. Each ratio X″/X, Y″/Y, Z″/Z depends on one variable only, so each is a constant, and E = E_x + E_y + E_z.", "P1")
c("b9", "b", "1↕", "An electron is in a nanosheet. In how many directions is it confined?",
  ["1", "one"], ["2", "3", "0"], "The sheet is thin in only one direction.",
  "A nanosheet is a few nanometres thick along z and very large along x and y. The electron is confined along z only, so its energy is E = n_z²h²/8mt² + ħ²(k_x² + k_y²)/2m.", "P1, P3", n=[1, 1], k="Nanosheet confinement")
c("b10", "b", "k²", "In a nanosheet, the free-direction energy ħ²k_x²/2m has no wall to restrict k_x. Is this part discrete or continuous?",
  ["continuous"], ["discrete", "quantized", "zero"], "No boundary, no standing-wave condition.",
  "Continuous. Along a free direction ψ = e^{ik_x x}, X″ = −k_x²X, so E_x = ħ²k_x²/2m with any k_x. Only the confined term n_z²h²/8mt² is discrete.", "P1")
c("b11", "b", "n_z", "In a nanosheet, each value of n_z starts a range of closely spaced energies called a ___?",
  ["sub-band", "subband", "sub band"], ["valence band", "gap", "shell"], "A smaller band inside the band.",
  "A sub-band: E = n_z²h²/8mt² + ħ²(k_x² + k_y²)/2m. The discrete n_z term sets the bottom of the sub-band and the continuous free terms fill it in. A nanowire gives a sub-band for each pair (n_y, n_z).", "P1, S4")
c("b12", "b", "0.376", "Nanosheet of thickness 1.0 nm: h²/8mt² = 0.376 eV. Gap between the bottoms of the n_z = 1 and n_z = 2 sub-bands, in eV?",
  ["1.13", "1.128"], ["0.376", "1.50", "0.752"], "(2² − 1²) × 0.376.",
  "ΔE = (2² − 1²) × 0.376 eV = 3 × 0.376 = 1.13 eV. Within each sub-band the free motion along x and y adds a continuous ħ²k²/2m on top of this bottom.", "P1", n=[1.1, 1.15], k="Sub-band gap")
c("b13", "b", "0D", "A nanostructure with all three dimensions in the 1–100 nm range, confined in every direction, is ___-dimensional?",
  ["zero", "0", "0D"], ["one", "two", "three"], "Count the free directions.",
  "Zero-dimensional: confined in all three directions, free in none, so every energy is discrete, as in an atom. Quantum dots, nanodots and nanoparticles (such as a 15 nm silicon particle) are examples.", "S3, P3", d="zero")
c("b14", "b", "1D", "A nanowire is confined in two directions and free in one. What is its dimensionality?",
  ["1D", "one", "1"], ["2D", "0D", "3D"], "The name counts the free directions.",
  "One-dimensional: dimensionality = 3 − (number of confined directions) = 3 − 2 = 1. Nanowires, nanorods, nanobelts and nanotubes are 1D. A thin film or nanosheet is 2D, and a bulk solid is 3D.", "P3", d="1D")
c("b15", "b", "3−c", "Dimensionality of a nanostructure = 3 minus the number of ___ directions?",
  ["confined"], ["free", "long", "degenerate"], "Not the directions in which the electron moves freely.",
  "Dimensionality counts the free directions, so it is 3 − (confined directions). A thin film has one small dimension, yet it is a 2D material.", "P3, S3")
c("b16", "b", "atom", "A quantum dot has only discrete levels, like an atom. It is often called an artificial ___?",
  ["atom"], ["molecule", "crystal", "nucleus"], "Its spectrum looks like hydrogen’s.",
  "An artificial atom: in a dot no motion is free, so E = h²(n_x² + n_y² + n_z²)/8md² is fully discrete. A smaller dot has more widely spaced levels.", "S3, P3")
c("b17", "b", "g=3", "In a cubic nanodot, (2,1,1), (1,2,1) and (1,1,2) share one energy. What is the degeneracy of this level?",
  ["3", "three"], ["1", "6", "2"], "Count the rearrangements.",
  "Degeneracy is the number of states with the same energy. Here n_x² + n_y² + n_z² = 6 for all three, so the level is three-fold degenerate. (1,1,1) → 3 is single; (3,2,1) in six orders → 14 is six-fold.", "S3", n=[3, 3], k="Degeneracy")
c("b18", "b", "Lc", "Critical width L_c = √(3h²/8mk_BT) for a free electron at 300 K, in nm?",
  ["6.6", "6.61"], ["25.5", "0.66", "66"], "Set the gap E₂ − E₁ = 3h²/8mL² equal to k_BT.",
  "L_c = √(3 × (6.626×10⁻³⁴)²/(8 × 9.11×10⁻³¹ × 1.38×10⁻²³ × 300)) = 6.6×10⁻⁹ m. In GaAs (m* = 0.067 m₀), L_c = 25.5 nm. Below L_c the levels stay separate at room temperature.", "P3", n=[6.4, 6.8], k="Confinement length")
c("b19", "b", "×3", "GaAs: one confined direction of 10 nm gives 0.056 eV. Lowest energy of a 10 nm cubic dot, (1,1,1), in eV?",
  ["0.17", "0.168"], ["0.056", "0.11", "0.50"], "Each confined direction adds the same term.",
  "A cubic dot has three confined directions, so (1,1,1) gives 3 × 0.056 = 0.17 eV. A 10 nm square wire gives 2 × 0.056 = 0.11 eV. Each extra confined direction raises the lowest energy.", "P3", n=[0.16, 0.175], k="Dot ground energy")

# ── Unit x: excitons and confinement (Nanoscience A7) ──
c("x1", "x", "h⁺", "The empty state left in the valence band, which moves through the crystal like a particle of charge +e, is a?",
  ["hole"], ["positron", "exciton", "phonon"], "Neighbouring electrons fill it one after another.",
  "A hole: the vacancy left when an electron leaves the valence band. Neighbouring electrons move into it in turn, so the empty state moves and behaves as a particle of charge +e with its own effective mass m_h*.", "P2")
c("x2", "x", "m*", "Inside a crystal an electron responds to a force as if it had a different mass. This is its ___ mass?",
  ["effective"], ["reduced", "rest", "relativistic"], "The periodic potential of the ions changes the response.",
  "The effective mass m_e* (and m_h* for a hole), written as multiples of m₀ = 9.11×10⁻³¹ kg. In CdS, m_e* ≈ 0.21 m₀ and m_h* ≈ 0.8 m₀.", "P2")
c("x3", "x", "e⁻h⁺", "A bound pair of a photo-excited electron and the hole it leaves behind is called an?",
  ["exciton"], ["polaron", "phonon", "plasmon"], "A hydrogen atom with a hole in place of the proton.",
  "An exciton: light with hν › E_g makes the pair, and the opposite charges attract and orbit their centre of mass. It is a quasi-particle; after a short time the pair recombines and emits light.", "P2")
c("x4", "x", "μ*", "μ* = m_e*m_h*/(m_e* + m_h*) is the exciton’s ___ mass?",
  ["reduced"], ["effective", "rest", "total"], "It is smaller than either mass.",
  "The reduced mass: two bodies orbiting each other move like one body of mass μ* about their centre of mass. 1/μ* = 1/m_e* + 1/m_h*.", "P2")
c("x5", "x", "0.166", "CdS has m_e* = 0.21 m₀ and m_h* = 0.8 m₀. Find the exciton reduced mass in units of m₀.",
  ["0.166", "0.17"], ["1.01", "0.21", "0.5"], "Product over sum.",
  "μ* = (0.21 × 0.8)/(0.21 + 0.8) m₀ = 0.168/1.01 = 0.166 m₀, smaller than either mass.", "P2", n=[0.16, 0.17], k="CdS reduced mass")
c("x6", "x", "aB*", "a_B* = ε_r(m₀/μ*)a₀. For CdS, ε_r = 8.9, μ* = 0.166 m₀ and a₀ = 0.0529 nm. Find the exciton Bohr radius in nm.",
  ["2.8", "2.84"], ["0.0529", "6.0", "0.29"], "Replace ε₀ by ε_rε₀ and m₀ by μ* in the Bohr radius.",
  "a_B* = 8.9 × 0.0529/0.166 = 2.8 nm, so the CdS exciton is about 6 nm across (a diameter) — about 50 times a hydrogen atom.", "P2", n=[2.7, 2.9], k="Exciton Bohr radius")
c("x7", "x", "13.6", "The exciton binding energy is E_R* = (μ*/m₀)(13.6 eV/ε_r²). The 13.6 eV is the binding energy of which atom?",
  ["hydrogen", "h"], ["helium", "carbon", "lithium"], "The simplest atom, one proton and one electron.",
  "Hydrogen: E_R = 13.6 eV. For CdS, E_R* = 0.166 × 13.6/8.9² = 0.029 eV, about 500 times weaker, because the crystal screens the attraction and μ* is small.", "P2", d="hydrogen")
c("x8", "x", "MW", "An exciton in a semiconductor with large ε_r, with a radius much larger than the lattice spacing, is a ___ exciton?",
  ["Mott-Wannier", "Wannier", "Mott Wannier"], ["Frenkel", "Bohr", "Rydberg"], "Two names joined by a dash.",
  "A Mott–Wannier exciton: strong screening weakens the attraction, so the pair orbits far apart; binding is about 0.1 eV or less. A Frenkel exciton (small ε_r) is about one unit cell in size and bound by about 1 eV.", "P2", d="Mott-Wannier")
c("x9", "x", "1 cell", "An exciton about one unit cell in size, bound by about 1 eV in a material with very small ε_r, is a ___ exciton?",
  ["Frenkel"], ["Mott-Wannier", "Bohr", "Rydberg"], "One name, not two.",
  "A Frenkel exciton: little screening, so a strong attraction holds the electron and hole on the same cell. Compare the large, weakly bound Mott–Wannier exciton of semiconductors.", "P2")
c("x10", "x", "QCE", "The change in energy levels when a crystal’s size becomes comparable to the exciton size is the quantum ___ effect?",
  ["confinement"], ["tunnelling", "Hall", "Zeeman"], "The walls squeeze the electron and hole.",
  "The quantum confinement effect: in a nanocrystal the walls, not the Coulomb attraction, limit the motion of the electron and hole, so the levels become discrete and size-dependent and the band gap grows as the crystal shrinks.", "P2, P3")
c("x11", "x", "Eg↑", "As a semiconductor nanocrystal gets smaller, its band gap ___?",
  ["increases", "increase", "widens", "rises", "grows"], ["decreases", "stays the same", "vanishes"], "Smaller box, higher levels.",
  "The gap increases: ΔE = E_g(nano) − E_g(bulk) is dominated at small r by the confinement term h²/8μ*r², which raises the electron levels and lowers the hole levels.", "P2")
c("x12", "x", "1/r²", "In ΔE = h²n²/8μ*r² − 1.8e²/4πε₀ε_r r − 0.248E_R*, the confinement term goes as 1/rᵖ. What is p?",
  ["2", "two"], ["1", "3", "0.5"], "Particle-in-a-box energy depends on size squared.",
  "p = 2: the first term is the particle-in-a-box energy of the electron plus the hole, h²/8m_e*r² + h²/8m_h*r² = h²/8μ*r². It wins at small r. The Coulomb term goes as 1/r and lowers the gap a little.", "P2", n=[2, 2], k="Confinement term")
c("x13", "x", "−1/r", "Which term of ΔE goes as 1/r and lowers the gap a little?",
  ["Coulomb", "coulomb term", "coulomb attraction"], ["confinement", "correlation", "exchange"], "The attraction between opposite charges.",
  "The Coulomb term −1.8e²/4πε₀ε_r r: the electron–hole attraction. The third term, −0.248E_R*, is a small size-independent correlation correction.", "P2", d="Coulomb")
c("x14", "x", "0.94", "CdSe nanocrystal, μ* = 0.10 m₀, r = 2 nm. Confinement term h²/8μ*r² in eV?",
  ["0.94", "0.93"], ["0.23", "0.12", "3.76"], "Use 0.10 × 9.11×10⁻³¹ kg and r = 2×10⁻⁹ m.",
  "h²/8μ*r² = (6.626×10⁻³⁴)²/(8 × 9.11×10⁻³² × (2×10⁻⁹)²) = 1.51×10⁻¹⁹ J = 0.94 eV. At r = 4 nm it is a quarter of this, 0.23 eV.", "P2", n=[0.92, 0.95], k="CdSe confinement")
c("x15", "x", "λ↓", "A shift of the absorption edge to shorter wavelength in smaller particles is a ___ shift?",
  ["blue"], ["red", "Stokes", "Doppler"], "Towards the violet end of the spectrum.",
  "A blue shift: a larger gap means a higher photon energy and a shorter wavelength, λ(nm) = 1240/E(eV). The absorption edge and the emission peak both move towards the blue as size decreases.", "P2")
c("x16", "x", "315", "CuAlO₂ particles 10 nm across have a band gap of 3.94 eV. Find the absorption-edge wavelength in nm.",
  ["315"], ["371", "394", "1240"], "λ(nm) = 1240/E(eV).",
  "λ = 1240/3.94 = 315 nm. Bulk CuAlO₂ (3.34 eV) has its edge at 1240/3.34 = 371 nm, so the edge moved 56 nm towards the blue.", "P2", n=[313, 317], k="Absorption edge")
c("x17", "x", "CdSe", "CdSe quantum dots of different sizes glow under UV light. Which colour do the largest dots glow?",
  ["red"], ["blue", "violet", "green"], "Largest dot, smallest gap, longest wavelength.",
  "Red. The largest dots have the smallest gap, so they emit the longest wavelength. As the size decreases the emission moves towards blue, so the size chooses the colour.", "P2")

# ── Unit m: stages and decibels (Electronics II E1, E2, E7, E8, E9) ──
c("m1", "m", "≥2", "An amplifier with more than one stage of amplification is called a ___ amplifier?",
  ["multistage", "multi-stage", "multi stage"], ["single-stage", "push-pull", "differential"], "One stage is rarely enough to drive a loudspeaker.",
  "A multistage transistor amplifier joins several stages so the total gain is large enough, for example to raise a microphone’s milliwatts to a loudspeaker’s watts. A single-stage amplifier has one transistor stage and is used when that is enough.", "S5")
c("m2", "m", "→→", "Connecting stages so the output of each feeds the input of the next is called a ___ connection?",
  ["cascade", "cascaded"], ["parallel", "feedback", "bridge"], "Like a waterfall over several steps.",
  "A cascade: the signal V_S becomes G₁V_S, then G₁G₂V_S, then G₁G₂G₃V_S. The overall gain is the product of the stage gains.", "S5")
c("m3", "m", "G₁G₂G₃", "Three stages have voltage gains of 10, 20 and 15. What is the overall gain (ideal, no loading)?",
  ["3000"], ["45", "300", "30000"], "Multiply, don’t add.",
  "G = G₁ × G₂ × G₃ = 10 × 20 × 15 = 3000. In a real cascade each stage loads the one before, so the total is somewhat less.", "S5", n=[3000, 3000], k="Cascade gain")
c("m4", "m", "RC→V", "RC coupling is used mainly for ___ amplification?",
  ["voltage"], ["power", "current", "frequency"], "Transformer coupling is chosen for the other kind.",
  "Voltage amplification. RC coupling gives a good audio response cheaply but matches impedances poorly, so it is used in the early (voltage) stages. Transformer coupling is the choice for power amplification.", "S5, E2")
c("m5", "m", "C꜀", "A capacitor that joins one amplifier stage to the next is called a ___ capacitor?",
  ["coupling"], ["bypass", "filter", "tank"], "It couples the stages together.",
  "The coupling capacitor C_C. It blocks d.c., so one stage’s bias does not disturb the next stage’s operating point, and it passes the a.c. signal with little loss.", "S6")
c("m6", "m", "X꜀→∞", "What does the coupling capacitor block: d.c. or the a.c. signal?",
  ["dc", "d.c.", "direct current"], ["ac", "the signal", "noise"], "Think of X_C at f = 0.",
  "It blocks d.c.: X_C = 1/(2πfC) → ∞ at f = 0, an open circuit. For the signal, a large C makes X_C small compared with the next stage’s input resistance, so the signal passes.", "S6", d="d.c.")
c("m7", "m", "318", "A 10 µF coupling capacitor at 50 Hz. Find its reactance in Ω.",
  ["318"], ["3.18", "3180", "31.8"], "X_C = 1/(2πfC).",
  "X_C = 1/(2π × 50 × 10×10⁻⁶) = 318 Ω. At d.c. (f = 0) the reactance is infinite.", "S6", n=[315, 321], k="Reactance at 50 Hz")
c("m8", "m", "bel", "Power gain = log₁₀(P_out/P_in) is measured in which unit, named after the inventor of the telephone?",
  ["bel", "bels"], ["decibel", "neper", "phon"], "Alexander Graham ___.",
  "The bel: G = log₁₀(P_out/P_in) bel. The decibel is a tenth of a bel, so G(dB) = 10 log₁₀(P_out/P_in).", "S7")
c("m9", "m", "1B=?", "One bel equals how many decibels?",
  ["10", "ten"], ["100", "20", "3"], "‘Deci’ means a tenth.",
  "1 bel = 10 dB. So a power gain of 1000 is 3 bel = 30 dB, and 46 dB = 4.6 bel, a power ratio of 10^4.6 ≈ 39 800.", "S7", n=[10, 10], k="Bel to decibel")
c("m10", "m", "20log", "Voltage gain in dB = ___ × log₁₀(V_out/V_in)?",
  ["20", "twenty"], ["10", "2", "40"], "Power goes as V².",
  "20 log₁₀(V_out/V_in): with equal resistances, P = V²/R, so 10 log(V²_out/V²_in) = 20 log(V_out/V_in). The same holds for current with P = I²R.", "S7, P4", n=[20, 20], k="Voltage dB factor")
c("m11", "m", "29.5", "Find the gain in dB for a voltage gain of 30.",
  ["29.54", "29.5"], ["14.77", "30", "3.0"], "Use 20 log₁₀, not 10 log₁₀.",
  "20 log₁₀ 30 = 20 × 1.477 = 29.54 dB. Using 10 log₁₀ (14.77) is the classic mistake: that is for power ratios.", "P4", n=[29.4, 29.7], k="dB of voltage gain 30")
c("m12", "m", "100→", "Find the gain in dB for a power gain of 100.",
  ["20", "twenty"], ["40", "10", "2"], "10 log₁₀ of the power ratio.",
  "10 log₁₀ 100 = 10 × 2 = 20 dB = 2 bel. A voltage gain of 100 would be 40 dB, because voltage uses 20 log₁₀.", "P4", n=[20, 20], k="dB of power gain 100")
c("m13", "m", "0 dB", "Output power equals input power. What is the gain in dB?",
  ["0", "zero"], ["1", "10", "-3"], "log₁₀ 1 = ?",
  "0 dB, since log₁₀ 1 = 0. A positive dB gain is amplification; a negative dB gain is a loss.", "S7", n=[0, 0], k="Unity gain in dB")
c("m14", "m", "+3", "Doubling the power gain adds how many dB?",
  ["3"], ["6", "2", "10"], "10 log₁₀ 2.",
  "10 log₁₀ 2 = 3.01 dB, so each doubling of power adds 3 dB. Doubling a voltage gain adds 20 log₁₀ 2 = 6 dB; a tenfold power increase adds 10 dB.", "S7", n=[2.9, 3.1], k="Doubling power")
c("m15", "m", "Σ", "For a cascade, the overall dB gain is the ___ of the stage dB gains?",
  ["sum", "total"], ["product", "difference", "ratio"], "Logarithms turn products into this.",
  "The sum: 20 log(V₂/V₁ · V₃/V₂) = 20 log(V₂/V₁) + 20 log(V₃/V₂). This is a main reason gains are quoted in decibels.", "S7, S5")
c("m16", "m", "ear", "Decibels suit audio because the ear responds to the ___ of sound intensity?",
  ["logarithm", "log"], ["square", "square root", "cube"], "Equal ratios sound like equal steps.",
  "The logarithm: the ear hears equal intensity ratios as equal steps in loudness, so a logarithmic (dB) scale matches hearing.", "S7")
c("m17", "m", "26%", "A 1 dB change in power level is about what percentage change?",
  ["26"], ["12", "50", "35"], "Undo the log: 10^0.1.",
  "10 log₁₀(P₂/P₁) = 1 gives P₂/P₁ = 10^0.1 = 1.259, about 26%. That matches option (iii) in D 30198 Q.7.", "S8", n=[25, 27], k="1 dB in power")
c("m18", "m", "12%", "A 1 dB change in voltage or current level is about what percentage change?",
  ["12"], ["26", "50", "22"], "Undo the log: 10^0.05.",
  "20 log₁₀(V₂/V₁) = 1 gives V₂/V₁ = 10^0.05 = 1.122, about 12%. Check: 1.122² = 1.259, the power ratio.", "S8", n=[11.5, 12.5], k="1 dB in voltage")

# ── Unit f: response and RC coupling (Electronics II E3, E10, E11) ──
c("f1", "f", "A(f)", "The curve of an amplifier’s gain against signal frequency is its frequency ___?",
  ["response"], ["spectrum", "characteristic", "load line"], "How the gain responds to frequency.",
  "The frequency response. Gain varies with frequency because capacitor reactances change: low at the low end (coupling and bypass capacitors), flat in the midband, low at the high end (junction and stray capacitances).", "S9, E2")
c("f2", "f", "BW", "The range of frequencies over which the voltage gain is at least 70.7% of the maximum is the ___?",
  ["bandwidth", "band width"], ["midband", "cut-off", "Q factor"], "f₂ − f₁.",
  "The bandwidth BW = f₂ − f₁, between the lower and upper cut-off frequencies. For distortion-free amplification the signal frequencies must lie inside it.", "S9")
c("f3", "f", "1/√2", "At a cut-off frequency, the voltage gain is what fraction of its maximum?",
  ["0.707", "0.71"], ["0.5", "0.794", "0.9"], "One over the square root of two.",
  "A_v = A_max/√2 = 0.707 A_max. The fall is 20 log₁₀ √2 = 3.01 dB, so the cut-offs are the 3 dB frequencies.", "S9, S10", n=[0.7, 0.71], k="Cut-off gain")
c("f4", "f", "P/2", "At a cut-off frequency, the output power is what fraction of the midband power?",
  ["0.5", "half", "1/2"], ["0.707", "0.25", "0.794"], "Square the voltage fraction.",
  "(0.707)² = 0.5, so the cut-offs are also called the half-power frequencies. Half power is 10 log₁₀(1/2) = −3 dB.", "S10", n=[0.5, 0.5], d="0.5", k="Half-power point")
c("f5", "f", "−1dB", "A 1 dB drop leaves what fraction of the power?",
  ["0.794", "0.79"], ["0.5", "0.707", "0.891"], "10^−0.1.",
  "10^−0.1 = 0.794, a fall of only about 21% that the ear hardly notices. That is why the cut-off is set at 3 dB (half power), a clear physical point, not at 1 dB.", "S10", n=[0.79, 0.8], k="1 dB drop")
c("f6", "f", "17970", "Max gain 200; the gain falls to 141.4 at 30 Hz and at 18 kHz. Find the bandwidth in Hz.",
  ["17970"], ["18000", "18030", "540"], "f₂ − f₁.",
  "f₁ = 30 Hz, f₂ = 18 000 Hz, so BW = 18 000 − 30 = 17 970 Hz. The centre frequency is f₀ = √(30 × 18 000) ≈ 735 Hz.", "S9", n=[17960, 17980], k="Bandwidth example")
c("f7", "f", "√f₁f₂", "The centre frequency f₀ = √(f₁f₂) is the ___ mean of the cut-offs?",
  ["geometric"], ["arithmetic", "harmonic", "weighted"], "Square root of a product.",
  "The geometric mean. For f₁ = 30 Hz and f₂ = 18 kHz, f₀ ≈ 735 Hz, much nearer the low cut-off than the arithmetic mean would be.", "S9")
c("f8", "f", "low f", "At low frequencies the gain falls because the coupling and bypass capacitors have ___ reactance?",
  ["high", "large"], ["low", "zero", "negative"], "X_C = 1/(2πfC) with small f.",
  "High reactance: C_C passes only part of the signal, and C_E cannot bypass R_E well, so negative feedback through R_E cuts the gain. Below about 50 Hz the RC-coupled gain falls.", "E2, S9")
c("f9", "f", "Cbe", "At high frequencies, which small capacitance of the transistor lowers the gain?",
  ["junction", "junction capacitance", "base-emitter junction"], ["coupling", "bypass", "electrolytic"], "It lives inside the transistor, between base and emitter.",
  "The base–emitter junction capacitance: its reactance becomes small, it diverts the signal and lowers β. C_C is a short circuit, so loading by the next stage is at its full value. Above about 20 kHz the gain falls.", "E2", d="junction")
c("f10", "f", "180°", "In a common-emitter stage, the output is how many degrees out of phase with the input?",
  ["180"], ["90", "0", "360"], "The collector voltage falls when the base current rises.",
  "180°: V_C = V_CC − I_CR_C, so a rise in base current raises I_C, raises the drop across R_C and lowers V_C. The output is a larger, inverted copy.", "E2", n=[180, 180], k="CE phase shift")
c("f11", "f", "2×180°", "Two CE stages in cascade: is the output in phase with the input or inverted?",
  ["in phase", "inphase", "same phase"], ["inverted", "90° out", "quadrature"], "Two half-turns.",
  "In phase: each CE stage inverts, and two inversions cancel. An even number of CE stages gives no inversion; an odd number inverts.", "E2", d="in phase")
c("f12", "f", "C_E", "Which capacitor gives the signal a low-reactance path past the emitter resistor R_E?",
  ["bypass", "emitter bypass"], ["coupling", "input", "filter"], "It lets the signal go around.",
  "The emitter bypass capacitor C_E. Without it much of the gain would be lost to negative feedback across R_E. R₁, R₂ and R_E set and stabilise the bias.", "E2", d="bypass")
c("f13", "f", "R‖R", "Loading: the first stage’s R_C is in parallel with the next stage’s input ___?",
  ["resistance", "impedance"], ["capacitance", "current", "voltage"], "R_in of the next stage.",
  "The input resistance R_in. The first stage works into R_C ∥ R_in, a smaller load, so its gain falls. The last stage is not loaded this way. Total gain = product of the loaded gains.", "E2")
c("f14", "f", "40", "One stage alone has gain 60 with R_C = 500 Ω. The next stage has R_in = 1 kΩ. Find the loaded gain of the first stage.",
  ["40"], ["60", "20", "30"], "Gain scales with the effective load.",
  "R_C ∥ R_in = 500 × 1000/1500 = 333 Ω, so the gain is 60 × 333/500 = 40. With a second stage of 60, the total is about 2400, not 60² = 3600.", "E2", n=[39.5, 40.5], k="Loaded gain")
c("f15", "f", "RC₹", "RC coupling is cheap and light because it needs only resistors and ___?",
  ["capacitors", "capacitor"], ["transformers", "inductors", "diodes"], "The C in RC.",
  "Capacitors. Merits: excellent audio frequency response, low cost, small size. Limits: low gain from loading, noisy with age in moist climates, and poor impedance matching.", "E2")
c("f16", "f", "Z≠Z", "RC coupling delivers little power to a low-resistance loudspeaker because of poor impedance ___?",
  ["matching"], ["coupling", "stability", "balance"], "Source and load should be alike for maximum power.",
  "Poor impedance matching: the high output resistance of a stage cannot transfer much power into a low-resistance speaker. So RC coupling is rarely used in the final power stage; transformer coupling is.", "E2")

# ── Unit s: systems and equilibrium (Thermodynamics T1–T8) ──
c("s1", "s", "sys", "The part of the Universe selected for study, such as a gas in a cylinder, is the thermodynamic ___?",
  ["system"], ["surroundings", "boundary", "reservoir"], "What you put inside the imaginary box.",
  "A thermodynamic system. Everything near it that can affect it is the surroundings, and the boundary (real or imaginary, fixed or movable) separates the two.", "S11")
c("s2", "s", "env", "Everything near a system that can affect it is called the ___?",
  ["surroundings", "surrounding", "environment"], ["boundary", "universe", "ensemble"], "Around the system.",
  "The surroundings. For a pressure cooker on a flame, the surroundings are the flame, the stove and the kitchen air.", "S11", d="surroundings")
c("s3", "s", "m+E", "A system that exchanges both matter and energy with its surroundings is ___?",
  ["open"], ["closed", "isolated", "adiabatic"], "An uncovered pan of boiling water.",
  "An open system, such as water boiling in an open pan: steam (matter) and heat (energy) both cross the boundary.", "S11")
c("s4", "s", "E only", "A system that exchanges energy but not matter is ___?",
  ["closed"], ["open", "isolated", "diathermic"], "A sealed pressure cooker on a flame.",
  "A closed system: heat and work cross the boundary, but no matter does. Example: a sealed pressure cooker or gas in a sealed cylinder with a piston.", "S11")
c("s5", "s", "none", "A system that exchanges neither matter nor energy is ___?",
  ["isolated"], ["closed", "open", "diathermic"], "An ideal sealed vacuum flask.",
  "An isolated system: nothing crosses the boundary. Coffee in an ideal sealed vacuum flask comes close.", "S11")
c("s6", "s", "pVT", "Large-scale quantities like p, V and T that fix a system’s state are called macroscopic or ___ coordinates?",
  ["thermodynamic"], ["microscopic", "generalized", "molecular"], "Named after the subject itself.",
  "Thermodynamic (macroscopic) coordinates. They make no assumption about the structure of matter, are few, are suggested by our senses, and can generally be measured directly. A microscopic description needs about 10²³ numbers.", "S12")
c("s7", "s", "4", "How many macroscopic quantities describe the mixture in an automobile engine cylinder?",
  ["4", "four"], ["2", "3", "6"], "Amount/composition, plus three more you can measure.",
  "Four: the quantity and composition of the mixture, its volume (set by the piston position), its pressure, and its temperature.", "S12", n=[4, 4], k="Engine cylinder coordinates")
c("s8", "s", "T,p", "Pressure, temperature and density do not change when you cut a system in half. Such variables are ___?",
  ["intensive"], ["additive", "conjugate", "molar"], "‘In’ the material, not how much of it.",
  "Intensive variables (p, T, density) are independent of size. Extensive variables (mass, V, internal energy U) scale with size: each half of a box of gas has V/2 and U/2 but the same p and T.", "S13")
c("s9", "s", "V,U", "Mass, volume and internal energy halve when you cut a system in half. Such variables are ___?",
  ["extensive"], ["additive only", "conjugate", "specific"], "They extend with the amount of stuff.",
  "Extensive variables scale with the size of the system: mass, V, U. Dividing an extensive variable by mass gives an intensive ‘specific’ quantity.", "S13")
c("s10", "s", "f=0", "The relation f(p, V, T) = 0 between the coordinates of a system in equilibrium is its equation of ___?",
  ["state"], ["motion", "continuity", "change"], "pV = nRT is one.",
  "The equation of state. For an ideal gas, pV = nRT (R = 8.314 J mol⁻¹ K⁻¹), or pV = Nk_BT. Only two of p, V, T are independent.", "S14")
c("s11", "s", "99.8", "2.0 mol of ideal gas at 300 K occupy 0.050 m³. Find the pressure in kPa.",
  ["99.8", "100"], ["49.9", "12.5", "998"], "p = nRT/V.",
  "p = 2.0 × 8.314 × 300/0.050 = 9.98×10⁴ Pa = 99.8 kPa. Once V and T are fixed, p is fixed.", "S14", n=[99, 100.5], k="Ideal-gas pressure")
c("s12", "s", "U", "A quantity with a definite value in each equilibrium state, whatever the history, is a function of ___?",
  ["state"], ["path", "process", "time"], "It depends on where you are, not how you got there.",
  "A function of state: p, V, T and the internal energy U. Heat and work are not functions of state; they depend on the path.", "S14")
c("s13", "s", "Q", "Energy in transit from one body to another because of a temperature difference is ___?",
  ["heat"], ["work", "internal energy", "temperature"], "A body never ‘contains’ it.",
  "Heat. A body contains internal energy, not heat. Heat capacity C is the heat needed to raise a body by 1 K, Q = CΔT.", "S15")
c("s14", "s", "T", "The property that decides which way heat flows between two bodies in thermal contact is ___?",
  ["temperature"], ["heat", "pressure", "entropy"], "Heat flows from high to low of this.",
  "Temperature: heat flows from the higher to the lower temperature. Bodies at the same temperature exchange no net heat.", "S15")
c("s15", "s", "foam", "A wall that lets no heat pass, a perfect insulator, is ___?",
  ["adiabatic", "adiathermal"], ["diathermic", "rigid", "permeable"], "Thick foam.",
  "An adiabatic (adiathermal) wall. Two gases separated by one keep their own temperatures however long you wait; each can change only by work. A system enclosed by adiabatic walls is thermally isolated.", "S16")
c("s16", "s", "Cu", "A wall that lets heat pass freely, like a thin copper sheet, is ___?",
  ["diathermic", "diathermal"], ["adiabatic", "rigid", "semipermeable"], "‘Dia’ means through.",
  "A diathermic wall. Systems separated by one are in thermal contact: heat flows from the hotter to the colder until both reach the same temperature.", "S16")
c("s17", "s", "ΔT=0", "Two bodies in thermal contact with no net heat flow between them are in ___ equilibrium?",
  ["thermal"], ["mechanical", "chemical", "dynamic"], "Same temperature.",
  "Thermal equilibrium: same temperature, macroscopic observables no longer changing. The approach to it, as energy is shared out, is thermalization.", "S17")
c("s18", "s", "T+M+C", "Thermodynamic equilibrium needs thermal, mechanical and ___ equilibrium together?",
  ["chemical"], ["electrical", "radiative", "dynamic"], "No net reaction or transfer of material.",
  "Chemical equilibrium (no net reaction or particle transfer driven by chemical potential), with thermal (equal T) and mechanical (pressures balance) equilibrium. All three together give thermodynamic equilibrium.", "S17")
c("s19", "s", "→T_f", "The approach to thermal equilibrium, as energy is shared out between bodies, is called?",
  ["thermalization", "thermalisation"], ["equipartition", "conduction", "convection"], "The system becomes ‘thermal’.",
  "Thermalization: the hot body cools, the cold one warms, and both curves level off at one common temperature.", "S17")
c("s20", "s", "50°", "1 kg of water at 80 °C is mixed with 1 kg at 20 °C in an insulated pot. Final temperature in °C?",
  ["50"], ["60", "40", "100"], "Equal masses, same c.",
  "Heat lost = heat gained: T_f = (m₁c₁T₁ + m₂c₂T₂)/(m₁c₁ + m₂c₂) = (80 + 20)/2 = 50 °C.", "S17", n=[50, 50], k="Mixing temperature")
c("s21", "s", "A~C~B", "Two systems each in thermal equilibrium with a third are in equilibrium with each other. Which law?",
  ["zeroth", "zeroth law", "0th"], ["first", "second", "third"], "It was named after the others but is more basic.",
  "The zeroth law of thermodynamics. The third system can be a thermometer: if it reads the same in A and in B, then A and B are in equilibrium and exchange no net heat when put in contact.", "S18", d="zeroth")
c("s22", "s", "θ", "The zeroth law lets us define which quantity?",
  ["temperature"], ["heat", "entropy", "internal energy"], "What a thermometer reads.",
  "Temperature: all bodies in thermal equilibrium with each other share one value of it. This is why a thermometer can compare bodies that never touch.", "S18")

# ── Unit e: scales and ensembles (Thermodynamics T9–T13) ──
c("e1", "e", "V", "A gas thermometer that keeps the gas at fixed volume and reads its pressure is a constant-___ gas thermometer?",
  ["volume"], ["pressure", "temperature", "mass"], "The manometer is adjusted to keep this fixed.",
  "A constant-volume gas thermometer: from p = (Nk_B/V)T, p ∝ T, so T/T_tp = p/p_tp.", "S19")
c("e2", "e", "tp", "The temperature assigned to the triple point of water, in K?",
  ["273.16"], ["273.15", "373.15", "0"], "Ice, water and vapour coexist there.",
  "T_tp = 273.16 K exactly, by definition. (273.15 K is 0 °C, the ice point at 1 atm.)", "S19", n=[273.16, 273.16], k="Triple point")
c("e3", "e", "lim", "The ideal-gas scale uses T = 273.16 K × lim(p/p_tp). The limit is taken as p_tp tends to what?",
  ["0", "zero"], ["1", "100", "273.16"], "Use less and less gas.",
  "p_tp → 0. As less gas is used, real gases behave ideally and every gas gives the same reading, so the scale is independent of the gas.", "S19", n=[0, 0], k="Ideal-gas limit")
c("e4", "e", "373", "A gas thermometer reads 1.50×10⁴ Pa at the triple point and 2.05×10⁴ Pa in a bath. Bath temperature in K?",
  ["373.3", "373"], ["199.9", "273.16", "410"], "T = 273.16 × p/p_tp.",
  "T = 273.16 × 2.05/1.50 = 373.3 K on this gas’s scale. Taking p_tp → 0 turns it into the ideal-gas scale.", "S19", n=[372.8, 373.8], k="Gas thermometer reading")
c("e5", "e", "lake", "A body so large that it can give or take heat without a noticeable change in temperature is a ___?",
  ["reservoir", "heat reservoir", "heat bath", "bath"], ["calorimeter", "adiabat", "insulator"], "A lake or the atmosphere.",
  "A reservoir. From ΔT = Q/C, a huge heat capacity C gives a tiny ΔT. A 5 J/K nail cooling from 600 K warms a 10⁹ J/K pond by only 1.5×10⁻⁶ K.", "S20", d="reservoir")
c("e6", "e", "C≫", "A reservoir keeps its temperature because its heat capacity is very ___?",
  ["large", "big", "high"], ["small", "zero", "negative"], "ΔT = Q/C.",
  "Very large: ΔT = Q/C, so any ordinary Q makes ΔT negligible. That is why a lake, the atmosphere or a large water bath can serve as a reservoir.", "S20")
c("e7", "e", "Δp=0", "A change of state at constant pressure is a/an ___ process?",
  ["isobaric"], ["isochoric", "isothermal", "adiabatic"], "‘Baros’ means weight or pressure.",
  "An isobaric process: p stays constant (for example, a piston carrying a fixed weight). Isochoric keeps V constant; isothermal keeps T constant.", "S21")
c("e8", "e", "p", "The quantity that remains constant during an isobaric process is ___?",
  ["pressure", "p"], ["volume", "temperature", "heat"], "Read the Greek root.",
  "Pressure (the D 40049 Q.1 blank). For an ideal gas at constant p and n, V/T = nR/p is constant, so V₁/T₁ = V₂/T₂.", "S21", d="pressure")
c("e9", "e", "V/T", "Gas at constant pressure: 2.0 L at 300 K. Volume at 450 K, in L?",
  ["3.0", "3"], ["1.33", "4.5", "2.0"], "V₁/T₁ = V₂/T₂.",
  "V₂ = 2.0 × 450/300 = 3.0 L. Volume is proportional to absolute temperature at constant pressure.", "S21", n=[3, 3], k="Isobaric volume")
c("e10", "e", "—", "On a p–V diagram, an isobaric process is a straight line parallel to which axis?",
  ["V", "volume", "V axis"], ["p", "T", "diagonal"], "Pressure stays the same, so the height stays the same.",
  "The V axis: p is constant, so the line is horizontal on a p–V diagram (p up, V across).", "S21", d="V")
c("e11", "e", "↑↓↑", "A complete specification of every coin face, or every molecule’s position and momentum, is a micro___?",
  ["state", "microstate"], ["scope", "wave", "phase"], "Macro___ uses only a few measured quantities.",
  "A microstate. A macrostate uses only a few measured quantities, such as the number of heads or p and T. Many microstates belong to one macrostate.", "S22", d="state")
c("e12", "e", "Ω", "The number of microstates that belong to one macrostate is its ___?",
  ["multiplicity"], ["probability", "partition function", "entropy"], "Written Ω.",
  "The multiplicity Ω. For N coins with n heads, Ω(n) = N!/(n!(N − n)!). In equilibrium every microstate is equally likely, so the macrostate with the largest Ω is the most probable.", "S22")
c("e13", "e", "4C2", "Four coins are tossed. How many microstates give exactly two heads?",
  ["6", "six"], ["4", "2", "16"], "4!/(2!2!).",
  "Ω(2) = 4!/(2!·2!) = 6. The full list for 0 to 4 heads is 1, 4, 6, 4, 1, out of 2⁴ = 16 microstates.", "S22", n=[6, 6], k="Two heads of four")
c("e14", "e", "3/8", "Four coins: what is the probability of exactly two heads? (decimal)",
  ["0.375", "3/8"], ["0.5", "0.25", "0.0625"], "Multiplicity over total microstates.",
  "P = Ω(2)/2⁴ = 6/16 = 3/8 = 0.375. For 100 coins a 50–50 split has probability 0.080, while all heads has about 8×10⁻³¹.", "S22", n=[0.375, 0.375], d="0.375", k="Two-heads probability")
c("e15", "e", "copies", "A large collection of imaginary copies of a system, all with the same macroscopic constraints, is an ___?",
  ["ensemble"], ["reservoir", "macrostate", "phase space"], "French for ‘together’.",
  "An ensemble: copies in different microstates; averages over the ensemble give the measured values.", "S23")
c("e16", "e", "E V N", "Ensemble of isolated copies with E, V and N all fixed?",
  ["microcanonical"], ["canonical", "grand canonical", "isobaric"], "The smallest of the three names.",
  "The microcanonical ensemble: each copy is isolated, and every accessible microstate has equal probability.", "S23")
c("e17", "e", "T V N", "Copies with fixed N and V, each in contact with a heat reservoir at T, form the ___ ensemble?",
  ["canonical"], ["microcanonical", "grand canonical", "isothermal"], "Energy may flow; particles may not.",
  "The canonical ensemble: energy is exchanged with the reservoir, so a copy’s energy fluctuates while T is fixed. P_i ∝ e^{−E_i/k_BT}.", "S23")
c("e18", "e", "T V μ", "Copies that exchange both energy and particles, with T, V and μ fixed, form the ___ canonical ensemble?",
  ["grand"], ["micro", "semi", "open"], "The biggest of the three names.",
  "The grand canonical ensemble: energy and particles cross the boundary. Its probabilities go as e^{−(E_i − μN_i)/k_BT}.", "S23")
c("e19", "e", "e^−E", "In the canonical ensemble P_i ∝ e^{−E_i/k_BT}. This exponential is the Boltzmann ___?",
  ["factor"], ["constant", "limit", "law"], "Not k_B itself.",
  "The Boltzmann factor. It follows from counting reservoir microstates: ln Ω_R(E_t − E_i) ≈ ln Ω_R(E_t) − E_i/k_BT, so P_i ∝ e^{−E_i/k_BT}.", "S23")
c("e20", "e", "Z", "Z = Σ e^{−E_i/k_BT} normalizes the canonical probabilities. It is the ___ function?",
  ["partition"], ["wave", "state", "work"], "It turns Boltzmann factors into probabilities that add to one.",
  "The partition function: P_i = e^{−E_i/k_BT}/Z. For two states 0 and ε = k_BT ln 2, Z = 3/2, P₀ = 2/3, P₁ = 1/3 and ⟨E⟩ = ε/3.", "S23")
c("e21", "e", "μ", "The quantity that governs the flow of particles, as temperature governs the flow of heat, is the ___ potential?",
  ["chemical"], ["electric", "thermodynamic", "gravitational"], "Fixed in the grand canonical ensemble.",
  "The chemical potential μ. Particles move from higher to lower μ, just as heat moves from higher to lower T.", "S23")

# ── Unit n: binding energy (Nuclear U1–U4) ──
c("n1", "n", "Δm", "ZM_H + Nm_n − M(A, Z) is the mass ___?",
  ["defect"], ["excess", "number", "unit"], "The nucleus weighs less than its parts.",
  "The mass defect Δm. Use atomic masses with M_H = 1.007825 u so the electron masses cancel. Do not confuse it with M − A, which can be negative.", "S24, P5")
c("n2", "n", "B", "The energy released when a nucleus forms from its separate nucleons, equal to Δm c², is the ___ energy?",
  ["binding"], ["separation", "ionization", "activation"], "It holds the nucleus together.",
  "The binding energy B = Δm c², also the minimum energy needed to pull the nucleus apart into its nucleons. B (MeV) = Δm (u) × 931.5.", "S24")
c("n3", "n", "B›0", "When nucleons form a stable nucleus, binding energy is ___ (fill in).",
  ["released"], ["absorbed", "conserved", "destroyed"], "The nucleus ends up lighter.",
  "Released (C 60057 Q.9). The missing rest energy Δm c² leaves the system when the nucleus forms.", "S24")
c("n4", "n", "931.5", "1 u is equivalent to how many MeV?",
  ["931.5", "931"], ["938.3", "939.6", "0.511"], "Close to, but not, the proton rest energy.",
  "1 u = 931.5 MeV (from E = mc² with 1 u = 1.6605×10⁻²⁷ kg). 938.3 MeV is the proton and 939.6 MeV the neutron rest energy.", "S24, P5, P7", n=[931, 931.6], k="u to MeV")
c("n5", "n", "f", "(M − A)/A, with M in u, is the ___ fraction?",
  ["packing"], ["binding", "mass", "neutron"], "How tightly the nucleons are packed.",
  "The packing fraction f = (M − A)/A, often quoted ×10⁴. More negative f means a more stable nucleus. It is large and positive for light nuclei, has a flat minimum for 60 ‹ A ‹ 80, and rises again beyond A ≈ 180.", "S24")
c("n6", "n", "f=0", "On the carbon-12 scale, the packing fraction is zero for which nuclide?",
  ["C-12", "carbon-12", "12C", "carbon 12", "carbon"], ["O-16", "He-4", "Fe-56"], "It defines the atomic mass unit.",
  "Carbon-12, whose atomic mass is exactly 12 u by definition. The textbook’s zero near ¹⁶O belongs to the older oxygen mass scale.", "S24", d="C-12")
c("n7", "n", "²H", "The deuteron (atomic mass 2.014102 u). Find its binding energy in MeV.",
  ["2.22", "2.2"], ["1.11", "0.511", "931.5"], "1.007825 + 1.008665 − 2.014102, then × 931.5.",
  "Δm = 1.007825 + 1.008665 − 2.014102 = 0.002388 u, so B = 0.002388 × 931.5 = 2.22 MeV and B/A = 1.11 MeV.", "S24", n=[2.2, 2.24], k="Deuteron B")
c("n8", "n", "⁴He", "He-4 has atomic mass 4.002603 u. Find its mass defect in u.",
  ["0.030377", "0.0304", "0.030"], ["0.002603", "0.0076", "0.0151"], "2M_H + 2m_n − M.",
  "Δm = 2(1.007825) + 2(1.008665) − 4.002603 = 0.030377 u, so B = 28.30 MeV. 0.002603 u is M − A, which the textbook wrongly calls the mass defect.", "S24", n=[0.0302, 0.0305], k="He-4 mass defect")
c("n9", "n", "92", "Estimate the binding energy of ¹²C (atomic mass exactly 12 u) in MeV.",
  ["92.16", "92.2", "92"], ["7.68", "931.5", "28.3"], "6M_H + 6m_n − 12.",
  "Δm = 6(1.007825) + 6(1.008665) − 12 = 0.09894 u, so B = 0.09894 × 931.5 = 92.16 MeV.", "P5", n=[91.9, 92.3], k="C-12 binding energy")
c("n10", "n", "7.68", "Binding energy per nucleon of ¹²C, in MeV?",
  ["7.68", "7.7"], ["8.8", "92.16", "1.11"], "Divide B by A = 12.",
  "B/A = 92.16/12 = 7.68 MeV. Carbon-12 sits on one of the sharp peaks of the binding-energy curve.", "P5", n=[7.6, 7.75], k="C-12 B/A")
c("n11", "n", "R₀", "Nuclear radius R = R₀A^{1/3}. What value of R₀ in fm is used?",
  ["1.2"], ["0.53", "12", "2.3"], "A little more than one femtometre.",
  "R₀ ≈ 1.2 fm (1 fm = 10⁻¹⁵ m). For ⁴⁰Ca, R = 1.2 × 40^{1/3} = 4.10 fm.", "P5", n=[1.1, 1.4], k="R₀")
c("n12", "n", "ρ", "Nuclear density ρ = 3u/4πR₀³, in units of 10¹⁷ kg m⁻³?",
  ["2.3", "2.29"], ["1.2", "9.3", "0.5"], "u = 1.6605×10⁻²⁷ kg, R₀ = 1.2×10⁻¹⁵ m.",
  "ρ = 3 × 1.6605×10⁻²⁷/(4π × (1.2×10⁻¹⁵)³) = 2.3×10¹⁷ kg m⁻³. A cancels, so all nuclei have nearly the same density.", "P5", n=[2.2, 2.4], k="Nuclear density")
c("n13", "n", "³¹P", "³¹P (Z = 15, atomic mass 30.973763 u). Find B/A in MeV.",
  ["8.48", "8.5"], ["7.68", "262.9", "8.8"], "15M_H + 16m_n − M, × 931.5, ÷ 31.",
  "Δm = 15(1.007825) + 16(1.008665) − 30.973763 = 0.282252 u, B = 262.9 MeV, B/A = 8.48 MeV.", "P5", n=[8.45, 8.52], k="P-31 B/A")
c("n14", "n", "⁵⁶Fe", "The binding energy per nucleon has its broad maximum, about 8.8 MeV, near which mass number?",
  ["56", "60"], ["238", "4", "120"], "The iron region.",
  "Near A ≈ 50–60 (iron-56 region): about 8.8 MeV. The average from A = 50 to 140 is about 8.5 MeV; beyond 140 it falls slowly to 7.6 MeV at A = 238.", "P6", n=[50, 62], k="Curve maximum")
c("n15", "n", "²³⁸U", "Binding energy per nucleon at A = 238, in MeV?",
  ["7.6"], ["8.8", "1.1", "5.5"], "A little lower than the iron peak.",
  "About 7.6 MeV. The curve falls beyond A ≈ 140 because the long-range proton–proton repulsion grows faster than the short-range nuclear attraction.", "P6", n=[7.5, 7.7], k="Heavy-end B/A")
c("n16", "n", "peaks", "Sharp peaks on the binding-energy curve occur at ⁴He, ¹²C and which other light nucleus?",
  ["O-16", "16O", "oxygen-16", "oxygen 16", "oxygen"], ["Li-7", "N-14", "Fe-56"], "Mass number 16.",
  "Oxygen-16. ⁴He, ¹²C and ¹⁶O are more stable than their neighbours. For light nuclei (A ‹ 12) B/A is small and rises quickly.", "P6", d="O-16")
c("n17", "n", "B/A", "Nuclear stability is compared using binding energy per ___?",
  ["nucleon"], ["proton", "nucleus", "mole"], "Divide by A.",
  "Per nucleon (B/A). Total B grows with the number of nucleons, so it is not a fair test; a larger B/A means more energy per particle to take the nucleus apart.", "P6")
c("n18", "n", "²³⁵U→", "A heavy nucleus splits into two middle-sized nuclei with larger B/A, releasing energy. This is?",
  ["fission"], ["fusion", "decay", "spallation"], "Splitting.",
  "Fission. Energy released = B_final − B_initial. Moving towards the iron peak from either side releases energy.", "P6")
c("n19", "n", "H+H", "Two light nuclei join into a heavier one with larger B/A, releasing energy. This is?",
  ["fusion"], ["fission", "capture", "decay"], "Joining.",
  "Fusion. Two deuterons (B/A 1.11 MeV) into ⁴He (B/A 7.07 MeV) release 4(7.07 − 1.11) = 23.8 MeV.", "P6")
c("n20", "n", "216", "A = 240 (B/A = 7.6 MeV) splits into two A = 120 nuclei (B/A = 8.5 MeV). Energy released in MeV?",
  ["216"], ["0.9", "108", "1824"], "240 × (8.5 − 7.6).",
  "Released = 240 × 8.5 − 240 × 7.6 = 2040 − 1824 = 216 MeV. The fragments have the larger B/A, so they are more stable.", "P6", n=[215, 217], k="Fission energy")
c("n21", "n", "Sₙ", "The minimum energy needed to remove the last neutron from a nucleus is the neutron ___ energy?",
  ["separation"], ["ionization", "pairing", "excitation"], "It separates one neutron from the rest.",
  "The neutron separation energy S_n = [M(A − 1, Z) + m_n − M(A, Z)]c² = B(A, Z) − B(A − 1, Z). It belongs to the last neutron, not the average B/A. S_p uses M_H and the nucleus Z − 1.", "P7")
c("n22", "n", "⁷Li", "⁷Li = 7.016004 u, ⁶Li = 6.015125 u, n = 1.008665 u. Binding energy of the last neutron in ⁷Li, in MeV?",
  ["7.25", "7.253"], ["5.61", "0.0078", "39.2"], "6.015125 + 1.008665 − 7.016004, then × 931.5.",
  "Δm = 6.015125 + 1.008665 − 7.016004 = 0.007786 u = 7.253 MeV = 7.253 × 1.602×10⁻¹³ = 1.162×10⁻¹² J.", "P7", n=[7.2, 7.3], k="Li-7 S_n")

# ── Theory: the Day 2 and Day 3 readings as HTML (make_theory_html.py, from readings.md, the
#    textbooks' source); MathJax typesets the math in the game. Figures are in fig/.
THEORY = {"w": ["d2r1"], "b": ["d2r2"], "x": ["d3r1", "d3r2"], "m": ["d2r3", "d2r4"],
          "f": ["d3r3", "d3r4"], "s": ["d2r5", "d2r6"], "e": ["d3r5", "d3r6"],
          "n": ["d2r7", "d2r8", "d3r7", "d3r8"]}
RD = {r["id"]: r for r in json.load(open(os.path.join(HERE, "theory_html.json"), encoding="utf-8"))}
for u in units:
    u["theory"] = [{"t": RD[i]["t"], "sub": RD[i]["day"], "html": RD[i]["html"]} for i in THEORY[u["k"]]]

# ── Step-by-step derivations (also used by "Put in order"). Lines follow the readings.
D = []
def S(p, a, o=None, h=None, w=None):
    s = {"p": p, "a": a}
    if o: s["o"] = o
    if h: s["h"] = h
    if w: s["w"] = w
    return s
def der(id, u, t, goal, *steps):
    D.append({"id": id, "u": u, "t": t, "goal": goal, "steps": list(steps)})

der("dw1", "w", "Why ψ′ is continuous at a finite step",
    "Show that ψ and dψ/dx are both continuous at a finite potential step.",
    S("Rearrange the Schrödinger equation for ψ″.", "ψ″ = (2m/ħ²)(V − E)ψ",
      ["ψ″ = (2m/ħ²)(E + V)ψ", "ψ″ = −(ħ²/2m)(V − E)ψ"], "Move Vψ and Eψ to one side, then multiply by −2m/ħ²."),
    S("Integrate across a thin slice from −ε to +ε.", "ψ′(+ε) − ψ′(−ε) = (2m/ħ²) ∫ (V − E)ψ dx over −ε to +ε",
      ["ψ(+ε) − ψ(−ε) = (2m/ħ²) ∫ (V − E)ψ dx over −ε to +ε", "ψ′(+ε) + ψ′(−ε) = (2m/ħ²) ∫ (V − E)ψ dx over −ε to +ε"],
      "Integrating ψ″ once gives ψ′."),
    S("At a finite step, V and ψ stay finite. Let ε → 0.", "The integrand is finite and the width 2ε → 0, so the integral → 0",
      ["The integrand jumps by V₀, so the integral → V₀", "The integral → ∞, because V jumps"],
      "A finite height times a vanishing width.", "This is why a finite step and an infinite wall behave differently."),
    S("Conclude.", "ψ′ is continuous; a finite slope means ψ is continuous too; only ψ″ jumps",
      ["ψ is continuous but ψ′ jumps by (2m/ħ²)V₀", "ψ, ψ′ and ψ″ are all continuous"],
      "Which derivative contains V directly?", "Matching: ψ₁(0) = ψ₂(0) and ψ₁′(0) = ψ₂′(0)."))

der("dw2", "w", "Reflection and transmission at a step (E > V₀)",
    "Show that R = ((k₁ − k₂)/(k₁ + k₂))² and T = 4k₁k₂/(k₁ + k₂)², and that R + T = 1.",
    S("Write the waves, with incident amplitude 1 and nothing coming from the right.", "ψ₁ = e^(ik₁x) + r e^(−ik₁x);  ψ₂ = t e^(ik₂x)",
      ["ψ₁ = e^(ik₁x);  ψ₂ = t e^(ik₂x) + r e^(−ik₂x)", "ψ₁ = e^(ik₁x) + r e^(−ik₁x);  ψ₂ = t e^(−k₂x)"],
      "Reflection belongs on the left; above the step the wave still travels.",
      "k₁ = √(2mE)/ħ and k₂ = √(2m(E − V₀))/ħ."),
    S("Match ψ at x = 0.", "1 + r = t", ["1 − r = t", "1 + r = (k₂/k₁)t"], "Put x = 0 in both; every exponential becomes 1."),
    S("Match ψ′ at x = 0.", "k₁(1 − r) = k₂t", ["k₁(1 + r) = k₂t", "k₂(1 − r) = k₁t"],
      "The reflected wave carries −ik₁, so its sign flips."),
    S("Put t = 1 + r into the second condition and solve.", "r = (k₁ − k₂)/(k₁ + k₂),  t = 2k₁/(k₁ + k₂)",
      ["r = (k₁ + k₂)/(k₁ − k₂),  t = 2k₂/(k₁ − k₂)", "r = (k₂ − k₁)/(k₁ + k₂),  t = 2k₂/(k₁ + k₂)"],
      "k₁ − k₁r = k₂ + k₂r."),
    S("Compare probability currents j = ħk|amplitude|²/m with the incident one.", "R = |r|² = ((k₁ − k₂)/(k₁ + k₂))²,  T = (k₂/k₁)|t|² = 4k₁k₂/(k₁ + k₂)²",
      ["R = |r|²,  T = |t|² = 4k₁²/(k₁ + k₂)²", "R = (k₁/k₂)|r|²,  T = |t|²"],
      "The transmitted wave moves with k₂, not k₁.", "We compare currents, not just |t|², because k₂ ≠ k₁."),
    S("Check.", "R + T = [(k₁ − k₂)² + 4k₁k₂]/(k₁ + k₂)² = 1",
      ["R + T = 2k₁/(k₁ + k₂), which is less than 1", "R + T = (k₁ − k₂)²/(k₁ + k₂)², which is less than 1"],
      "Expand (k₁ − k₂)² + 4k₁k₂.", "No probability is lost. Even with E > V₀, some of the wave reflects."))

der("dw3", "w", "Tunnelling through a thick barrier",
    "Show that for E < V₀ and κd ≫ 1, T ≈ (16E(V₀ − E)/V₀²) e^(−2κd).",
    S("Inside the barrier E < V₀. What does the equation become?", "ψ″ = +κ²ψ,  κ = √(2m(V₀ − E))/ħ",
      ["ψ″ = −κ²ψ,  κ = √(2m(V₀ − E))/ħ", "ψ″ = +κ²ψ,  κ = √(2mE)/ħ"], "E − V₀ is negative, so the sign flips."),
    S("So the wave in region II is", "ψ_II = A e^(κx) + B e^(−κx): rising and falling exponentials",
      ["ψ_II = A sin κx + B cos κx: a standing wave", "ψ_II = t e^(iκx): a travelling wave"],
      "Which functions have a second derivative equal to +κ² times themselves?"),
    S("Match ψ and ψ′ at x = 0 and at x = d, then solve. The exact result is", "T = [1 + V₀² sinh²(κd)/(4E(V₀ − E))]⁻¹",
      ["T = [1 + V₀² sin²(κd)/(4E(E − V₀))]⁻¹", "T = 4E(V₀ − E) sinh²(κd)/V₀²"],
      "Hyperbolic functions appear because the waves decay.", "Regions I and III have the same k, so T = |t|²."),
    S("For a thick barrier κd ≫ 1. Approximate.", "sinh κd ≈ e^(κd)/2, and the 1 in the bracket is negligible",
      ["sinh κd ≈ κd, and the bracket is about 1", "sinh κd ≈ e^(−κd)/2, so T is about 1"], "For large x, sinh x = (eˣ − e⁻ˣ)/2."),
    S("Result.", "T ≈ (16E(V₀ − E)/V₀²) e^(−2κd)",
      ["T ≈ (16E(V₀ − E)/V₀²) e^(−κd)", "T ≈ (4E(V₀ − E)/V₀²) e^(+2κd)"],
      "Invert V₀² e^(2κd)/(16E(V₀ − E)).", "e^(−2κd) is the square of the amplitude e^(−κd) that leaks across width d. This drives the STM."))

der("db1", "b", "Energy levels of a 1D infinite well",
    "For a particle in a box of width L, show Eₙ = n²h²/8mL² and ψₙ = √(2/L) sin(nπx/L).",
    S("Inside the well V = 0. Write the equation.", "ψ″ = −k²ψ,  k = √(2mE)/ħ",
      ["ψ″ = +k²ψ,  k = √(2mE)/ħ", "ψ″ = −k²ψ,  k = 2mE/ħ²"], "E is positive inside, so the solutions oscillate."),
    S("General solution.", "ψ = A sin kx + B cos kx", ["ψ = A e^(kx) + B e^(−kx)", "ψ = A sin kx cos kx"],
      "Two functions whose second derivative is −k² times themselves."),
    S("Apply ψ(0) = 0.", "B = 0", ["A = 0", "A = B"], "sin 0 = 0 and cos 0 = 1."),
    S("Apply ψ(L) = 0, with A ≠ 0.", "sin kL = 0, so kL = nπ with n = 1, 2, 3, …",
      ["cos kL = 0, so kL = (n + ½)π", "sin kL = 0, so kL = nπ with n = 0, 1, 2, …"],
      "n = 0 makes ψ zero everywhere.", "Negative n only flips the sign of ψ: the same state."),
    S("Put k = nπ/L into E = ħ²k²/2m.", "Eₙ = n²π²ħ²/2mL² = n²h²/8mL²",
      ["Eₙ = n²h²/2mL²", "Eₙ = nπħ/2mL = nh/4mL"], "π²ħ² = h²/4."),
    S("Normalize: the integral of A² sin²(nπx/L) from 0 to L is 1.", "A²(L/2) = 1, so A = √(2/L)",
      ["A²L = 1, so A = 1/√L", "A²(2L) = 1, so A = 1/√(2L)"],
      "sin² averages to ½ over whole humps.", "Halve L and every level rises four times."))

der("db2", "b", "Particle in a 3D box: the nanodot",
    "Show that a cube of side L has E = (h²/8mL²)(nₓ² + n_y² + n_z²).",
    S("Inside, V = 0. Try a product.", "ψ = X(x) Y(y) Z(z)", ["ψ = X(x) + Y(y) + Z(z)", "ψ = X(x) Y(y), with no z"],
      "Separation of variables."),
    S("Substitute and divide by XYZ.", "−(ħ²/2m)(X″/X + Y″/Y + Z″/Z) = E",
      ["−(ħ²/2m)(X″Y″Z″)/(XYZ) = E", "−(ħ²/2m)(X″ + Y″ + Z″) = E"], "The Laplacian acts on one factor at a time."),
    S("Each term depends on one variable only, yet the sum is constant. So", "each term is a constant: E = Eₓ + E_y + E_z",
      ["each term is zero, so E = 0", "the three terms are equal, so E = 3Eₓ"],
      "Change x alone: only the first term could change."),
    S("Each equation is the 1D well again, so", "Eₓ = nₓ²h²/8mL², and the same for y and z",
      ["Eₓ = nₓh/8mL, and the same for y and z", "Eₓ = nₓ²h²/8mL³, and the same for y and z"], "Reuse Eₙ = n²h²/8mL²."),
    S("Add them.", "E = (h²/8mL²)(nₓ² + n_y² + n_z²), each n = 1, 2, 3, …",
      ["E = (h²/8mL²)(nₓ + n_y + n_z)²", "E = (h²/8mL²)(nₓ² + n_y² + n_z²), each n = 0, 1, 2, …"],
      "Each n is a 1D box number.", "All energies are discrete, and levels such as (1,1,2), (1,2,1), (2,1,1) are degenerate."))

der("db3", "b", "An electron in a nanosheet",
    "For a sheet of thickness t confined in z, show E = n_z²h²/8mt² + ħ²(kₓ² + k_y²)/2m.",
    S("Separate with ψ = XYZ. The confined direction z (width t) gives", "E_z = n_z²h²/8mt², n_z = 1, 2, 3, …",
      ["E_z = ħ²k_z²/2m for any k_z", "E_z = n_z²h²/8mt², n_z = 0, 1, 2, …"], "z has walls: it is the infinite well."),
    S("The free direction x has no walls. Its solution is", "X = e^(ikₓx), with Eₓ = ħ²kₓ²/2m",
      ["X = sin(nπx/t), with Eₓ = n²h²/8mt²", "X = e^(−kₓx), with Eₓ = −ħ²kₓ²/2m"], "A free particle is a travelling wave."),
    S("kₓ and k_y can take", "any value, since no boundary restricts them", ["only the values nπ/t", "only the value zero"],
      "What fixed k in the box?"),
    S("Add the three energies.", "E = n_z²h²/8mt² + ħ²(kₓ² + k_y²)/2m",
      ["E = (h²/8mt²)(nₓ² + n_y² + n_z²)", "E = ħ²(kₓ² + k_y² + k_z²)/2m"], "One discrete term, two continuous ones."),
    S("What does this mean?", "Each n_z starts a sub-band of closely spaced energies",
      ["Every energy is discrete, as in an atom", "The energies form one band with no gaps"],
      "Discrete in one direction, continuous in two.", "A wire confines two directions; a dot confines all three."))

der("dx1", "x", "Exciton Bohr radius and binding energy",
    "Starting from hydrogen, show a_B* = ε_r(m₀/μ*)a₀ and E_R* = (μ*/m₀)(13.6 eV)/ε_r².",
    S("Start from hydrogen.", "a₀ = 4πε₀ħ²/m₀e² = 0.0529 nm,  E_R = 13.6 eV",
      ["a₀ = m₀e²/4πε₀ħ² = 0.0529 nm,  E_R = 13.6 eV", "a₀ = 4πε₀ħ²/m₀e² = 0.529 nm,  E_R = 1.36 eV"], "The Bohr radius is about half an ångström."),
    S("In a crystal the charges are screened. Replace", "ε₀ by ε_rε₀", ["ε₀ by ε₀/ε_r", "e by ε_r e"],
      "The dielectric weakens the Coulomb force."),
    S("Two bodies with effective masses move. Replace m₀ by", "the reduced mass μ* = mₑ*mₕ*/(mₑ* + mₕ*)",
      ["the total mass mₑ* + mₕ*", "the electron's effective mass mₑ* alone"], "As for the electron–proton pair in hydrogen."),
    S("So the exciton Bohr radius is", "a_B* = 4πε_rε₀ħ²/μ*e² = ε_r(m₀/μ*)a₀",
      ["a_B* = (μ*/m₀)a₀/ε_r", "a_B* = ε_r²(m₀/μ*)a₀"], "a₀ has ε₀ on top and m₀ below."),
    S("And the binding energy is", "E_R* = (μ*/m₀)(13.6 eV)/ε_r²",
      ["E_R* = (m₀/μ*)(13.6 eV)ε_r", "E_R* = (μ*/m₀)(13.6 eV)/ε_r"], "E_R has (4πε₀)² below.",
      "Large ε_r and small μ* make the exciton large and weakly bound: a Mott–Wannier exciton."))

der("dx2", "x", "The confinement term h²/8μ*r²",
    "Show where the first term of ΔE = h²/8μ*r² − 1.8e²/4πε₀ε_r r − 0.248E_R* comes from.",
    S("The lowest state in a sphere of radius r behaves like a 1D well of width r. So", "k = π/r", ["k = 2π/r", "k = π/2r"],
      "One half-wavelength fits across the width."),
    S("Electron energy.", "Eₑ = ħ²π²/2mₑ*r² = h²/8mₑ*r²", ["Eₑ = ħ²π²/mₑ*r² = h²/4mₑ*r²", "Eₑ = h²/8mₑ*r"],
      "E = ħ²k²/2m, with π²ħ² = h²/4."),
    S("The hole gives the same with mₕ*. Add them.", "Eₑ + Eₕ = (h²/8r²)(1/mₑ* + 1/mₕ*)",
      ["Eₑ + Eₕ = (h²/8r²)(mₑ* + mₕ*)", "Eₑ + Eₕ = h²/(8r²(mₑ* + mₕ*))"], "Factor out h²/8r²."),
    S("Use the reduced mass.", "Eₑ + Eₕ = h²/8μ*r², which grows as 1/r²",
      ["Eₑ + Eₕ = h²/8μ*r, which grows as 1/r", "Eₑ + Eₕ = μ*h²/8r²"], "1/μ* = 1/mₑ* + 1/mₕ*."),
    S("Add the Coulomb and correlation terms. The gap rises by", "ΔE = h²/8μ*r² − 1.8e²/4πε₀ε_r r − 0.248E_R*",
      ["ΔE = h²/8μ*r² + 1.8e²/4πε₀ε_r r + 0.248E_R*", "ΔE = −h²/8μ*r² + 1.8e²/4πε₀ε_r r"],
      "Attraction lowers the energy.", "The 1/r² term wins for small r, so the gap widens and the absorption edge blue-shifts."))

der("dx3", "x", "When does a size confine an electron?",
    "Show that confinement matters below L_c = √(3h²/8mk_BT), about 6.6 nm for an electron at 300 K.",
    S("Gap between the two lowest levels of a well of width L.", "E₂ − E₁ = (4 − 1)h²/8mL² = 3h²/8mL²",
      ["E₂ − E₁ = (2 − 1)h²/8mL² = h²/8mL²", "E₂ − E₁ = 5h²/8mL²"], "Eₙ goes as n²."),
    S("Confinement shows when this gap reaches the thermal energy. Set", "3h²/8mL_c² = k_BT",
      ["3h²/8mL_c² = ½k_BT", "h²/8mL_c² = 3k_BT"], "Compare the level gap with k_BT."),
    S("Solve for L_c.", "L_c = √(3h²/8mk_BT)", ["L_c = 3h²/8mk_BT", "L_c = √(8mk_BT/3h²)"], "L_c² is on the bottom."),
    S("For a free electron at 300 K this gives", "L_c ≈ 6.6 nm: smaller sizes confine",
      ["L_c ≈ 66 nm: smaller sizes confine", "L_c ≈ 0.066 nm: only nuclei confine"], "Nanometres, not micrometres.",
      "Below L_c in one direction you have a well, in two a wire, in three a dot."))

der("dm1", "m", "Total gain of a cascade",
    "Show that three stages of gain G₁, G₂, G₃ give a total gain G = G₁G₂G₃.",
    S("The first stage turns V_S into", "G₁V_S", ["G₁ + V_S", "V_S/G₁"], "Gain is output over input."),
    S("After the second and third stages the output is", "G₁G₂G₃V_S", ["(G₁ + G₂ + G₃)V_S", "G₃V_S"],
      "Each stage multiplies what it receives."),
    S("Total gain", "G = G₁G₂G₃V_S/V_S = G₁ × G₂ × G₃", ["G = G₁ + G₂ + G₃", "G = (G₁G₂G₃)^(1/3)"], "Divide output by input."),
    S("In a real amplifier", "loading by the next stage makes the gain somewhat smaller than G₁G₂G₃",
      ["loading makes the gain larger than G₁G₂G₃", "the gain is always exactly G₁G₂G₃"],
      "The next stage's input resistance loads the one before.",
      "This assumes zero source resistance and no load on the last stage."))

der("dm2", "m", "Voltage gain in decibels",
    "Show that across equal resistances the dB gain is 20 log₁₀(V_out/V_in), and that stage dB gains add.",
    S("Start from the power gain in decibels.", "G_dB = 10 log₁₀(P_out/P_in)",
      ["G_dB = 20 log₁₀(P_out/P_in)", "G_dB = log₁₀(P_out/P_in)"], "A decibel is one tenth of a bel."),
    S("Let both powers develop in equal resistances R.", "P_in = V_in²/R,  P_out = V_out²/R",
      ["P_in = V_in R,  P_out = V_out R", "P_in = V_in/R,  P_out = V_out/R"], "P = V²/R."),
    S("Substitute; R cancels.", "G_dB = 10 log₁₀(V_out/V_in)²", ["G_dB = 10 log₁₀(V_out/V_in)", "G_dB = 10 log₁₀(V_out²/V_in²)/R²"],
      "The ratio keeps the squares."),
    S("Bring the square out of the log.", "G_dB = 20 log₁₀(V_out/V_in)", ["G_dB = 5 log₁₀(V_out/V_in)", "G_dB = 100 log₁₀(V_out/V_in)"],
      "log x² = 2 log x.", "With P = I²R the same steps give 20 log₁₀(I_out/I_in)."),
    S("For a cascade, the log of a product is", "a sum: the overall dB gain is the sum of the stage dB gains",
      ["a product of the stage dB gains", "the largest stage dB gain"], "log(ab) = log a + log b."))

der("dm3", "m", "What a 1 dB change means",
    "Find the change in power, and in voltage or current, that one decibel represents.",
    S("For power, set 10 log₁₀(P₂/P₁) = 1.", "P₂/P₁ = 10^0.1 = 1.259: about a 26% change",
      ["P₂/P₁ = 10^0.05 = 1.122: about a 12% change", "P₂/P₁ = 10¹ = 10: a tenfold change"], "Divide by 10, then undo the log."),
    S("For voltage, set 20 log₁₀(V₂/V₁) = 1.", "V₂/V₁ = 10^0.05 = 1.122: about a 12% change",
      ["V₂/V₁ = 10^0.1 = 1.259: about a 26% change", "V₂/V₁ = 10^0.2 = 1.585: about a 58% change"], "Divide by 20 this time."),
    S("Check that the two agree.", "1.122² = 1.259, because power goes as voltage squared",
      ["1.122 × 2 = 2.24, because power doubles", "1.259² = 1.585, because voltage goes as power squared"], "P ∝ V²."),
    S("So a PYQ that asks \"1 dB corresponds to ___ change in power level\" wants", "26%", ["50%", "35%"],
      "Use the power result.", "And 12% for voltage or current."))

der("df1", "f", "Why the cut-off is the 3 dB, half-power point",
    "Show that a gain of 70.7% of maximum is 3 dB down and corresponds to half the power.",
    S("At a cut-off frequency the voltage gain is", "A_v = A_max/√2 = 0.707 A_max",
      ["A_v = A_max/2 = 0.5 A_max", "A_v = 0.9 A_max"], "This defines f₁ and f₂."),
    S("Fall in decibels.", "20 log₁₀(A_max/0.707A_max) = 20 log₁₀√2 = 3.01 dB",
      ["10 log₁₀√2 = 1.5 dB", "20 log₁₀2 = 6.02 dB"], "Voltage ratios use 20 log."),
    S("Power goes as A_v², so the output power at the cut-off is", "(0.707)² = 0.5 of its maximum: the half-power point",
      ["0.707 of its maximum", "0.25 of its maximum"], "Square the voltage ratio."),
    S("Bandwidth.", "BW = f₂ − f₁, the range where the gain is at least 0.707 A_max",
      ["BW = f₂ + f₁", "BW = f₂/f₁"], "A range of frequencies.", "Gain 200 falling to 141.4 at 30 Hz and 18 kHz: BW = 17 970 Hz."))

der("df2", "f", "How the RC-coupled amplifier works",
    "Explain how a two-stage RC-coupled amplifier amplifies, and why its output is in phase with its input.",
    S("On the positive half-cycle at the first base, the base current", "rises, so the collector current rises, about β times more",
      ["falls, so the collector current falls", "rises, but the collector current stays fixed"], "The base–emitter voltage rises."),
    S("The drop across R_C rises, so the collector voltage", "falls: a larger, inverted copy of the input",
      ["rises: a larger copy in phase", "stays at V_CC"], "V_C = V_CC − I_C R_C."),
    S("The signal reaches the second base through", "the coupling capacitor C_C, which passes a.c. and blocks d.c.",
      ["the emitter resistor R_E", "the bypass capacitor C_E"], "It joins one stage to the next."),
    S("The second stage inverts again, so the final output is", "in phase with the input",
      ["inverted with respect to the input", "90° out of phase with the input"], "Two inversions.",
      "An even number of CE stages gives no inversion; an odd number inverts."),
    S("Loading: the first stage works into", "R_C ∥ R_in, so its loaded gain is smaller",
      ["R_C + R_in, so its gain is larger", "R_C alone, so loading has no effect"],
      "R_in of the next stage is in parallel with R_C.", "The total gain is the product of the loaded gains."),
    S("At low frequencies the gain falls because", "C_C and C_E have high reactance",
      ["the junction capacitance has low reactance", "β rises"], "X_C = 1/2πfC grows as f falls.",
      "At high frequencies the junction capacitance lowers β and the gain falls again."))

der("ds1", "s", "Final temperature by heat balance",
    "Two bodies at T₁ > T₂ touch in isolation. Show T_f = (m₁c₁T₁ + m₂c₂T₂)/(m₁c₁ + m₂c₂).",
    S("Heat exchanged by a mass m whose temperature changes by ΔT.", "Q = mcΔT", ["Q = mc/ΔT", "Q = mΔT/c"],
      "c is the heat per kg per kelvin."),
    S("In an isolated pair,", "heat lost by the hot body = heat gained by the cold body",
      ["heat lost by the hot body = twice the heat gained by the cold body", "both bodies lose heat to the surroundings"],
      "Isolated: nothing leaves the pair."),
    S("Write it out.", "m₁c₁(T₁ − T_f) = m₂c₂(T_f − T₂)", ["m₁c₁(T_f − T₁) = m₂c₂(T_f − T₂)", "m₁c₁T₁ = m₂c₂T₂"],
      "Keep both sides positive."),
    S("Solve for T_f.", "T_f = (m₁c₁T₁ + m₂c₂T₂)/(m₁c₁ + m₂c₂)",
      ["T_f = (T₁ + T₂)/2, whatever the masses", "T_f = (m₁c₁T₁ − m₂c₂T₂)/(m₁c₁ − m₂c₂)"],
      "Collect the T_f terms.", "A weighted mean: the body with more heat capacity pulls T_f towards itself."))

der("de1", "e", "Charles's law from the equation of state",
    "Show that at constant pressure V₁/T₁ = V₂/T₂ for a fixed amount of ideal gas.",
    S("Equation of state of an ideal gas.", "pV = nRT", ["p/V = nRT", "pV = nR/T"], "Also written pV = Nk_BT."),
    S("At constant p, with n fixed,", "V/T = nR/p, which is constant", ["VT = nR/p, which is constant", "V = nR/p, whatever T is"],
      "Divide both sides by pT."),
    S("So between two states", "V₁/T₁ = V₂/T₂", ["V₁T₁ = V₂T₂", "V₁/T₂ = V₂/T₁"], "Same constant in both states.",
      "T must be in kelvin. Heating a gas at fixed p from 300 K to 600 K doubles V."))

der("de2", "e", "Why the Boltzmann factor appears",
    "A system is in contact with a large reservoir at T. Show that P_i ∝ e^(−E_i/k_BT).",
    S("System plus reservoir are isolated with total energy E_t. With the system in microstate i, the reservoir has", "E_t − E_i",
      ["E_t + E_i", "E_i"], "Energy is conserved."),
    S("All microstates of the whole are equally likely, so", "P_i ∝ Ω_R(E_t − E_i)", ["P_i ∝ Ω_R(E_i)", "P_i is the same for every i"],
      "Count the reservoir's microstates."),
    S("Expand ln Ω_R about E_t, using 1/k_BT = ∂ln Ω_R/∂E.", "ln Ω_R(E_t − E_i) ≈ ln Ω_R(E_t) − E_i/k_BT",
      ["ln Ω_R(E_t − E_i) ≈ ln Ω_R(E_t) + E_i/k_BT", "ln Ω_R(E_t − E_i) ≈ ln Ω_R(E_t) − E_i k_BT"],
      "Taking energy from the reservoir lowers its Ω.", "The reservoir is large, so E_i ≪ E_t."),
    S("Take the exponential.", "P_i ∝ e^(−E_i/k_BT)", ["P_i ∝ e^(+E_i/k_BT)", "P_i ∝ E_i/k_BT"], "e^(ln Ω) = Ω."),
    S("Normalize.", "P_i = e^(−E_i/k_BT)/Z,  Z = Σ e^(−E_i/k_BT)", ["P_i = Z e^(−E_i/k_BT)", "P_i = e^(−E_i/k_BT)/N"],
      "The probabilities must add to 1.", "This is the canonical ensemble. Higher-energy states are less likely."))

der("dn1", "n", "Binding energy from atomic masses",
    "Show B = [Z M_H + N mₙ − M(A, Z)] × 931.5 MeV, and say why it equals the energy to pull the nucleus apart.",
    S("Mass of the separate parts, using atomic masses.", "Z M_H + N mₙ", ["Z mₙ + N M_H", "A mₙ"],
      "Hydrogen atoms bring the electrons along."),
    S("Mass defect.", "Δm = Z M_H + N mₙ − M(A, Z)", ["Δm = M(A, Z) − Z M_H − N mₙ", "Δm = M(A, Z) − A"],
      "The parts weigh more than the whole."),
    S("Binding energy.", "B = Δm c², and B (MeV) = Δm (u) × 931.5",
      ["B = Δm c, and B (MeV) = Δm (u) × 931.5", "B = Δm c², and B (MeV) = Δm (u) × 9.315"], "1 u = 931.5 MeV."),
    S("Why B is the energy needed to separate the nucleons.", "Energy is conserved: separating them must supply exactly the missing rest energy Δm c²",
      ["The electrons carry the missing mass away", "The strong force has infinite range"], "Where did the mass go?"),
    S("To compare nuclei, divide by A.", "B/A, the binding energy per nucleon: about 8.8 MeV near ⁵⁶Fe",
      ["B × A, about 8.8 MeV near ⁵⁶Fe", "B/Z, about 8.8 MeV near ⁵⁶Fe"], "Per nucleon.",
      "¹²C: B = 92.16 MeV, B/A = 7.68 MeV."))

der("dn2", "n", "Nuclear density is the same for all nuclei",
    "Using R = R₀A^(1/3), show that ρ = 3u/4πR₀³ ≈ 2.3 × 10¹⁷ kg m⁻³ for every nucleus.",
    S("Nuclear radius.", "R = R₀A^(1/3), R₀ ≈ 1.2 fm", ["R = R₀A, R₀ ≈ 1.2 fm", "R = R₀A^(1/2), R₀ ≈ 1.2 fm"], "Volume grows as A."),
    S("Volume.", "V = (4/3)πR₀³A", ["V = (4/3)πR₀³A^(1/3)", "V = 4πR₀²A^(2/3)"], "Cube the radius."),
    S("Mass, taking each nucleon as about 1 u.", "M ≈ Au", ["M ≈ Zu", "M ≈ A²u"], "Count nucleons."),
    S("Density.", "ρ = Au/((4/3)πR₀³A) = 3u/4πR₀³: A cancels",
      ["ρ = 3uA/4πR₀³, which grows with A", "ρ = 3u/4πR₀³A, which falls with A"], "A is on top and bottom."),
    S("With u = 1.6605 × 10⁻²⁷ kg and R₀ = 1.2 × 10⁻¹⁵ m,", "ρ ≈ 2.3 × 10¹⁷ kg m⁻³",
      ["ρ ≈ 2.3 × 10³ kg m⁻³", "ρ ≈ 2.3 × 10⁻¹⁷ kg m⁻³"], "Divide by 7.24 × 10⁻⁴⁵ m³.",
      "About 10¹⁴ times the density of water."))

der("dn3", "n", "Separation energies from binding energies",
    "Show Sₙ = B(A, Z) − B(A − 1, Z) and Sₚ = B(A, Z) − B(A − 1, Z − 1).",
    S("Remove a neutron. Start with M(A, Z); end with", "M(A − 1, Z) + mₙ", ["M(A − 1, Z − 1) + mₙ", "M(A, Z − 1) + mₙ"],
      "Z does not change."),
    S("The energy to supply is the gain in rest energy:", "Sₙ = [M(A − 1, Z) + mₙ − M(A, Z)]c²",
      ["Sₙ = [M(A, Z) − M(A − 1, Z) − mₙ]c²", "Sₙ = [M(A − 1, Z) − mₙ − M(A, Z)]c²"], "Final minus initial."),
    S("Remove a proton. It leaves with an electron as a hydrogen atom:", "Sₚ = [M(A − 1, Z − 1) + M_H − M(A, Z)]c²",
      ["Sₚ = [M(A − 1, Z) + M_H − M(A, Z)]c²", "Sₚ = [M(A − 1, Z − 1) + mₚ − M(A, Z)]c²"],
      "Atomic masses need M_H, and the element becomes Z − 1."),
    S("Put in B = (Z M_H + N mₙ − M)c². The free masses cancel:", "Sₙ = B(A, Z) − B(A − 1, Z)",
      ["Sₙ = B(A, Z) + B(A − 1, Z)", "Sₙ = B(A − 1, Z) − B(A, Z)"], "The bigger nucleus is more bound."),
    S("In the same way,", "Sₚ = B(A, Z) − B(A − 1, Z − 1)", ["Sₚ = B(A, Z) − B(A − 1, Z)", "Sₚ = B(A − 1, Z − 1) − B(A, Z)"],
      "The daughter has one proton fewer.", "⁷Li: Sₙ = (6.015125 + 1.008665 − 7.016004) × 931.5 = 7.253 MeV."))

# ── Match the following
M = []
def mat(id, u, t, *pairs):
    M.append({"id": id, "u": u, "t": t, "p": [list(p) for p in pairs]})

mat("mw1", "w", "Match each quantity to its expression",
    ("k₁ (left of step)", "√(2mE)/ħ"), ("k₂ (above step)", "√(2m(E − V₀))/ħ"), ("κ (in barrier)", "√(2m(V₀ − E))/ħ"),
    ("R + T", "1"), ("Thick barrier T ∝", "e^(−2κd)"))
mat("mw2", "w", "Match the potential to what it predicts",
    ("Infinite well", "Eₙ = n²h²/8mL²"), ("Potential step, E > V₀", "Partial reflection"), ("Finite barrier, E < V₀", "Tunnelling"),
    ("STM", "Surface height from tunnelling current"), ("Infinite wall", "Only ψ = 0 required"))
mat("mb1", "b", "Match the structure to its confinement",
    ("Bulk (3D)", "0 confined, 3 free"), ("Nanosheet / well (2D)", "1 confined, 2 free"), ("Nanowire (1D)", "2 confined, 1 free"),
    ("Nanodot (0D)", "3 confined, 0 free"), ("Halve L", "Every level ×4"))
mat("mx1", "x", "Match the exciton terms",
    ("Exciton", "Bound electron–hole pair"), ("μ*", "mₑ*mₕ*/(mₑ* + mₕ*)"), ("a_B*", "ε_r(m₀/μ*)a₀"),
    ("Mott–Wannier exciton", "Large ε_r, spans many cells"), ("Frenkel exciton", "Small ε_r, one unit cell"),
    ("Blue shift", "Edge moves to shorter λ"))
mat("mx2", "x", "Match each term of ΔE to its meaning",
    ("h²/8μ*r²", "Confinement, raises the gap"), ("−1.8e²/4πε₀ε_r r", "Coulomb attraction"), ("−0.248E_R*", "Correlation correction"),
    ("L_c = √(3h²/8mk_BT)", "Size where confinement starts"))
mat("mm1", "m", "Match the gain to its expression",
    ("Power gain", "P_out/P_in"), ("Gain in bels", "log₁₀(P_out/P_in)"), ("Power gain in dB", "10 log₁₀(P_out/P_in)"),
    ("Voltage gain in dB", "20 log₁₀(V_out/V_in)"), ("Cascade gain", "G₁ × G₂ × G₃"))
mat("mm2", "m", "Match the change to its size",
    ("1 dB of power", "about 26%"), ("1 dB of voltage", "about 12%"), ("Double the power", "+3 dB"),
    ("Double the voltage", "+6 dB"), ("Power ×10", "+10 dB"), ("Voltage ×10", "+20 dB"))
mat("mf1", "f", "Match the part of an RC-coupled amplifier to its job",
    ("C_C", "Passes a.c., blocks d.c."), ("C_E", "Bypasses R_E for the signal"), ("R₁, R₂ and R_E", "Bias and stabilise"),
    ("R_C", "Collector load"), ("Next stage's R_in", "Loads the stage before"))
mat("mf2", "f", "Match the term to its meaning",
    ("f₁", "Lower cut-off frequency"), ("f₂", "Upper cut-off frequency"), ("Bandwidth", "f₂ − f₁"),
    ("0.707 A_max", "3 dB down"), ("Half-power point", "P = ½P_max"))
mat("ms1", "s", "Match the system or wall to what it allows",
    ("Open system", "Matter and energy cross"), ("Closed system", "Energy only"), ("Isolated system", "Nothing crosses"),
    ("Adiabatic wall", "No heat passes"), ("Diathermic wall", "Heat passes freely"))
mat("ms2", "s", "Match the idea to its statement",
    ("Zeroth law", "A ~ C and B ~ C, so A ~ B"), ("Thermal equilibrium", "Equal temperatures"),
    ("Thermodynamic equilibrium", "Thermal, mechanical and chemical"), ("Equation of state", "pV = nRT"),
    ("Heat", "Energy moved by a temperature difference"))
mat("me1", "e", "Match the ensemble to what is fixed",
    ("Microcanonical", "E, V, N fixed"), ("Canonical", "T, V, N fixed"), ("Grand canonical", "T, V, μ fixed"),
    ("Reservoir", "Huge C, so T stays put"), ("Partition function Z", "Σ e^(−E_i/k_BT)"))
mat("me2", "e", "Match the quantity to its formula",
    ("Ω(n) for N coins", "N!/(n!(N − n)!)"), ("Ideal-gas T", "273.16 K × lim p/p_tp"), ("Isobaric change", "V₁/T₁ = V₂/T₂"),
    ("Canonical P_i", "e^(−E_i/k_BT)/Z"), ("Mean energy", "Σ E_i P_i"))
mat("mn1", "n", "Match the nuclear quantity to its formula",
    ("Mass defect", "Z M_H + N mₙ − M"), ("Binding energy", "Δm × 931.5 MeV"), ("Packing fraction", "(M − A)/A"),
    ("Sₙ", "B(A, Z) − B(A − 1, Z)"), ("Nuclear density", "3u/4πR₀³"))
mat("mn2", "n", "Match the nucleus or process to its fact",
    ("⁵⁶Fe region", "B/A about 8.8 MeV, the peak"), ("²³⁸U", "B/A about 7.6 MeV"), ("⁴He, ¹²C, ¹⁶O", "Peaks above the curve"),
    ("Fusion", "Light nuclei join"), ("Fission", "Heavy nucleus splits"), ("¹²C", "Packing fraction 0"))

content = {"config": config, "units": units, "concepts": C, "bank": bank, "derive": D, "match": M}
with open(os.path.join(HERE, "content.json"), "w", encoding="utf-8") as f:
    json.dump(content, f, ensure_ascii=False, indent=1)
print(len(C), "concepts,", len(D), "derivations,", len(M), "match sets")
