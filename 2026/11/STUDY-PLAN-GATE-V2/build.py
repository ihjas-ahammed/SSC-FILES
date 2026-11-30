#!/usr/bin/env python3
"""Build study-plan-gate-v2.html (single self-contained file).

Usage:  python3 build.py [--retier] [--v1 PATH] [--mathjax PATH] [--out PATH]

Reads V1 data (read-only) from ../STUDY-PLAN-GATE-V1 by default, derives tiers
(data/tiers.json, reused unless --retier), builds the fixed calendar, and inlines
CSS + JS + data + MathJax (tex-svg) into one HTML file.
"""
import argparse, json, os, re, subprocess, sys, shutil
from datetime import date, timedelta
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
START = date(2026, 11, 16)
DEFAULT_EXAM = date(2027, 2, 6)
COURSE_ORDER = ["LA", "CO", "PS", "PDSA", "DB", "ML", "AI", "GA"]
MARKS = {"LA": 33, "CO": 26, "PS": 51, "PDSA": 48, "DB": 39, "ML": 37, "AI": 21, "GA": 45}
TIME_SCALE = 1.25
V1_REL = "../STUDY-PLAN-GATE-V1"          # relative link prefix used inside the HTML
REPO_PREFIX = "2026/11/STUDY-PLAN-GATE-V1/"  # prefix of UNIT_PAGES paths (relative to SSC-FILES root)

# ---------------------------------------------------------------- V1 data
def load_v1(v1):
    d = os.path.join(v1, "src", "app", "js", "data")
    dump = os.path.join(HERE, "src", "dump_v1.mjs")
    out = subprocess.run(["node", dump, d], capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit("node failed reading V1 data:\n" + out.stderr)
    return json.loads(out.stdout)

# ---------------------------------------------------------------- books
# Book per unit (display + chapter matching). Segments by (course, module, unit).
BOOKS = {
    "Strang": "Strang, Introduction to Linear Algebra (4th ed.)",
    "Thomas": "Thomas' Calculus (14th ed.)",
    "Boyd": "Boyd & Vandenberghe, Convex Optimization",
    "Ross": "Ross, A First Course in Probability (10th ed.)",
    "RossE": "Ross, Introduction to Probability and Statistics for Engineers",
    "Rice": "Rice, Mathematical Statistics and Data Analysis (3rd ed.)",
    "Goodrich": "Goodrich et al., Data Structures and Algorithms in Python",
    "CLRS": "Cormen et al., Introduction to Algorithms (3rd ed.)",
    "Silberschatz": "Silberschatz et al., Database System Concepts (4th ed.)",
    "Han": "Han & Kamber, Data Mining (3rd ed.)",
    "Bishop": "Bishop, Pattern Recognition and Machine Learning",
    "Mitchell": "Mitchell, Machine Learning",
    "Deisenroth": "Deisenroth et al., Mathematics for Machine Learning",
    "AIMA": "Russell & Norvig, AI: A Modern Approach (4th ed.)",
    "Khattar": "Khattar, Quantitative Aptitude",
    "Aggarwal": "Aggarwal, Verbal & Non-Verbal Reasoning",
    "Rosen": "Rosen, Discrete Mathematics (7th ed.)",
    "Lewis": "Lewis, Word Power Made Easy",
}
def book_of(c, u, mod):
    if c == "LA": return "Strang"
    if c == "CO": return "Boyd" if mod == 4 else "Thomas"
    if c == "PS":
        if mod == 4: return "RossE" if u <= 23 else "Rice"
        return "Ross"
    if c == "PDSA": return "CLRS" if mod == 4 else "Goodrich"
    if c == "DB": return "Han" if mod == 4 else "Silberschatz"
    if c == "ML":
        if u <= 19: return "Bishop"
        if u <= 37: return "Mitchell"
        if u <= 55: return "Bishop"
        if u <= 61: return "Deisenroth"
        return "Han"
    if c == "AI": return "AIMA"
    if c == "GA":
        if u <= 16: return "Khattar"
        if u <= 19: return "Aggarwal"
        if u <= 25: return "Rosen"
        if u <= 28: return "Lewis"
        return "Aggarwal"

# ---------------------------------------------------------------- tiering
STOP = set("the a an of and or in on to for with by from as at is are be its it vs via using use into".split())
GENERIC = set("chapter chapters practice final exercises exercise problem problems review set summary notes historical introduction basic concepts overview structure example examples general methods method model models function functions data operation operations".split())
SUBJ = {"Linear Algebra": ["LA"], "Calculus and Optimization": ["CO"], "Probability and Statistics": ["PS"],
        "Programming, Data Structures, and Algorithms": ["PDSA"], "Database Management and Warehousing": ["DB"],
        "Machine Learning": ["ML"], "Artificial Intelligence": ["AI"], "General Aptitude": ["GA"]}
EXERCISE_RE = re.compile(r"(PRACTICE|SUMMARY|Final|Review|Exercises|Problem Set|Problems)", re.I)

def stem(w):
    w = w.lower()
    for suf in ("ations", "ation", "ings", "ing", "ies", "es", "ed", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[:-len(suf)]
    return w
def toks(s):
    s = re.sub(r"\$[^$]*\$", " ", s)
    return [stem(w) for w in re.findall(r"[A-Za-z][A-Za-z0-9\*']+", s) if w.lower() not in STOP]
GEN_STEMS = {stem(g) for g in GENERIC}

def parse_map(v1, y):
    t = open(os.path.join(v1, f"map_{y}.md"), encoding="utf-8").read()
    out = []
    for blk in re.split(r"\n### ", t)[1:]:
        h = blk.split("\n", 1)[0]
        m = re.match(r"Q\.(\d+) \[(\d+) Mark \| (\w+) \| (.*)\]", h)
        if not m: continue
        g = lambda pat: (re.search(pat, blk).group(1) if re.search(pat, blk) else "")
        sec = re.findall(r"\*\*Section / Chapter:\*\*\s*`?([^`\n]*)", blk)
        out.append(dict(y=y, q=int(m.group(1)), k=int(m.group(2)), subj=m.group(4), topic=g(r"\*\*Syllabus Topic:\*\*\s*(.*)"),
                        summ=g(r"\*\*Problem Statement / Summary:\*\*\s*(.*)"), sec=sec[0] if sec else ""))
    return out

def courses_of(s):
    r = []
    for k, v in SUBJ.items():
        if k in s: r += v
    if "Data Mining" in s: r.append("ML")
    if "Discrete" in s: r += ["GA", "AI"]
    if "Calculus" in s: r.append("CO")
    if "Linear Algebra" in s: r.append("LA")
    if "Geometry" in s or "Combinatorics" in s: r.append("GA")
    if "Machine Learning" in s: r.append("ML")
    return sorted(set(r))

def parse_focus(v1):
    """pathway.md -> {course: [(text, [(bookkey, [chapter ints])])]}"""
    t = open(os.path.join(v1, "pathway.md"), encoding="utf-8").read()
    res, cur, infocus = {}, None, False
    names = {"Linear Algebra": "LA", "Calculus and Optimization": "CO", "Probability and Statistics": "PS",
             "Programming, Data Structures, and Algorithms": "PDSA", "Database Management and Warehousing": "DB",
             "Machine Learning": "ML", "Artificial Intelligence": "AI", "General Aptitude": "GA"}
    keymap = {"strang": "Strang", "thomas": "Thomas", "boyd": "Boyd", "ross": "Ross", "rice": "Rice", "goodrich": "Goodrich",
              "clrs": "CLRS", "silberschatz": "Silberschatz", "han": "Han", "bishop": "Bishop", "mitchell": "Mitchell",
              "aima": "AIMA", "khattar": "Khattar", "aggarwal": "Aggarwal", "rosen": "Rosen", "lewis": "Lewis"}
    for line in t.splitlines():
        m = re.match(r"#### Course \d+: (.*?)( \(|$)", line)
        if m:
            cur = next((v for k, v in names.items() if m.group(1).startswith(k)), None)
            infocus = False
            continue
        if "High-Yield Focus Areas" in line:
            infocus = True; res.setdefault(cur, []); continue
        if infocus and cur:
            if line.startswith("  - "):
                txt = line[4:]
                refs = []
                for rm in re.finditer(r"\(\*([^*]+)\*\)", txt):
                    ref = rm.group(1)
                    # "Han & Kamber Ch 10.3", "Bishop Ch 4.1", "Thomas Ch 4.5 & 10.9"
                    for part in re.split(r",|;", ref):
                        bk = next((keymap[k] for k in keymap if k in part.lower()), None)
                        chs = [int(x) for x in re.findall(r"Ch(?:apter)?\s*(\d+)", part)]
                        chs += [int(x.split(".")[0]) for x in re.findall(r"&\s*(\d+(?:\.\d+)?)", part)]
                        if bk and chs: refs.append((bk, sorted(set(chs))))
                res[cur].append((txt, refs))
            elif line.startswith("- "):
                infocus = False
    return res

PACE = {"LA": 0.4, "PS": 0.4, "CO": 0.6, "DB": 0.6, "PDSA": 0.6, "ML": 0.6, "AI": 0.6, "GA": 0.6}
# (course, unit) -> prerequisite unit of the same chapter, promoted with an A unit when the titles make the need obvious
PREREQ = {("DB", 42): 41, ("DB", 44): 41, ("DB", 45): 41, ("ML", 23): 22, ("ML", 47): 46, ("ML", 49): 46,
          ("CO", 15): 14, ("AI", 11): 10, ("AI", 20): 19, ("PDSA", 75): 73, ("PS", 25): 24}

def derive_tiers(v1, data, budgets):
    """score each unit, then choose the A cutoff per course so that A minutes at PACE fit the course's Block A budget."""
    qs = []
    for y in (2024, 2025, 2026):
        qs += parse_map(v1, y)
    focus = parse_focus(v1)
    tiers = {}
    for c in COURSE_ORDER:
        units = data["SUBJECTS"][c]["units"]
        hrs = data["HOURS"][c]
        mods = data["UNIT_MODULE"][c]
        ev = [(q, set(toks(q["topic"] + " " + q["summ"] + " " + q["sec"]))) for q in qs if c in courses_of(q["subj"])]
        fb = [(txt, set(toks(re.sub(r"\(\*[^*]*\*\)", "", txt))), refs) for txt, refs in focus.get(c, [])]
        res = {}
        for un in units:
            u = un["u"]
            title = re.sub(r"\s*\(\d+\)$", "", un["text"])
            ut = [t for t in toks(title) if t not in GEN_STEMS]
            ex = bool(EXERCISE_RE.search(title))
            score, why = 0.0, []
            if ut and not ex:
                need = max(1, -(-2 * len(ut) // 3)) if len(ut) > 2 else len(ut)
                hits = [q for q, e in ev if sum(t in e for t in ut) >= need]
                if hits:
                    years = {q["y"] for q in hits}
                    score += sum(q["k"] for q in hits) + 2 * len(years)
                    why.append("asked " + ", ".join(f"{q['y']} Q.{q['q']}" for q in hits[:4]) + (f" (+{len(hits) - 4})" if len(hits) > 4 else "") + f" [{sum(q['k'] for q in hits)} marks, {len(years)} yr]")
                for txt, bt, refs in fb:
                    if sum(t in bt for t in ut) >= need:
                        score += 4; why.append("pathway focus: " + re.sub(r"\s*\(\*[^*]*\*\)", "", txt)[:60]); break
            res[u] = dict(title=title, score=score, why=why, ex=ex, raw=hrs[u - 1] * 60 / TIME_SCALE)
        block = []
        for un in units:
            u = un["u"]; r = res[u]
            if r["ex"]:
                chap = re.search(r"(?:Chapter|Ch)\s*(\d+)", r["title"])
                bk = book_of(c, u, int(mods[u - 1]))
                hit = any(rb == bk and chap and int(chap.group(1)) in chs for _, _, refs in fb for rb, chs in refs)
                if block:
                    r["score"] = 0.5 * sum(res[p]["score"] for p in block) / len(block)
                if hit: r["score"] += 3; r["why"].append(f"pathway focus: {bk} Ch {chap.group(1)} exercises")
                if block and r["score"] > 0 and not hit: r["why"].append("exercises of the units just before")
                block = []
            else:
                block.append(u)
        pace = PACE[c]
        mn = lambda u: max(10, round(res[u]["raw"] * pace))
        order = sorted((u for u in res if res[u]["score"] > 0), key=lambda u: (-res[u]["score"], u))
        A, used = set(), 0
        for u in order:
            need = [u] + ([PREREQ[(c, u)]] if (c, u) in PREREQ and PREREQ[(c, u)] not in A else [])
            cost = sum(mn(x) for x in need if x not in A)
            if used + cost > budgets[c]: break
            for x in need: A.add(x)
            used += cost
        tiers[c] = {}
        for u, r in res.items():
            if u in A:
                tier = "A"; reason = "; ".join(r["why"])
                if r["score"] <= 0: tier = "A"
                if not r["why"] or r["score"] <= 0: reason = "prerequisite of " + ", ".join(str(k[1]) for k, v in PREREQ.items() if k[0] == c and v == u and k[1] in A)
            elif r["score"] > 0:
                tier = "B"; reason = "below the cutoff: " + "; ".join(r["why"])
            else:
                tier = "C"; reason = "no evidence (not asked 2024-2026, not in a focus area)"
            tiers[c][str(u)] = dict(tier=tier, score=round(r["score"], 1), reason=reason, title=r["title"])
    return tiers

# ---------------------------------------------------------------- calendar (fixed slots)
def cap(week):
    if week <= 2: return 60, 30, 90
    if week <= 4: return 65, 40, 105
    return 75, 45, 120

WEEK_A = {  # Monday..Saturday Block A content
    1: ["LA"] * 6,
    2: ["PS"] * 6,
    3: ["CO"] * 5 + ["DB"],
    4: ["DB"] * 5 + ["BUF"],
    5: ["DB"] * 3 + ["PDSA"] * 3,
    6: ["PDSA"] * 6,
    7: ["PDSA"] + ["ML"] * 4 + ["BUF"],
    8: ["ML"] * 4 + ["AI"] * 2,
    9: ["AI"] * 3 + ["BUF"] * 3,
}
REV_PAIRS = [("PS", "LA"), ("PDSA", "GA"), ("DB", "ML"), ("CO", "AI")]

def build_calendar(n_days=82):
    days = []
    d = START
    for i in range(n_days):
        w = (d - START).days // 7 + 1
        wd = d.weekday()  # Mon 0 .. Sun 6
        a_min, b_min, _ = cap(w)
        phase = "learn" if w <= 8 else "catchup" if w == 9 else "mock" if w <= 11 else "revise"
        day = dict(date=d.isoformat(), week=w, phase=phase, a=None, b=None)
        if wd == 6:
            day["a"] = dict(kind="test", min=40)
            day["b"] = dict(kind="mark", min=20)
        elif w <= 9:
            c = WEEK_A[w][wd]
            if c == "BUF":
                day["a"] = dict(kind="buffer", min=a_min); day["b"] = dict(kind="buffer", min=b_min)
            else:
                day["a"] = dict(kind="learn", course=c, min=a_min)
                day["b"] = dict(kind="pyq" if wd in (0, 2, 4) else "ga", min=b_min)
        elif w == 10:
            if wd <= 1:
                day["a"] = dict(kind="mock", mock=1, sitting=wd + 1, min=90); day["b"] = dict(kind="mockmark", mock=1, sitting=wd + 1, min=30)
            else:
                day["a"] = dict(kind="errrev", idx=0, min=75); day["b"] = dict(kind="redo", min=45)
        elif w == 11:
            if wd <= 1:
                day["a"] = dict(kind="mock", mock=2, sitting=wd + 1, min=90); day["b"] = dict(kind="mockmark", mock=2, sitting=wd + 1, min=30)
            elif wd in (3, 4):
                day["a"] = dict(kind="mock", mock=3, sitting=wd - 2, min=90); day["b"] = dict(kind="mockmark", mock=3, sitting=wd - 2, min=30)
            else:
                day["a"] = dict(kind="errrev", idx=0 if wd == 2 else 1, min=75); day["b"] = dict(kind="redo", min=45)
        else:  # week 12
            if wd <= 3:
                pa, pb = REV_PAIRS[wd]
                day["a"] = dict(kind="rev", course=pa, min=75); day["b"] = dict(kind="rev", course=pb, min=45)
            else:
                day["a"] = dict(kind="formula", min=60)
        days.append(day)
        d += timedelta(days=1)
        if d >= DEFAULT_EXAM: break
    return days

# ---------------------------------------------------------------- scaling
def scale_minutes(units_a, budget):
    """units_a: list of raw minutes. Return (scale<=1, minutes list) so sum fits budget (min 10 each)."""
    f = lambda s: [max(10, round(m * s)) for m in units_a]
    if sum(f(1.0)) <= budget: return 1.0, f(1.0)
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if sum(f(mid)) <= budget: lo = mid
        else: hi = mid
    return lo, f(lo)

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--retier", action="store_true")
    ap.add_argument("--v1", default=os.path.join(HERE, "..", "STUDY-PLAN-GATE-V1"))
    ap.add_argument("--mathjax", default=os.environ.get("MATHJAX_JS", os.path.join(HERE, "vendor", "tex-svg.js")))
    ap.add_argument("--out", default=os.path.join(HERE, "study-plan-gate-v2.html"))
    a = ap.parse_args()
    v1 = os.path.abspath(a.v1)
    data = load_v1(v1)

    cal = build_calendar()
    a_budget = {c: 0 for c in COURSE_ORDER}
    ga_budget = 0
    for dd in cal:
        if dd["a"] and dd["a"]["kind"] == "learn": a_budget[dd["a"]["course"]] += dd["a"]["min"] - 15   # last 15 min = done-test
        if dd["b"] and dd["b"]["kind"] == "ga": ga_budget += dd["b"]["min"] - 10                       # last 10 min = done-test
    a_budget["GA"] = ga_budget  # GA is taught in Block B slots

    tiers_path = os.path.join(HERE, "data", "tiers.json")
    if os.path.exists(tiers_path) and not a.retier:
        tiers = json.load(open(tiers_path, encoding="utf-8"))
        print("Reusing", tiers_path)
    else:
        tiers = derive_tiers(v1, data, a_budget)
        json.dump(tiers, open(tiers_path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print("Wrote", tiers_path)

    # courses
    courses = []
    rows = []
    for c in COURSE_ORDER:
        s = data["SUBJECTS"][c]
        mods = data["UNIT_MODULE"][c]
        hrs = data["HOURS"][c]
        units = []
        for un in s["units"]:
            u = un["u"]
            t = tiers[c].get(str(u)) or dict(tier="C", reason="new unit (not tiered)", title=un["text"])
            pg = data["UNIT_PAGES"].get(c, {}).get(str(u), {})
            path = pg.get("path", "")
            rel = path[len(REPO_PREFIX):] if path.startswith(REPO_PREFIX) else path
            if rel and not os.path.exists(os.path.join(v1, rel)):
                print("  warn: missing PDF", rel)
            mod = int(mods[u - 1])
            units.append(dict(u=u, t=un["text"], tier=t["tier"], why=t["reason"], mod=mod, raw=round(hrs[u - 1] * 60 / TIME_SCALE, 2),
                              page=pg.get("page", 1), pdf=(V1_REL + "/" + quote(rel)) if rel else "", book=BOOKS[book_of(c, u, mod)]))
        pace = PACE[c]
        for x in units:
            x["min"] = max(10, round(x["raw"] * pace))
        A = [x for x in units if x["tier"] == "A"]
        a_raw = sum(x["raw"] for x in A) / 60
        a_pace = sum(x["min"] for x in A) / 60
        rows.append((c, len(units), len(A), sum(1 for x in units if x["tier"] == "B"), sum(1 for x in units if x["tier"] == "C"), a_raw, a_pace, a_budget[c] / 60 + 1e-9, pace))
        if a_pace > a_budget[c] / 60 + 1e-6:
            print(f"  warn: {c} tier A at pace ({a_pace:.1f} h) exceeds the Block A budget ({a_budget[c] / 60:.1f} h); tiers.json was edited?")
        courses.append(dict(id=c, name=s["name"], short=s["shortName"], marks=MARKS[c], units=units,
                            revision=s.get("revisionBullets", []), budget=a_budget[c], pace=pace))
    print("\nTier table (hours; V1 time = V1 hours / 1.25; at pace = V1 time x pace, min 10 min a unit)")
    print(f"{'course':6} {'units':>5} {'A':>4} {'B':>4} {'C':>4} {'A@V1':>6} {'A@pace':>7} {'budget':>7} {'pace':>5}")
    for r in rows:
        print(f"{r[0]:6} {r[1]:5d} {r[2]:4d} {r[3]:4d} {r[4]:4d} {r[5]:6.1f} {r[6]:7.1f} {r[7]:7.1f} {r[8]:5.1f}")
    print(f"{'total':6} {sum(r[1] for r in rows):5d} {sum(r[2] for r in rows):4d} {sum(r[3] for r in rows):4d} {sum(r[4] for r in rows):4d} {sum(r[5] for r in rows):6.1f} {sum(r[6] for r in rows):7.1f} {sum(r[7] for r in rows):7.1f}")

    # PYQ sets: 2024 + 2025 only (2026 = Mock 1)
    sets = []
    for c in COURSE_ORDER:
        for m, lst in sorted(data["GATE_PYQ"].get(c, {}).items()):
            qs = []
            for i, q in enumerate(lst):
                mm = re.search(r"Q\.(\d+)", q["t"])
                if mm:
                    if q["y"] not in (2024, 2025): continue   # 2026 = Mock 1, not topic practice
                    qs.append(dict(id=q["id"], y=q["y"], n=int(mm.group(1)), k=q["k"], t=q["t"], q=q.get("q", ""),
                                   pdf=f"{V1_REL}/PYQ/DA{q['y']}.pdf"))
                else:
                    # V1 General Aptitude entries are numbered "PYQ-n" with no paper or question number
                    qs.append(dict(id=q["id"], y=None, n=int(re.search(r"(\d+)", q["t"]).group(1)), k=q["k"], t=q["t"], q=q.get("q", ""), pdf=""))
            qs.sort(key=lambda x: (x["y"] or 0, x["n"]))
            if qs:
                sets.append(dict(key=f"{c}-{m}", c=c, m=int(m), qs=qs, marks=sum(x["k"] for x in qs)))
    mocks = {1: dict(name="Mock 1 (GATE DA 2026)", pdf=f"{V1_REL}/PYQ/DA2026.pdf", target=40),
             2: dict(name="Mock 2 (GATE DA 2024 sample paper)", pdf=f"{V1_REL}/PYQ/DA2024_SAMPLE.pdf", target=None),
             3: dict(name="Mock 3 (GATE DA 2025, re-timed)", pdf=f"{V1_REL}/PYQ/DA2025.pdf", target=55)}
    DATA = dict(start=START.isoformat(), exam=DEFAULT_EXAM.isoformat(), order=COURSE_ORDER, courses=courses, sets=sets,
                plan=cal, mocks=mocks, pyqFolder=V1_REL + "/PYQ/")

    # assemble
    def rd(p): return open(os.path.join(HERE, "src", p), encoding="utf-8").read()
    if not os.path.exists(a.mathjax):
        # fetch MathJax 3 with npm into a temp folder (outside the project) and use its single-file tex-svg build
        tmp = os.path.join(os.environ.get("TMPDIR", "/tmp"), "gate-v2-mathjax")
        os.makedirs(tmp, exist_ok=True)
        cand = os.path.join(tmp, "node_modules", "mathjax", "es5", "tex-svg.js")
        if not os.path.exists(cand):
            print("Fetching MathJax with npm into", tmp)
            subprocess.run(["npm", "install", "--prefix", tmp, "mathjax@3"], check=True)
        a.mathjax = cand
    mj = open(a.mathjax, encoding="utf-8").read().replace("</script", "<\\/script")
    html = rd("index.html")
    html = html.replace("/*CSS*/", rd("style.css"))
    html = html.replace("/*DATA*/", "window.PLAN_DATA=" + json.dumps(DATA, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";")
    html = html.replace("/*MATHJAX*/", mj)
    html = html.replace("/*APP*/", rd("app.js").replace("</script", "<\\/script"))
    open(a.out, "w", encoding="utf-8").write(html)
    print(f"\nWrote {a.out} ({os.path.getsize(a.out) / 1024:.0f} KB)")

if __name__ == "__main__":
    main()
