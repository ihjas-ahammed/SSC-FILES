"""Curate, clean LaTeX, and sort condensed-matter-physics.json into 3 prerequisite topics."""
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

with open(f"{HERE}/condensed-matter-physics.json", encoding="utf-8") as f:
    raw_data = json.load(f)

# Fix Q60
raw_data[60]["text"] = r"The band dispersion of electrons in a two-dimensional square lattice (lattice constant $a$) is given by $E(k_x, k_y) = -2(t_x \cos k_x a + t_y \cos k_y a)$, where $t_x, t_y > 0$. The effective mass tensor $m^* = \begin{pmatrix} m_{xx} & m_{xy} \\ m_{yx} & m_{yy} \end{pmatrix}$ of electrons at $\vec{k} = \left(\frac{\pi}{a}, \frac{\pi}{a}\right)$ is:"
raw_data[60]["options"] = [
    r"A. $\begin{pmatrix} 0 & \frac{\hbar^2}{2a^2 t_x t_y} \\ \frac{\hbar^2}{2a^2 t_x t_y} & 0 \end{pmatrix}$",
    r"B. $\begin{pmatrix} \frac{\hbar^2}{2a^2 t_x} & 0 \\ 0 & \frac{\hbar^2}{2a^2 t_y} \end{pmatrix}$",
    r"C. $\begin{pmatrix} -\frac{\hbar^2}{2a^2 t_x} & 0 \\ 0 & -\frac{\hbar^2}{2a^2 t_y} \end{pmatrix}$",
    r"D. $\begin{pmatrix} 0 & -\frac{\hbar^2}{2a^2 (t_x + t_y)} \\ -\frac{\hbar^2}{2a^2 (t_x + t_y)} & 0 \end{pmatrix}$"
]

# Fix Q67
raw_data[67]["options"] = [
    r"A. $0$",
    r"B. $\frac{eB}{m}$",
    r"C. $-\frac{eB}{m}$",
    r"D. $\frac{eB}{2m}$"
]

cleaned_data = []
for q in raw_data:
    c_q = {
        "tag": q.get("tag", "").strip(),
        "text": clean_text(q.get("text", "")),
        "options": [clean_text(opt) for opt in q.get("options", [])]
    }
    cleaned_data.append(c_q)

# Classification into 3 topics
def get_topic(idx, q):
    txt = (q["text"] + " " + " ".join(q["options"])).lower()

    # Topic 3: Superconductivity & Magnetic Properties
    if any(k in txt for k in [
        "superconduct", "meissner", "critical field", "critical current",
        "london", "josephson", "cooper pair", "bcs", "type-i", "type-ii",
        "ferromagnet", "antiferromagnet", "diamagnet", "paramagnet",
        "curie", "neel", "susceptibility", "bloch wall"
    ]):
        return "Superconductivity & Magnetic Properties of Solids"

    # Topic 2: Electronic Properties, Band Theory & Semiconductors
    if any(k in txt for k in [
        "fermi", "band", "bloch", "effective mass", "kronig-penney",
        "hall effect", "semiconductor", "hole", "donor", "acceptor",
        "drude", "wiedemann-franz", "conductivity", "mobility", "carrier"
    ]):
        return "Electronic Properties, Band Theory & Semiconductors"

    # Topic 1: Crystal Structure, Diffraction & Phonons (Default)
    return "Crystal Structure, X-Ray Diffraction & Phonons"

TOPIC_ORDER = [
    "Crystal Structure, X-Ray Diffraction & Phonons",
    "Electronic Properties, Band Theory & Semiconductors",
    "Superconductivity & Magnetic Properties of Solids"
]

by_topic = {top: [] for top in TOPIC_ORDER}
for i, q in enumerate(cleaned_data):
    top = get_topic(i, q)
    q["topic"] = top
    by_topic[top].append(q)

for top in TOPIC_ORDER:
    print(f"{top}: {len(by_topic[top])} questions")

total_count = sum(len(by_topic[top]) for top in TOPIC_ORDER)
print(f"Total classified: {total_count} / {len(cleaned_data)}")
assert total_count == 69, f"Expected 69, got {total_count}"

sorted_data = []
for top in TOPIC_ORDER:
    sorted_data.extend(by_topic[top])

with open(f"{HERE}/condensed-matter-physics.json", "w", encoding="utf-8") as f:
    json.dump(sorted_data, f, indent=2, ensure_ascii=False)

print(f"Saved sorted 69 questions to condensed-matter-physics.json")
