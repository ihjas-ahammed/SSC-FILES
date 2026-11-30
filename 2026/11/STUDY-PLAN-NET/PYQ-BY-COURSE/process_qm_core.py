"""Curate, clean LaTeX, and sort quantum-mechanics-core.json into 6 prerequisite topics."""
import json, re, os

HERE = "/home/ihjas/Documents/GitHub/SSC-FILES/2026/11/STUDY-PLAN-NET/PYQ-BY-COURSE"

SYMBOL_MAP = {
    "\uf02b": "+", "\uf02d": "-", "\uf03d": "=", "\uf03c": "<", "\uf03e": ">",
    "\uf028": "(", "\uf029": ")", "\uf05b": "[", "\uf05d": "]", "\uf07b": "{", "\uf07d": "}",
    "\uf077": "\\omega", "\uf057": "\\Omega", "\uf071": "\\theta", "\uf070": "\\pi",
    "\uf061": "\\alpha", "\uf062": "\\beta", "\uf067": "\\gamma", "\uf06c": "\\lambda",
    "\uf066": "\\phi", "\uf074": "\\tau", "\uf073": "\\sigma", "\uf068": "\\hbar",
    "\uf06e": "\\nu", "\uf06d": "\\mu", "\uf065": "\\epsilon", "\uf064": "\\delta",
    "\uf0b4": "\\times", "\uf0b1": "\\pm", "\uf0a5": "\\infty", "\uf0b6": "\\partial",
    "\uf0f2": "\\int", "\uf0ae": "\\to", "\uf0a2": "'", "\uf0a3": "\\le", "\uf0b3": "\\ge",
    "\uf032": "^2", "\uf0e6": "(", "\uf0e7": "(", "\uf0e8": "(", "\uf0f6": ")", "\uf0f7": ")", "\uf0f8": ")",
    "\uf0e9": "[", "\uf0ea": "[", "\uf0eb": "[", "\uf0f9": "]", "\uf0fa": "]", "\uf0fb": "]",
    "\uf0ce": "\\in", "\uf076": "\\varpi", "\uf03f": "?", "\uf0ec": "\\{", "\uf0ed": "", "\uf0ee": "\\}",
    "\uf02a": "*", "\uf021": "!", "\uf0ba": "\\equiv", "\uf025": "~", "\uf0b9": "\\ne",
    "\uf024": "\\nabla", "\uf0b5": "\\mu", "\uf0e5": "\\sum", "\uf0d7": "\\times",
    "\uf0d1": "\\nabla", "\uf06a": "\\phi", "\uf078": "\\chi", "\uf079": "\\psi",
    "\uf046": "\\Phi", "\uf0b7": "\\cdot", "\uf06b": "\\kappa", "\uf05e": "^",
    "\uf075": "u", "\uf0d9": "\\leftrightarrow", "\uf0a9": "\\otimes",
    "\uf0e1": "\\rangle", "\uf0e0": "\\langle", "\uf0f1": "\\rangle", "\uf0ef": "\\langle",
    "\uf044": "\\Delta", "\uf047": "\\Gamma", "\uf059": "\\Psi", "\uf051": "\\Theta",
    "\uf063": "\\chi", "\uf04e": "\\Xi", "\uf0ad": "|\\uparrow\\rangle", "\uf0af": "|\\downarrow\\rangle",
    "\uf0bb": "\\approx", "\uf03b": ";",
    "\u02c6": "^",
}

def clean_text(s):
    if not s:
        return ""
    s = re.sub(r"([a-zA-Z\\]+)\uf026\uf026", r"\\ddot{\1}", s)
    s = re.sub(r"\uf026\uf026([a-zA-Z\\]+)", r"\\ddot{\1}", s)
    s = re.sub(r"([a-zA-Z\\]+)\uf026", r"\\dot{\1}", s)
    s = re.sub(r"\uf026([a-zA-Z\\]+)", r"\\dot{\1}", s)
    s = s.replace("\uf026", "")
    s = s.replace("\uf072", "")
    s = s.replace("www.careerendeavour.com", "")
    for k, v in SYMBOL_MAP.items():
        s = s.replace(k, v)
    return s.strip()

with open(f"{HERE}/quantum-mechanics-core.json", encoding="utf-8") as f:
    raw_core = json.load(f)

# Fix Q28
raw_core[28]["text"] = r"A perturbation $V_{\text{pert}} = a L^2$ is added to the Hydrogen atom potential. The shift in the energy level of the $2P$ state, when the effects of spin are neglected up to second order in $a$, is:"
raw_core[28]["options"] = [
    r"A. $0$",
    r"B. $2a\hbar^2 + a^2\hbar^4$",
    r"C. $2a\hbar^2$",
    r"D. $\frac{3}{2}a\hbar^2 + a^2\hbar^4$"
]

# Fix Q94
raw_core[94]["text"] = r"For the one-dimensional potential wells A, B and C, let $E_A, E_B$ and $E_C$ denote the ground state energies of a particle, respectively. Potential A has depth $V_0$ and width $a$, B has depth $2V_0$ and width $a$, and C has infinite walls with an internal barrier of height $V_0$. The correct ordering of the ground state energies is:"
raw_core[94]["options"] = [
    r"A. $E_C > E_B > E_A$",
    r"B. $E_A > E_B > E_C$",
    r"C. $E_B > E_C > E_A$",
    r"D. $E_B > E_A > E_C$"
]

# Fix Q106
raw_core[106]["text"] = r"Which of the following two physical quantities cannot be measured simultaneously with arbitrary accuracy for the motion of a quantum particle in three dimensions?"
raw_core[106]["options"] = [
    r"A. Square of radial position and $z$-component of angular momentum ($r^2$ and $L_z$)",
    r"B. $x$-components of linear and angular momenta ($p_x$ and $L_x$)",
    r"C. $y$-component of position and $z$-component of angular momentum ($y$ and $L_z$)",
    r"D. Square of the magnitudes of linear and angular momenta ($p^2$ and $L^2$)"
]

# Fix Q114
raw_core[114]["text"] = r"Which of the following two physical quantities cannot be measured simultaneously with arbitrary accuracy for the motion of a quantum particle in three dimensions?"
raw_core[114]["options"] = [
    r"A. Square of radial position and $z$-component of angular momentum ($r^2$ and $L_z$)",
    r"B. $x$-components of linear and angular momenta ($p_x$ and $L_x$)",
    r"C. $y$-component of position and $z$-component of angular momentum ($y$ and $L_z$)",
    r"D. Square of the magnitudes of linear and angular momenta ($p^2$ and $L^2$)"
]

cleaned_core = []
for q in raw_core:
    c_q = {
        "tag": q.get("tag", "").strip(),
        "text": clean_text(q.get("text", "")),
        "options": [clean_text(opt) for opt in q.get("options", [])]
    }
    cleaned_core.append(c_q)

# Classification into 6 core QM topics
def get_topic(idx, q):
    txt = (q["text"] + " " + " ".join(q["options"])).lower()

    # Topic 6: Identical Particles & Spin Statistics
    if any(k in txt for k in [
        "identical particle", "fermion", "boson", "pauli exclusion",
        "slater determinant", "symmetric under exchange", "anti-symmetric",
        "two-electron", "spin singlet", "spin triplet"
    ]):
        return "Identical Particles & Spin Statistics"

    # Topic 5: Approximation Methods (Perturbation & Variational)
    if any(k in txt for k in [
        "perturbation", "first order correction", "second order correction",
        "stark effect", "zeeman effect", "variational", "trial wavefunction",
        "ground state energy is estimated"
    ]):
        return "Approximation Methods (Perturbation & Variational)"

    # Topic 4: Angular Momentum & Central Potentials (Hydrogen Atom)
    if any(k in txt for k in [
        "hydrogen atom", "angular momentum", "clebsch-gordan", "spherical harmonic",
        "pauli matrices", "pauli spin", "spin-1/2", "spin 1/2", "spin 1",
        "l_z", "l^2", "s_z", "s^2", "central potential", "runge-lenz", "bohr radius"
    ]):
        return "Angular Momentum & Central Potentials (Hydrogen Atom)"

    # Topic 2: One-Dimensional Harmonic Oscillator
    if any(k in txt for k in [
        "harmonic oscillator", "creation operator", "annihilation operator",
        "ladder operator", "coherent state", "zero-point energy", "m\\omega^2"
    ]):
        return "One-Dimensional Harmonic Oscillator"

    # Topic 3: Formalism, Operators & Commutators
    if any(k in txt for k in [
        "commutator", "hermitian", "unitary", "eigenvalue", "eigenfunction",
        "eigenstate", "expectation value", "bra-ket", "hilbert space",
        "uncertainty", "\\delta x", "\\delta p", "time evolution",
        "heisenberg picture", "schrodinger equation", "probability current"
    ]):
        return "Formalism, Operators & Commutators"

    # Topic 1: Wave-Particle Duality & 1D Potential Wells (Default)
    return "Wave-Particle Duality & 1D Potential Wells"

TOPIC_ORDER = [
    "Wave-Particle Duality & 1D Potential Wells",
    "One-Dimensional Harmonic Oscillator",
    "Formalism, Operators & Commutators",
    "Angular Momentum & Central Potentials (Hydrogen Atom)",
    "Approximation Methods (Perturbation & Variational)",
    "Identical Particles & Spin Statistics"
]

by_topic = {top: [] for top in TOPIC_ORDER}
for i, q in enumerate(cleaned_core):
    top = get_topic(i, q)
    q["topic"] = top
    by_topic[top].append(q)

for top in TOPIC_ORDER:
    print(f"{top}: {len(by_topic[top])} questions")

total_count = sum(len(by_topic[top]) for top in TOPIC_ORDER)
print(f"Total classified: {total_count} / {len(cleaned_core)}")
assert total_count == 170, f"Expected 170, got {total_count}"

sorted_core = []
for top in TOPIC_ORDER:
    sorted_core.extend(by_topic[top])

with open(f"{HERE}/quantum-mechanics-core.json", "w", encoding="utf-8") as f:
    json.dump(sorted_core, f, indent=2, ensure_ascii=False)

print(f"Saved sorted 170 questions to quantum-mechanics-core.json")
