"""Curate, clean LaTeX, and sort electromagnetic-theory-core.json into 5 prerequisite topics."""
import json, re, os

HERE = "/home/ihjas/Documents/GitHub/SSC-FILES/2026/11/STUDY-PLAN-NET/PYQ-BY-COURSE"

SYMBOL_MAP = {
    "\uf02b": "+", "\uf02d": "-", "\uf03d": "=", "\uf03c": "<", "\uf03e": ">",
    "\uf028": "(", "\uf029": ")", "\uf05b": "[", "\uf05d": "]", "\uf07b": "{", "\uf07d": "}",
    "\uf077": "\\omega", "\uf057": "\\Omega", "\uf071": "\\theta", "\uf070": "\\pi",
    "\uf061": "\\alpha", "\uf062": "\\beta", "\uf067": "\\gamma", "\uf06c": "\\lambda",
    "\uf066": "\\phi", "\uf074": "\\tau", "\uf073": "\\sigma", "\uf068": "\\eta",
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
    "\uf075": "u", "\uf0d9": "\\leftrightarrow",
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

with open(f"{HERE}/electromagnetic-theory-core.json", encoding="utf-8") as f:
    raw_core = json.load(f)

# Fix Q123 options
raw_core[123]["options"] = [
    "A. Fringes in both $x$ and $y$ direction",
    "B. Almost uniform illumination",
    "C. Horizontal fringes periodic only along the $x$-axis",
    "D. Horizontal fringes periodic only along the $y$-axis"
]

# Fix Q133 text and options
raw_core[133]["text"] = r"A particle of unit mass and unit charge is moving in a magnetic field, which varies as $\vec{B}(\vec{r}) = b_0 \frac{\vec{r}}{r^3}$ ($b_0$ is a constant) over a region far away from the origin. If $\vec{L}$ is the instantaneous angular momentum of the particle within that region, then $\frac{d\vec{L}}{dt}$ is:"
raw_core[133]["options"] = [
    r"A. $2b_0 \frac{d}{dt}\left(\frac{\vec{r}}{r}\right)$",
    r"B. $-b_0 \frac{d}{dt}\left(\frac{\vec{r}}{r}\right)$",
    r"C. $b_0 \frac{d}{dt}\left(\frac{\vec{r}}{r}\right)$",
    r"D. Zero"
]

cleaned_core = []
for q in raw_core:
    c_q = {
        "tag": q.get("tag", "").strip(),
        "text": clean_text(q.get("text", "")),
        "options": [clean_text(opt) for opt in q.get("options", [])]
    }
    cleaned_core.append(c_q)

# Classification into 5 core EMT topics
def get_topic(idx, q):
    txt = (q["text"] + " " + " ".join(q["options"])).lower()

    # Topic 5: Dynamics of Charged Particles in EM Fields
    if any(k in txt for k in [
        "lorentz force", "cyclotron", "drift velocity", "e x b", "e\times b",
        "charged particle in", "charged particle of mass", "helical path", 
        "radius of the circular path", "dl/dt", "dl dt", "angular momentum within that region",
        "particle of unit mass and unit charge"
    ]):
        return "Dynamics of Charged Particles in EM Fields"

    # Topic 4: Electromagnetic Waves, Optics & Media
    if any(k in txt for k in [
        "plane wave", "electromagnetic wave", "em wave", "poynting", "polariz", "polarisa",
        "refraction", "reflection", "snell", "brewster", "fresnel", "skin depth", 
        "quarter-wave", "half-wave", "interfer", "diffraction", "biprism", "grating", 
        "refractive index", "coherence", "wavelength", "intensity", "fringe", "monochromatic",
        "cavity", "dispersion", "phase velocity", "group velocity"
    ]):
        return "Electromagnetic Waves, Optics & Media"

    # Topic 3: Electrodynamics, Maxwell's Equations & Conservation Laws
    if any(k in txt for k in [
        "maxwell", "faraday", "induction", "displacement current", "gauge transformation",
        "coulomb gauge", "lorenz gauge", "electromotive force", "emf", "vector potential a",
        "scalar potential", "poynting vector", "continuity equation"
    ]):
        return "Electrodynamics, Maxwell's Equations & Conservation Laws"

    # Topic 2: Magnetostatics & Magnetic Materials
    if any(k in txt for k in [
        "magnetic field", "biot-savart", "ampere", "magnetiz", "magnetic dipole",
        "magnetic flux", "solenoid", "toroid", "inductance", "magnetic moment",
        "vector potential", "vector potential a", "h-field", "susceptibility"
    ]):
        return "Magnetostatics & Magnetic Materials"

    # Topic 1: Electrostatics & Boundary Value Problems (Default for electric charges/potentials)
    return "Electrostatics & Boundary Value Problems"

TOPIC_ORDER = [
    "Electrostatics & Boundary Value Problems",
    "Magnetostatics & Magnetic Materials",
    "Electrodynamics, Maxwell's Equations & Conservation Laws",
    "Electromagnetic Waves, Optics & Media",
    "Dynamics of Charged Particles in EM Fields"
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
assert total_count == 146, f"Expected 146, got {total_count}"

sorted_core = []
for top in TOPIC_ORDER:
    sorted_core.extend(by_topic[top])

with open(f"{HERE}/electromagnetic-theory-core.json", "w", encoding="utf-8") as f:
    json.dump(sorted_core, f, indent=2, ensure_ascii=False)

print(f"Saved sorted 146 questions to electromagnetic-theory-core.json")
