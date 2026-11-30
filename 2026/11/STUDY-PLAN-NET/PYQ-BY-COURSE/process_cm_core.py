"""Process, clean LaTeX, and sort classical-mechanics-core.json into 8 prerequisite topics."""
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
    "\u02c6": "^",
}

def clean_text(s):
    if not s:
        return ""
    # Double dot
    s = re.sub(r"([a-zA-Z\\]+)\uf026\uf026", r"\\ddot{\1}", s)
    s = re.sub(r"\uf026\uf026([a-zA-Z\\]+)", r"\\ddot{\1}", s)
    # Single dot
    s = re.sub(r"([a-zA-Z\\]+)\uf026", r"\\dot{\1}", s)
    s = re.sub(r"\uf026([a-zA-Z\\]+)", r"\\dot{\1}", s)
    s = s.replace("\uf026", "")
    s = s.replace("\uf072", "")
    s = s.replace("www.careerendeavour.com", "")
    for k, v in SYMBOL_MAP.items():
        s = s.replace(k, v)
    return s.strip()

with open(f"{HERE}/classical-mechanics-core.json", encoding="utf-8") as f:
    raw_core = json.load(f)

# Fix Q24
raw_core[24]["text"] = r"The Hamiltonian of a relativistic particle of rest mass $m$ and momentum $p$ is given by $H = \sqrt{p^2 + m^2} + V(x)$, in units in which the speed of light $c = 1$. The corresponding Lagrangian is:"
raw_core[24]["options"] = [
    r"A. $L = m\sqrt{1 + \dot{x}^2} - V(x)$",
    r"B. $L = -m\sqrt{1 - \dot{x}^2} - V(x)$",
    r"C. $L = \sqrt{1 + m\dot{x}^2} - V(x)$",
    r"D. $L = \frac{1}{2}m\dot{x}^2 - V(x)$"
]

# Fix Q110
raw_core[110]["text"] = r"A particle of rest mass $m$ is moving with a velocity $v\,\hat{k}$, with respect to an inertial frame $S$. The energy of the particle as measured by an observer $S'$, who is moving with a uniform velocity $u\,\hat{i}$ with respect to $S$ (in terms of $\gamma_u = \frac{1}{\sqrt{1 - u^2/c^2}}$ and $\gamma_v = \frac{1}{\sqrt{1 - v^2/c^2}}$), is:"
raw_core[110]["options"] = [
    r"A. $\gamma_u \gamma_v m (c^2 - uv)$",
    r"B. $\gamma_u \gamma_v mc^2$",
    r"C. $\frac{1}{2}(\gamma_u + \gamma_v) mc^2$",
    r"D. $\frac{1}{2}(\gamma_u + \gamma_v) m(c^2 - uv)$"
]

# Clean all questions
cleaned_core = []
for q in raw_core:
    c_q = {
        "tag": q.get("tag", "").strip(),
        "text": clean_text(q.get("text", "")),
        "options": [clean_text(opt) for opt in q.get("options", [])]
    }
    cleaned_core.append(c_q)

# Classification rules into 8 syllabus topics
def get_topic(idx, q):
    txt = (q["text"] + " " + " ".join(q["options"])).lower()
    
    # Explicit index-based overrides for edge cases
    if idx in [7, 17, 18, 24, 30, 38, 41, 53, 65, 70, 90, 96, 110, 118, 119, 127, 136, 142]:
        return "Special Theory of Relativity"
        
    if idx in [5, 6, 13, 16, 22, 23, 29, 36, 42, 49, 56, 61, 69, 79, 87, 88, 93, 94, 100, 104, 108, 125, 126, 132, 134, 141]:
        return "Small Oscillations & Normal Modes"
        
    if idx in [11, 12, 35, 50, 52, 60, 64, 82, 85, 92, 97, 103, 116, 123, 124, 131, 139, 140]:
        return "Hamiltonian Formalism & Conservation Laws"
        
    if idx in [3, 4, 15, 28, 34, 39, 44, 46, 54, 72, 78, 86, 91, 98, 102, 106, 107, 109, 113, 115, 117, 130, 133, 137]:
        return "Lagrangian Formalism & Calculus of Variations"
        
    if idx in [2, 10, 20, 26, 27, 37, 43, 68, 75, 84, 101, 114, 122, 129, 138]:
        return "Rigid Body Dynamics"
        
    if idx in [40, 62, 71, 89, 95]:
        return "Collisions & Scattering"
        
    if idx in [0, 1, 8, 9, 21, 25, 33, 45, 47, 51, 63, 66, 73, 74, 80, 83, 99, 105, 120, 121]:
        return "Central Force Motion & Gravitation"
        
    # Default: Topic 1
    return "Newton's Laws, Kinematics & Non-Inertial Frames"

TOPIC_ORDER = [
    "Newton's Laws, Kinematics & Non-Inertial Frames",
    "Central Force Motion & Gravitation",
    "Collisions & Scattering",
    "Rigid Body Dynamics",
    "Lagrangian Formalism & Calculus of Variations",
    "Hamiltonian Formalism & Conservation Laws",
    "Small Oscillations & Normal Modes",
    "Special Theory of Relativity"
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
assert total_count == 143, f"Expected 143, got {total_count}"

# Flatten in prerequisite topic order
sorted_core = []
for top in TOPIC_ORDER:
    sorted_core.extend(by_topic[top])

with open(f"{HERE}/classical-mechanics-core.json", "w", encoding="utf-8") as f:
    json.dump(sorted_core, f, indent=2, ensure_ascii=False)

print(f"Saved sorted 143 questions to classical-mechanics-core.json")
