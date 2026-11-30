"""Curate, clean LaTeX, and sort electronics-experimental-core.json into 5 prerequisite topics."""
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

with open(f"{HERE}/electronics-experimental-core.json", encoding="utf-8") as f:
    raw_core = json.load(f)

# Fix Q28
raw_core[28]["options"] = [
    "A. increased by a factor of 9",
    "B. decreased by a factor of 9",
    "C. increased by a factor of 3",
    "D. decreased by a factor of 3"
]

# Fix Q100
raw_core[100]["options"] = [
    "A. Two of the inputs of any one of the NAND gates being accidentally shorted to each other",
    "B. One of the inputs to the NOR gate being accidentally grounded",
    "C. One of the inputs to one of the NAND gates being accidentally grounded",
    "D. Two of the inputs of the NOR gate being accidentally shorted to each other"
]

cleaned_core = []
for q in raw_core:
    c_q = {
        "tag": q.get("tag", "").strip(),
        "text": clean_text(q.get("text", "")),
        "options": [clean_text(opt) for opt in q.get("options", [])]
    }
    cleaned_core.append(c_q)

# Classification into 5 topics
def get_topic(idx, q):
    txt = (q["text"] + " " + " ".join(q["options"])).lower()

    # Topic 5: Experimental Techniques, Error Analysis & Instrumentation
    if any(k in txt for k in [
        "error", "standard deviation", "variance", "least square", "least-square",
        "lock-in", "oscilloscope", "uncertainty in the measurement", "fractional error",
        "transducer", "gauge", "precision", "accuracy"
    ]):
        return "Experimental Techniques, Error Analysis & Instrumentation"

    # Topic 4: Digital Electronics, Logic Gates & Counters
    if any(k in txt for k in [
        "logic gate", "nand", "nor", "flip-flop", "counter", "multiplexer", "mux",
        "k-map", "boolean", "binary", "truth table", "shift register", "mod-",
        "clock pulse", "d/a", "a/d", "converter", "digital"
    ]):
        return "Digital Electronics, Logic Gates & Counters"

    # Topic 3: Operational Amplifiers & Analog Circuits
    if any(k in txt for k in [
        "op-amp", "operational amplifier", "inverting", "non-inverting",
        "schmitt", "comparator", "multivibrator", "wien bridge", "integrator",
        "differentiator", "gain", "cmrr", "slew rate"
    ]):
        return "Operational Amplifiers & Analog Circuits"

    # Topic 2: Bipolar & Field-Effect Transistors (BJT & FET)
    if any(k in txt for k in [
        "transistor", "bjt", "fet", "jfet", "mosfet", "collector", "base",
        "emitter", "drain", "source", "gate", "vbe", "vce", "hfe", "beta"
    ]):
        return "Bipolar & Field-Effect Transistors (BJT & FET)"

    # Topic 1: Semiconductor Devices & Diode Circuits (Default)
    return "Semiconductor Devices & Diode Circuits"

TOPIC_ORDER = [
    "Semiconductor Devices & Diode Circuits",
    "Bipolar & Field-Effect Transistors (BJT & FET)",
    "Operational Amplifiers & Analog Circuits",
    "Digital Electronics, Logic Gates & Counters",
    "Experimental Techniques, Error Analysis & Instrumentation"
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
assert total_count == 119, f"Expected 119, got {total_count}"

sorted_core = []
for top in TOPIC_ORDER:
    sorted_core.extend(by_topic[top])

with open(f"{HERE}/electronics-experimental-core.json", "w", encoding="utf-8") as f:
    json.dump(sorted_core, f, indent=2, ensure_ascii=False)

print(f"Saved sorted 119 questions to electronics-experimental-core.json")
