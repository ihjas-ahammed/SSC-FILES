"""Curate, clean LaTeX, and sort thermodynamics-statistical-core.json into 3 prerequisite topics."""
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
    if not s: return ""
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

with open(f"{HERE}/thermodynamics-statistical-core.json", encoding="utf-8") as f:
    raw_core = json.load(f)

# Fix Q17
raw_core[17]["text"] = r"The entropy $S$ of a thermodynamic system as a function of energy $E$ is given by a graph with three phases A, B, and C where the slope $dS/dE$ decreases from A to C ($1/T = dS/dE$). The temperatures of the phases A, B and C, denoted by $T_A, T_B$ and $T_C$, respectively, satisfy the following inequalities:"
raw_core[17]["options"] = [
    r"A. $T_C > T_B > T_A$",
    r"B. $T_A > T_C > T_B$",
    r"C. $T_B > T_C > T_A$",
    r"D. $T_B > T_A > T_C$"
]

cleaned_core = []
for q in raw_core:
    c_q = {
        "tag": q.get("tag", "").strip(),
        "text": clean_text(q.get("text", "")),
        "options": [clean_text(opt) for opt in q.get("options", [])]
    }
    cleaned_core.append(c_q)

# Classification into 3 topics
def get_topic(idx, q):
    txt = (q["text"] + " " + " ".join(q["options"])).lower()

    # Topic 3: Quantum Statistics (Fermi-Dirac, Bose-Einstein & Radiation)
    if any(k in txt for k in [
        "fermi", "bose", "boson", "fermion", "blackbody", "planck",
        "stefan-boltzmann", "wien", "condensation", "bec", "degenerate fermi",
        "fermi energy", "chemical potential of an ideal bose", "density of states of a free"
    ]):
        return "Quantum Statistics (Fermi-Dirac, Bose-Einstein & Radiation)"

    # Topic 2: Classical Statistical Mechanics & Ensembles
    if any(k in txt for k in [
        "partition function", "canonical ensemble", "grand canonical",
        "microcanonical", "boltzmann", "equipartition", "maxwell-boltzmann",
        "free energy f", "helmholtz", "phase space", "density of states",
        "fluctuation", "ising", "spin-1/2 particles in a magnetic field",
        "n non-interacting", "two-level system"
    ]):
        return "Classical Statistical Mechanics & Ensembles"

    # Topic 1: Laws of Thermodynamics & Thermodynamic Potentials
    return "Laws of Thermodynamics & Thermodynamic Potentials"

TOPIC_ORDER = [
    "Laws of Thermodynamics & Thermodynamic Potentials",
    "Classical Statistical Mechanics & Ensembles",
    "Quantum Statistics (Fermi-Dirac, Bose-Einstein & Radiation)"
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
assert total_count == 120, f"Expected 120, got {total_count}"

sorted_core = []
for top in TOPIC_ORDER:
    sorted_core.extend(by_topic[top])

with open(f"{HERE}/thermodynamics-statistical-core.json", "w", encoding="utf-8") as f:
    json.dump(sorted_core, f, indent=2, ensure_ascii=False)

print(f"Saved sorted 120 questions to thermodynamics-statistical-core.json")
