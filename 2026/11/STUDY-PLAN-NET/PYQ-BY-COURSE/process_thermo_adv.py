"""Curate, clean LaTeX, and sort thermodynamics-statistical-advanced.json by topic."""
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

with open(f"{HERE}/thermodynamics-statistical-advanced.json", encoding="utf-8") as f:
    raw_adv = json.load(f)

cleaned_adv = []
for q in raw_adv:
    c_q = {
        "tag": q.get("tag", "").strip(),
        "text": clean_text(q.get("text", "")),
        "options": [clean_text(opt) for opt in q.get("options", [])]
    }
    cleaned_adv.append(c_q)

# Classification into 3 topics
def get_topic(idx, q):
    # Fluctuations, Random Walks & Brownian Motion
    if idx in [3, 6, 9, 11, 14, 15, 16, 18, 21, 23, 26, 28, 34, 37]:
        return "Fluctuations, Random Walks & Brownian Motion"
    # Phase Transitions, Landau Theory & Critical Phenomena
    if idx in [0, 1, 4, 10, 27, 30, 35]:
        return "Phase Transitions, Landau Theory & Critical Phenomena"
    # Ising Model & Advanced Bose-Einstein Systems
    return "Ising Model, Spin Systems & Advanced Bose-Einstein Systems"

TOPIC_ORDER = [
    "Phase Transitions, Landau Theory & Critical Phenomena",
    "Ising Model, Spin Systems & Advanced Bose-Einstein Systems",
    "Fluctuations, Random Walks & Brownian Motion"
]

by_topic = {top: [] for top in TOPIC_ORDER}
for i, q in enumerate(cleaned_adv):
    top = get_topic(i, q)
    q["topic"] = top
    by_topic[top].append(q)

for top in TOPIC_ORDER:
    print(f"{top}: {len(by_topic[top])} questions")

sorted_adv = []
for top in TOPIC_ORDER:
    sorted_adv.extend(by_topic[top])

with open(f"{HERE}/thermodynamics-statistical-advanced.json", "w", encoding="utf-8") as f:
    json.dump(sorted_adv, f, indent=2, ensure_ascii=False)

print(f"Saved sorted {len(sorted_adv)} questions to thermodynamics-statistical-advanced.json")
