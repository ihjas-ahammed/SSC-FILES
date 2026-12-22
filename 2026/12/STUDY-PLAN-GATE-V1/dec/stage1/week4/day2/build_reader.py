"""Build reader/index.html: Week 4, Day 2 as an interactive web reader (served at /gate/today/).

The web page is the book (the PDFs are built only on request). The four readings (closed-interval.md, inversions.md,
subsets.md, unit-vectors.md) and index.md are translated into the Week 2 review dialect and rendered by
../../week2-review/build_review_html.py. That shared renderer is only patched from here, so /review/gate/
does not change.

New on top of the Week 4, Day 1 reader (from day1_review.md, now web rules 18-28 of task_createday.md):
  * every check and every practice problem has a twin (> [twin N], "1b. [..]"): the same question with new values.
    It stays hidden and appears inside the wrong-answer card, only when the original was answered wrong or left out;
  * verify_keys.py works out every key by code; this builder stops when a printed key differs;
  * a term with a definition can be tapped: it goes to the notes with its definition, which can be edited and reset;
  * a note keeps its place (section, topic, nearest box, scroll position); the list is newest first and can be sorted;
  * progress against time is saved (<CLOUD_PATH>/progress) and Settings shows it with a straight-line forecast;
  * pins in the side view sit side by side and wrap; every Python box can be edited and reset;
  * the answer format of a list NAT is letters only (a,b), and the order is checked when the order matters;
  * no book, author, section or theorem number in a reading: the builder stops on one.

Dialect translation:
  ## Previous-year question        :::exam (key from the GATE answer key in index.md: letters or a number)
  > [check N] / > [check N msq]    :::check (msq: several answers), then :::ans with answer N from "#### Check answers"
  > [twin N]                       :::twin, hidden; its last line is "Answer: **(x)** ..."
  > [look] / [see] / [card] Title  :::look / :::see / :::card   (see: parts split by <-> and <==>)
  > [graph] id Title               an interactive graph (presets in DAY_JS, GRAPHS)
  ![..](assets/term-cues/x.jpg)    :::cue around the paragraph that defines the term
  ![..](assets/x.png)              assets/x.pdf when the TikZ PDF exists
  **term** ... ==definition==      the definition a tap on the term puts into the notes
  ## Practice                      "1. [MCQ|MSQ|NAT] stem" and its twin "1b. [..] stem", indented setup lines (tables,
                                   captions, images, $$), "(A) .." options, "Answer: A, C" (or a number, or
                                   "6,3 ordered"), "Solution: .." -> :::pq / :::twinpq + :::ans
  !!text!!                         warning mark
Run: python3 build_reader.py      (writes reader/index.html, manifest, service worker and icons)
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

DAY = Path(__file__).resolve().parent
REVIEW = DAY.parent.parent / "week2-review"
OUTDIR = DAY / "reader"
sys.path.insert(0, str(REVIEW))
sys.path.insert(0, str(DAY))

import build_review as BR          # noqa: E402
import verify_keys                 # noqa: E402
import build_review_html as BRH    # noqa: E402

# (file, course, GATE question, paper page) in reading order, as in index.md
LESSONS = (
    ("closed-interval", "Calculus & Optimization", "GATE DA 2025 · Q.49", 27),
    ("inversions", "Programming, Data Structures & Algorithms", "GATE DA 2025 · Q.29", 16),
    ("subsets", "Probability & Statistics", "GATE DA 2026 · Q.19", 13),
    ("unit-vectors", "Linear Algebra", "GATE DA 2026 · Q.65", 39),
)
DAYNAME = "day2"
BRAND = "Week 4 · Day 2"
DAYLABEL = "W4D2"
STORE_KEY = "gate_w4d2_v1"
CLOUD_PATH = "gate_week4_day2"
SCOPE = "/gate/today/"
SW_VERSION = "gate-today-w4d2-v1"
KEY_SHARE_MAX = 0.40
# Every id and key names the week and the day, so no two days share one: the section and question ids
# (w4d2-1, w4d2-1-3, ...), the local progress key, the notes key, the cloud path and the cache name.
# DAYNAME is used only for the review file name (day2_review.md). unique_keys() stops the build when an
# earlier day under stage1/ already uses one of them.
PART_ID = "w4d2"


def unique_keys():
    tag = re.search(r"week(\d+)/day(\d+)$", DAY.as_posix())
    w, d = tag.group(1), tag.group(2)
    mine = {"PART_ID": PART_ID, "STORE_KEY": STORE_KEY, "CLOUD_PATH": CLOUD_PATH, "SW_VERSION": SW_VERSION}
    want = {"PART_ID": "w%sd%s" % (w, d), "STORE_KEY": "w%sd%s" % (w, d), "CLOUD_PATH": "week%s_day%s" % (w, d),
            "SW_VERSION": "w%sd%s" % (w, d)}
    for k, v in mine.items():
        if want[k] not in v:
            raise SystemExit("%s = %r does not name this day (%s)" % (k, v, want[k]))
    for other in sorted(DAY.parent.parent.glob("week*/day*/build_reader.py")):
        if other.parent == DAY:
            continue
        src = other.read_text()
        for k, v in mine.items():
            if re.search(r'^%s = "%s"' % (k, re.escape(v)), src, re.M):
                raise SystemExit("%s = %r is also used by %s" % (k, v, other.parent.relative_to(DAY.parent.parent)))


# ------------------------------------------------------------------ index.md
def h2_chunks(text):
    out, cur = {"": []}, ""
    for line in text.split("\n"):
        if line.startswith("## "):
            cur = line[3:].strip()
            out[cur] = []
        else:
            out[cur].append(line)
    return out


INDEX = h2_chunks((DAY / "index.md").read_text())


def answer_keys():
    """[(head, key, body)] from '## GATE answer key'; key is 'A', 'A, B' or a number."""
    keys = []
    for line in INDEX["GATE answer key"]:
        if line.startswith("  ") and line.strip() and keys:
            head_, k_, body_ = keys[-1]
            keys[-1] = (head_, k_, (body_ + " " + re.sub(r"^-\s+", "", line.strip())).strip())
            continue
        m = re.match(r"- \*\*(.+?)\*\*\s*(.*)$", line)
        if m:
            k = re.search(r"·\s*([A-D](?:\s*,\s*[A-D])*|-?\d+(?:\.\d+)?)\.?$", m[1])
            if not k:
                sys.exit("index.md: cannot read the key in %r" % m[1])
            keys.append((m[1].rstrip("."), k[1], m[2]))
    if len(keys) != len(LESSONS):
        sys.exit("index.md: expected %d answer keys, found %d" % (len(LESSONS), len(keys)))
    return keys


# ------------------------------------------------------------------ one reading
def check_answers(lines):
    keep, answers, i = [], {}, 0
    while i < len(lines):
        if lines[i].startswith("#### Check answers"):
            i += 1
            while i < len(lines) and not lines[i].startswith("#"):
                m = re.match(r"(\d+)\.\s+(.*)$", lines[i])
                if m:
                    answers[int(m[1])] = m[2]
                    last = int(m[1])
                elif lines[i].strip() and answers:
                    answers[last] += " " + lines[i].strip()
                i += 1
            continue
        keep.append(lines[i])
        i += 1
    return keep, answers


def figure_path(src):
    if src.startswith("assets/") and src.endswith(".png") and (DAY / src[:-4]).with_suffix(".pdf").exists():
        return src[:-4] + ".pdf"
    return src


MSQ_CHECKS = set()       # the msq check numbers of the reading in work: a twin is of the same kind


def twin_box(n, body, seen):
    """The twin of check n: hidden in the page until check n was evaluated and was not right."""
    if not seen or seen[-1] != n:
        sys.exit("twin %d does not follow check %d" % (n, n))
    k = next((i for i, ln in enumerate(body) if ln.startswith("Answer:")), None)
    if k is None:
        sys.exit("twin %d has no Answer: line" % n)
    TWINS.append(n)
    return [":::twin" + (" msq" if n in MSQ_CHECKS else "")] + body[:k] + [":::", "", ":::ans Check",
            " ".join([body[k][7:].strip()] + body[k + 1:]), ":::"]


TWINS = []


def quote_box(body, answers, seen):
    tw = re.match(r"\[twin (\d+)\]\s*$", body[0])
    if tw:
        return twin_box(int(tw[1]), body[1:], seen)
    tag = re.match(r"\[(check (\d+)( msq)?|look|see|card|graph)\]\s*(.*)", body[0])
    if not tag:
        return list(body)
    rest = body[1:]
    if tag[2]:
        n = int(tag[2])
        seen.append(n)
        if tag[3]:
            MSQ_CHECKS.add(n)
        if n not in answers:
            sys.exit("check %d has no answer" % n)
        return [":::check" + (" msq" if tag[3] else "")] + rest + [":::", "", ":::ans Check", answers[n], ":::"]
    kind = tag[1]
    if kind == "graph":
        gid, _, title = tag[4].strip().partition(" ")
        return [":::graph %s|%s" % (gid, title.strip()), "graph", ":::"]
    out = [":::%s %s" % (kind, tag[4].strip())]
    for line in rest:
        if line.strip() in ("<->", "<==>"):
            out += ["", line.strip(), ""]
        else:
            out.append(line)
    return out + [":::"]


def practice(lines):
    """GATE-level practice: '1. [MCQ|MSQ|NAT] stem', indented setup lines, '(A) ..' options,
    'Answer: ..' and 'Solution: ..' -> one :::pq box and one :::ans Solution box per problem."""
    probs = []
    for line in lines:
        m = re.match(r"(\d+)(b?)\.\s+\[(MCQ|MSQ|NAT)\]\s+(.*)$", line)
        if m:
            probs.append(dict(id=m[1] + m[2], kind=m[3], stem=[m[4]], opts=[], key=None, sol=[], where="stem"))
            continue
        if not probs or not line.strip():
            continue
        p, st = probs[-1], line.strip()
        o = re.match(r"\(([A-D])\)\s+(.*)$", st)
        if o and p["where"] == "stem":
            p["opts"].append("- (%s) %s" % (o[1], o[2]))
        elif st.startswith("Answer:"):
            p["key"] = st[7:].strip()
            p["where"] = "answer"
        elif st.startswith("Solution:"):
            p["sol"].append(st[9:].strip())
            p["where"] = "sol"
        elif p["where"] == "sol":
            p["sol"].append(st)
        else:
            if st.startswith("|") and p["stem"] and p["stem"][-1].startswith("|"):
                p["stem"][-1] += "\n" + st
            else:
                p["stem"].append(st)
    if [p["id"] for p in probs] != ["1", "1b", "2", "2b", "3", "3b", "4", "4b"]:
        sys.exit("expected practice 1-4, each followed by its twin 1b-4b, found %s" % [p["id"] for p in probs])
    out = []
    for p in probs:
        k, twin = p["id"].rstrip("b"), p["id"].endswith("b")
        if twin and p["kind"] != out_kind:
            sys.exit("practice %s: the twin is a %s, the original a %s" % (p["id"], p["kind"], out_kind))
        out_kind = p["kind"]
        if not p["key"] or not p["sol"]:
            sys.exit("practice %s needs an Answer: and a Solution: line" % p["id"])
        ordered = ""
        if p["kind"] == "NAT":
            key = re.sub(r"\s*ordered$", "", p["key"])
            ordered = "ordered" if key != p["key"] else ""
            if p["opts"] or not re.fullmatch(r"-?\d+(?:\.\d+)?(?:\s*\(\s*-?[\d.]+\s*to\s*-?[\d.]+\s*\)|(?:\s*,\s*-?\d+(?:\.\d+)?)+)?", key):
                sys.exit("practice %s: a NAT needs no options and a number key, got %r" % (p["id"], p["key"]))
            key = key.replace(" ", "")
            if "," in key:       # the format in letters, never sample numbers that look like an answer
                fm = re.search(r"\(Answer format: ([a-z](?:,[a-z])+)( in this order)?\)", " ".join(p["stem"]))
                if not fm or fm[1].count(",") != key.count(",") or bool(fm[2]) != bool(ordered):
                    sys.exit("practice %s: a list NAT ends with '(Answer format: a,b)' or '(Answer format: a,b in this order)'" % p["id"])
        else:
            letters = re.findall(r"[A-D]", p["key"])
            if len(p["opts"]) != 4 or not letters or (p["kind"] == "MCQ" and len(letters) != 1):
                sys.exit("practice %s: %s needs 4 options and a fitting key" % (p["id"], p["kind"]))
            key = ",".join(letters)
        out.append(":::%s %s|%s|%s|%s" % ("twinpq" if twin else "pq", p["kind"], key, "Practice %s" % k, ordered))
        for part in p["stem"]:
            out += part.split("\n") + [""]
        out += p["opts"] + [":::", "", ":::ans Solution", " ".join(p["sol"]), ":::", ""]
    return out


def stacked(tex):
    """A derivation 'step && reason' as rows 'step' then a small grey 'reason' under it (phone layout)."""
    m = re.fullmatch(r"\$\$\\begin\{aligned\}(.*)\\end\{aligned\}\$\$", tex.strip())
    rows = []
    for row in re.split(r"\\\\", m[1]):
        step, _, why = row.partition("&&")
        rows.append(step.strip())
        if why.strip():
            rows.append(r"&\qquad\class{rsn}{\scriptstyle %s}" % why.strip())
    return "$$\\begin{aligned}%s\\end{aligned}$$" % r"\\ ".join(rows)


def web_math(lines):
    """Web layout of displayed maths: \\tag{n} as a plain (n); a derivation with a reasons column
    gets a stacked phone version next to the wide one (CSS shows one of them)."""
    out = []
    for line in lines:
        line = re.sub(r"\s*\\tag\{(\w+)\}", r"\\qquad(\1)", line)
        st = line.strip()
        if st.startswith("$$\\begin{aligned}") and st.endswith("\\end{aligned}$$") and "&&" in st:
            out += ["", ":::wdm", st, ":::", ":::ndm", stacked(st), ":::", ""]
        else:
            out.append(line)
    return out


def spread_check(name, lines, answers):
    """Stop when one letter holds more than KEY_SHARE_MAX of the single-answer check keys (task_createday.md)."""
    msq = {int(m[1]) for m in (re.match(r"> \[check (\d+) msq\]", ln) for ln in lines) if m}
    letters = []
    for n, a in answers.items():
        if n in msq:
            continue
        m = re.match(r"\*\*\(([a-d])\)\*\*", a)
        if not m:
            sys.exit("%s: check %d answer does not start with **(x)**" % (name, n))
        letters.append(m[1])
    for x in "abcd":
        share = letters.count(x) / max(1, len(letters))
        if share > KEY_SHARE_MAX:
            sys.exit("%s: %d of %d single-answer keys are (%s): spread them over (a)-(d)" % (name, letters.count(x), len(letters), x))
    twin = re.findall(r"^> Answer: \*\*\(([a-d])\)\*\*", "\n".join(lines), re.M)
    for x in "abcd":
        if twin.count(x) > KEY_SHARE_MAX * len(twin):
            sys.exit("%s: %d of %d single-answer twin keys are (%s): spread them" % (name, twin.count(x), len(twin), x))
    print("%-16s keys a-d: %s   twins: %s" % (name, " ".join(str(letters.count(x)) for x in "abcd"), " ".join(str(twin.count(x)) for x in "abcd")))


# a reading never sends the reader to a book: sources stand only in index.md and task.md
SOURCE_WORDS = re.compile(r"Thomas|Strang|Cormen|CLRS|Goodrich|\bRoss\b|\bRice\b|Deisenroth|Silberschatz|Rosen|textbook|§|"
                          r"\b(?:Theorem|Lemma|Corollary|Section|Chapter|Exercise|Figure|Example|Eq\.|Equation)\s*\(?\d", re.I)


def no_sources(name, text):
    for k, line in enumerate(text.split("\n"), 1):
        m = SOURCE_WORDS.search(line)
        if m:
            sys.exit("%s.md:%d names a source or a source number (%r): show the result here instead" % (name, k, m[0]))


# ------------------------------------------------------------------ term definitions for the notes
TERMS = {}
TEX_PLAIN = ((r"\\lVert\s*|\\rVert\s*", "‖"), (r"\\sqrt\{(.*)\}", r"√(\1)"), (r"\\mathbb\{(\w)\}", r"\1"), (r"\\mathbf\{1\}", "𝟏"), (r"\\lambda", "λ"),
             (r"\\dots", "…"), (r"\\cdot", "·"), (r"\\ne(?![a-z])", "≠"), (r"\\le(?![a-z])", "≤"), (r"\\ge(?![a-z])", "≥"), (r"\\in(?![a-z])", "∈"), (r"\\emptyset", "∅"),
             (r"\\([{}])", r"\1"), (r"\^T", "ᵀ"), (r"\^2", "²"), (r"\^3", "³"), (r"\^n", "ⁿ"), (r"_1", "₁"), (r"_2", "₂"), (r"_n", "ₙ"), (r"f''", "f″"), (r"f'", "f′"))


def plain_text(t):
    def tex(m):
        x = m[1]
        for a, b in TEX_PLAIN:
            x = re.sub(a, b, x)
        if "\\" in x or "{" in x.replace("{1", "").replace("{2", "") and "\\" in x:
            sys.exit("no plain form for the formula %r in a definition" % m[1])
        return re.sub(r"\s*([=<>≠≤≥+∈])\s*", r" \1 ", x).strip()
    t = re.sub(r"\$([^$]+)\$", tex, t)
    return re.sub(r"\*\*|(?<!\w)\*|\*(?!\w)", "", t).strip()


# a definition must stand on its own in the notes; these replace a clause that needs its paragraph
FULL_DEF = {
    "endpoint": "The number a or b at the end of the interval [a, b]. It has room on one side only.",
    "absolute maximum": "The largest value f(x) takes for x in the allowed set. It is a value of f, not a point x.",
    "absolute minimum": "The smallest value f(x) takes for x in the allowed set. It is a value of f, not a point x.",
    "second derivative": "f″ is the derivative of f′. Where f″ > 0 the slope increases; where f″ < 0 it decreases.",
    "vertex": "The point where the parabola ax² + bx + c is flat, at x = −b/(2a): its lowest point when a > 0, its highest when a < 0.",
    "adjacent swap": "Two keys that stand side by side exchange places. No other key moves.",
    "insertion step": "Take the first key after the sorted prefix and swap it left, one place at a time, until the key on its left is not larger.",
    "inversion count": "The number of all inversions of a list. Insertion sort makes exactly this many swaps.",
    "reversed list": "A list in strictly decreasing order. Every pair is an inversion: n(n−1)/2 in all.",
    "nearly sorted list": "A list with only a few inversions. Insertion sort needs only a few swaps.",
    "equal keys": "Two keys with the same value. They are never an inversion, and insertion sort does not swap them.",
    "subset": "A subset of S is a set whose elements all come from S.",
    "in-or-out choice": "Each element of S is in the subset or out of it: 2 ways. So n elements give 2ⁿ subsets.",
    "non-empty subset": "A subset with at least one element. A set with n elements has 2ⁿ − 1 of them.",
    "even number": "A whole number that is 2 times a whole number: 2, 4, 6, …",
    "odd number": "A whole number that is not even: 1, 3, 5, …",
    "parity of a product": "One even factor makes the whole product even. The product is odd only when every factor is odd.",
    "equally likely": "Each result has the same probability. Then P(event) = results in the event / all results.",
    "complement": "Everything in the sample space that is not in the event. P(event) = 1 − P(complement).",
    "length": "The length of x is ‖x‖ = √(x₁² + x₂² + … + xₙ²). Its square is xᵀx.",
    "dot product": "xᵀy = x₁y₁ + x₂y₂ + … + xₙyₙ: one number.",
    "quadratic form": "The number xᵀAx: first compute the vector Ax, then take its dot product with x.",
    "perpendicular": "Two vectors are perpendicular when their dot product is 0.",
    "mean-zero vector": "A vector whose entries add to 0. It is perpendicular to the vector (1, 1, …, 1).",
    "eigenvector": "A vector x ≠ 0 whose direction A keeps: Ax = λx for some number λ.",
    "eigenvalue": "The number λ in Ax = λx: the factor by which A stretches this eigenvector.",
}


def collect_terms(name, text):
    """**term** ... ==definition== in one paragraph -> TERMS[term] = definition in plain text."""
    n = 0
    for para in re.split(r"\n\s*\n", text.split("## Reading", 1)[1].split("## Practice")[0]):
        if para.startswith((">", "|", "```", "#")):
            continue
        for m in re.finditer(r"\*\*([^*]+?)\*\*((?:(?!\*\*|==).)*)==(.+?)==", para, re.S):
            t = re.sub(r"\s+", " ", m[1]).strip()
            if t.endswith((".", ":", ")")):
                continue
            d = plain_text(re.sub(r"\s+", " ", m[3])).rstrip(",;")
            d = FULL_DEF.get(t.lower()) or d[0].upper() + d[1:]
            TERMS[t.lower()] = [t[0].upper() + t[1:], d if d.endswith((".", "…")) else d + "."]
            n += 1
    cues = len(set(re.findall(r"assets/term-cues/([\w-]+)\.jpg", text)))
    if n < cues:
        sys.exit("%s: %d cue pictures but only %d definitions" % (name, cues, n))


def reading(name, course, q, page, key):
    raw = (DAY / f"{name}.md").read_text()
    no_sources(name, raw)
    collect_terms(name, raw)
    MSQ_CHECKS.clear()
    TWINS.clear()
    lines = raw.split("\n")
    title = lines[0][2:].strip()
    lines, answers = check_answers(lines[1:])
    spread_check(name, lines, answers)
    out, seen, i, where = [], [], 0, ""
    out.append("## %s {disc=%s | q=%s}" % (title, course, q))
    while i < len(lines):
        line = lines[i]
        if line.startswith("## "):
            if where == "exam":
                out.append(":::")
            where = line[3:].strip()
            if where == "Previous-year question":
                where = "exam"
                kk = key[1]
                qtype = "NAT" if re.fullmatch(r"-?\d+(?:\.\d+)?", kk) else ("MSQ" if "," in kk else "MCQ")
                out.append(":::exam %s · %s · paper p. %d" % (q, qtype, page))
            elif where == "Practice":
                out.append("### Practice")
                j = i + 1
                while j < len(lines) and not lines[j].startswith("#"):
                    j += 1
                block = lines[i + 1:j]
                # a rules card at the head of Practice stays a card
                k = 0
                while k < len(block) and (block[k].startswith(">") or not block[k].strip()):
                    k += 1
                if k:
                    body = [re.sub(r"^> ?", "", ln) for ln in block[:k] if ln.startswith(">")]
                    out += quote_box(body, answers, seen) + [""]
                out += practice(block[k:])
                i = j
                continue
            i += 1
            continue
        if line.startswith(">"):
            body = []
            while i < len(lines) and lines[i].startswith(">"):
                body.append(re.sub(r"^> ?", "", lines[i]))
                i += 1
            out += quote_box(body, answers, seen)
            continue
        m = re.match(r"!\[(.*?)\]\((.*?)\)\s*$", line.strip())
        if m:
            src = m[2]
            out.append("![%s](%s)%s" % (m[1], figure_path(src), "{cue}" if src.startswith("assets/term-cues/") else ""))
            i += 1
            continue
        out.append(line)
        i += 1
    out = web_math(out)
    if where == "exam":
        out.append(":::")
    if seen != list(range(1, len(seen) + 1)) or sorted(answers) != seen:
        sys.exit("%s: checks %s do not match the answers %s" % (name, seen, sorted(answers)))
    if TWINS != seen:
        sys.exit("%s: checks %s have no twin" % (name, sorted(set(seen) - set(TWINS))))
    head, k, body = key
    body = re.sub(r"\s*\[Official[^\]]*\]\([^)]*\)", "", body).strip()
    if re.fullmatch(r"-?\d+(?:\.\d+)?", k):
        ans = "Answer **%s**." % k
    else:
        ans = "Answer **%s**." % ", ".join("(%s)" % x.strip() for x in k.split(","))
    out += ["", "### GATE answer key", ":::solution %s" % head, body, "", ans, ":::", ""]
    return out, len(seen)


# ------------------------------------------------------------------ cues
def is_term_para(item):
    if item[0] != "para":
        return False
    for b in re.findall(r"\*\*(.+?)\*\*", " ".join(item[1])):
        if not b.strip().endswith((".", ":", ")")):
            return True
    return False


def make_cues(items):
    """A term-cue image becomes a cue box around the nearest paragraph above it that defines a term."""
    out = []
    for it in items:
        if it[0] == "box":
            kind, args, sub = it[1]
            it = ("box", (kind, args, make_cues(sub)))
        if it[0] == "image" and it[1][2] == "cue":
            alt, path, _ = it[1]
            if out and out[-1][0] == "box" and out[-1][1][0] == "cue":
                kind, args, sub = out[-1][1]
                out[-1] = ("box", (kind, args + "\x1f%s|%s" % (path, alt), sub))
                continue
            k = len(out) - 1
            while k >= 0:
                kind = out[k][0]
                if kind == "h3" or (kind == "box" and out[k][1][0] in ("check", "twin", "ans", "cue", "exam")):
                    k = -1
                    break
                if is_term_para(out[k]):
                    break
                k -= 1
            if k < 0:
                out.append(("image", (alt, path, "")))
                continue
            end = k + 1
            while end < len(out) and out[end][0] == "math":
                end += 1
            out[k:end] = [("box", ("cue", "%s|%s" % (path, alt), out[k:end]))]
            continue
        out.append(it)
    return out


# ------------------------------------------------------------------ the page source: the four readings only
def day_source():
    keys = answer_keys()
    theme = next(l for l in INDEX[""] if l.startswith("**Theme**"))
    lines = ["# %s {tab=WEEK 4 · DAY 2 · FOUR READINGS}" % theme.split("·", 1)[1].strip(), ""]
    total = 0
    for (name, course, q, page), key in zip(LESSONS, keys):
        body, n = reading(name, course, q, page, key)
        lines += body + [""]
        total += n
    return "\n".join(lines), total


SOURCES = {}


def parse_source(name):
    src = SOURCES[name]
    tmp = OUTDIR / ".src"
    tmp.mkdir(parents=True, exist_ok=True)
    (tmp / f"{name}.md").write_text(src)
    old = BR.SRC
    BR.SRC = tmp
    try:
        part = BR_parse_source(name)
    finally:
        BR.SRC = old
    part["intro"] = make_cues(part["intro"])
    for sec in part["sections"]:
        sec["items"] = make_cues(sec["items"])
    return part


BR_parse_source = BR.parse_source


# ------------------------------------------------------------------ renderer additions
def link(mm):
    text, url = mm[1], mm[2]
    if url.startswith("http") or (url.endswith(".pdf") and not url.startswith("http")):
        return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, text)
    return text


CAPTABLE = re.compile(r'<p>\s*<b[^>]*>([^<]{1,40})</b>\s*</p>\s*(<div class="tblwrap">.*?</table></div>)', re.S)
TCAPRUN = re.compile(r'(?:<figure class="tcap">.*?</figure>\s*){1,}', re.S)


def group_tables(h):
    """A bold caption line and its table become one block; neighbouring captioned tables stand side by side."""
    h = CAPTABLE.sub(lambda m: '<figure class="tcap"><figcaption>%s</figcaption>%s</figure>' % (m[1], m[2]), h)
    return TCAPRUN.sub(lambda m: '<div class="tblrow">%s</div>' % m[0].strip(), h)


class DayBook(BRH.Book):
    def inline(self, text, plain=False):
        s = super().inline(text, plain)
        s = re.sub(r"!!(.+?)!!", r'<b class="warnm">\1</b>', s)
        return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)

    def render(self, items, ctx="", plain=False):
        """As the review renderer, and a practice question (pq) takes the Solution box after it."""
        out, k = [], 0
        while k < len(items):
            kind, data = items[k]
            nxt = items[k + 1] if k + 1 < len(items) else None
            ans = None
            if kind == "box" and nxt and nxt[0] == "box" and nxt[1][0] == "ans" and (
                    data[0] in ("check", "try", "new", "pq", "twin", "twinpq")):
                ans = nxt[1]
                k += 1
            elif kind == "box" and data[0] == "prob" and nxt and nxt[0] == "box" and nxt[1][0] == "sol":
                ans = nxt[1]
                k += 1
            out.append(self.block(kind, data, ctx, plain, ans))
            k += 1
        return "".join(out)

    def section_html(self, sec):
        html_ = super().section_html(sec)
        return html_.replace('data-next>Next: ', 'data-next>✓ Done · next: ')

    @staticmethod
    def as_msq(html_, tag_from, tag_to):
        html_ = html_.replace('<div class="opts">', '<div class="opts multi">', 1)
        html_ = html_.replace('<span class="tag">%s</span>' % tag_from, '<span class="tag">%s</span>' % tag_to, 1)
        return html_

    def twin(self, kind, args, items, ans):
        """A twin is drawn as its original, takes the id <original>t and no number, and waits in a hidden home."""
        keep = (self.qn, self.sec_check, dict(self.counts))
        out = self.box("check" if kind == "twin" else "pq", args, items, ans)
        old = "%s-%d" % (self.sid, keep[0])
        orig = "%s-%d" % (self.sid, keep[0] - 1)
        self.qn, self.sec_check = keep[0], keep[1]
        self.counts.clear()
        self.counts.update(keep[2])
        if out.count(' id="%s"' % old) != 1:
            sys.exit("twin of %s: id not found" % orig)
        out = out.replace(' id="%s"' % old, ' id="%st" data-twin="%s"' % (orig, orig), 1)
        out = out.replace('<div class="wg q ', '<div class="wg q twin ', 1)
        out = re.sub(r'<span class="tag">[^<]*</span>', '<span class="tag">Same question, new values%s</span>' % (
            " · MSQ" if "opts multi" in out else ""), out, count=1)
        return '<div class="twinhome" data-for="%s">%s</div>' % (orig, out)

    def box(self, kind, args, items, ans=None):
        if kind in ("twin", "twinpq"):
            return self.twin(kind, args, items, ans)
        if kind == "check":
            out = super().box(kind, "", items, ans)
            if args.strip() == "msq":
                m = re.search(r'<span class="tag">(Check \d+ / \d+)</span>', out)
                out = self.as_msq(out, m[1], m[1] + " · MSQ")
                out = out.replace('class="wg q check"', 'class="wg q check msq"', 1)
            return out
        if kind == "exam":
            out = super().box(kind, args, items, ans)
            # the review renderer marks an MSQ exam question as multi itself; a second mark here fell on check 1
            return group_tables(out)
        if kind == "pq":
            qtype, key, label, ordered = args.split("|")
            ans_items = ans[2] if ans else None
            listnat = qtype == "NAT" and "," in key
            if listnat:
                k = ("nat", key)
            elif qtype == "NAT":
                m = re.fullmatch(r"(-?[\d.]+)(?:\((-?[\d.]+)to(-?[\d.]+)\))?", key)
                k = ("nat", m[1])
                lo, hi = (m[2], m[3]) if m[2] else (m[1], m[1])
            else:
                k = ("mcq", key.split(","))
            self.counts["prob"] += 1
            out = self.quiz("pq", "", items, ans_items, k, "%s · %s" % (label, qtype), "check prac")
            out = out.replace("<span>Show answer</span>", "<span>Worked solution</span>", 1)
            if qtype == "MSQ":
                out = out.replace('<div class="opts">', '<div class="opts multi">', 1)
            if listnat:
                if out.count(' data-nat="%s"' % key) != 1:
                    sys.exit("%s: list NAT key not found in the page" % label)
                out = out.replace(' data-nat="%s"' % key, ' data-nat="%s" data-list="1"%s' % (key, ' data-ordered="1"' if ordered else ""), 1)
                out = out.replace('<input inputmode="decimal" autocomplete="off" placeholder="your answer"',
                                  '<input inputmode="text" autocomplete="off" placeholder="%s"' % ",".join("abcdef"[:key.count(",") + 1]), 1)
            elif qtype == "NAT":
                out = out.replace(' data-nat="%s"' % m[1], ' data-nat="%s" data-lo="%s" data-hi="%s"' % (m[1], lo, hi), 1)
                out = out.replace('<span class="sc"></span>', '<button type="button" class="minibtn calcbtn" data-open-calc="1">Calc</button>'
                                  '<span class="sc"></span>', 1)
            return group_tables(out)
        if kind == "graph":
            gid, _, title = args.partition("|")
            return ('<div class="igraph" data-g="%s" data-title="%s"><div class="ig-h"><b>%s</b></div>'
                    '<div class="ig-leg"></div><canvas class="ig-c" aria-label="%s"></canvas></div>'
                    % (gid, BRH.html.escape(title), self.inline(title, True), BRH.html.escape(title)))
        if kind == "see":
            rows, row, cur = [], [], []
            for it in items:
                mark = it[1] if it[0] == "para" else None
                if mark == ["<->"]:
                    row.append(cur)
                    cur = []
                elif mark == ["<==>"]:
                    row.append(cur)
                    rows.append(row)
                    row, cur = [], []
                else:
                    cur.append(it)
            row.append(cur)
            rows.append(row)
            body = "".join('<div class="seerow">%s</div>' % "".join(
                '<div class="seep">%s</div>' % self.render(p) for p in r if p) for r in rows)
            return group_tables('<div class="note see"><div class="nh">See it · %s</div>%s</div>' % (self.inline(args), body))
        if kind in ("wdm", "ndm"):
            return '<div class="%s">%s</div>' % (kind, self.render(items))
        if kind == "card":
            return '<div class="note card"><div class="nh">Rules card · %s</div>%s</div>' % (self.inline(args), self.render(items))
        if kind == "cue":
            text = self.render(items)
            imgs, cids = [], []
            for one in args.split("\x1f"):
                path, _, alt = one.partition("|")
                r = BRH.img_ref(path, "cue")
                if r is None:
                    self.missing.add(path)
                    continue
                cid = Path(path).stem
                cids.append(cid)
                imgs.append('<div class="cimg" data-zoom><img data-i="%s" width="%d" height="%d" alt="%s" decoding="async"></div>'
                            % (r[0], r[1], r[2], BRH.html.escape(alt)))
                self.cues.append(dict(id=cid, sid=self.sid, sec=self.sec_title, img=r[0], alt=alt, html=text))
            if not imgs:
                return text
            if len(imgs) > 1:
                imgs = ['<div class="cimgs">%s</div>' % "".join(imgs)]
            return '<div class="cue" id="cue-%s">%s<div class="ctext">%s</div></div>' % (cids[0], "".join(imgs), text)
        return super().box(kind, args, items, ans)

    def olist(self, data, plain):
        """Rules-card items: '**Name.** text. Example: ...' -> the example on its own line."""
        out = []
        for t in data:
            m = re.match(r"(.*?)\s*Example:\s*(.*)$", t)
            if m:
                out.append('<li>%s<span class="ex1"><b>Example</b> %s</span></li>' % (self.inline(m[1], plain), self.inline(m[2], plain)))
            else:
                out.append("<li>%s</li>" % self.inline(t, plain))
        return "<ol>%s</ol>" % "".join(out)

    def block(self, kind, data, ctx, plain, ans=None):
        if kind == "olist" and ctx != "solution" and any("Example:" in t for t in data):
            return self.olist(data, plain)
        return super().block(kind, data, ctx, plain, ans)


# ------------------------------------------------------------------ theme: Week 4, Day 2 identity
# From textbook-designs/web-phone.png and web-desktop.png: a plate from an engineering handbook. Pale ice-blue page,
# prussian-blue bands, white index cards with a small coloured folder tab at the top left edge, cerulean and warm sand
# tints, copper for progress and actions, thin single rules, square corners. Bitter headings, Atkinson
# Hyperlegible body, Martian Mono labels.
FONTS = ("https://fonts.googleapis.com/css2?family=Bitter:wght@600;700;800"
         "&family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Martian+Mono:wght@400;700&display=swap")
LIGHT_BAR, DARK_BAR = "#E4EEF4", "#0D151D"

LIGHT = """
  --red-rgb:168,52,20; --blue-rgb:11,60,107; --green-rgb:18,92,140; --amber-rgb:132,78,16;
  --teal-rgb:27,120,179; --coral-rgb:196,72,32; --mustard-rgb:196,87,15; --navy-rgb:11,60,107;
  --navy:#0B3C6B; --on-navy:#F4F9FC; --navy-hi:#F6D9A6;
  --exam-bg:#0B3C6B; --exam-ink:#F4F9FC; --exam-rule:rgba(246,217,166,.55);
  --ink-rgb:22,41,59;
  --void:#E4EEF4; --paper:#F1F7FA; --bench:#FBFDFE; --panel:#DCE9F1; --panel2:#CFE0EB;
  --rule:#8FAABD; --rule-soft:#CBDAE4;
  --ink:#16293B; --dim:#48606F; --faint:#667C8B;
  --code-bg:#EAF2F7; --code-line:#DCE8F0; --plate:#E0F4FE;
  --tealbg:#DDEEF8; --mustbg:#FBF0DA; --coralbg:#FAE3D8; --navybg:#D9E6F0;
  --shadow:0 1px 0 rgba(11,60,107,.12);
  --on-accent:#FFFFFF;
  color-scheme:light;
"""
DARK = """
  --red-rgb:242,150,112; --blue-rgb:140,196,232; --green-rgb:132,200,238; --amber-rgb:240,196,130;
  --teal-rgb:79,163,216; --coral-rgb:232,128,88; --mustard-rgb:224,123,57; --navy-rgb:140,196,232;
  --navy:#114A7E; --on-navy:#EEF6FB; --navy-hi:#F0CE96;
  --exam-bg:#0F3A63; --exam-ink:#EEF6FB; --exam-rule:rgba(240,206,150,.4);
  --ink-rgb:226,236,243;
  --void:#0D151D; --paper:#131E28; --bench:#182430; --panel:#22313F; --panel2:#2A3B4B;
  --rule:#4A6072; --rule-soft:#2A3A48;
  --ink:#E2ECF3; --dim:#AABBC8; --faint:#8499A8;
  --code-bg:#111B24; --code-line:#1B2834; --plate:#E0F4FE;
  --tealbg:#143247; --mustbg:#33291A; --coralbg:#3A231A; --navybg:#1A3145;
  --shadow:none;
  --on-accent:#0D151D;
  color-scheme:dark;
"""
THEME_CSS = (":root{%s}\n@media (prefers-color-scheme:dark){:root:not([data-theme=\"light\"]){%s}}\n"
             ":root[data-theme=\"dark\"]{%s}\n") % (LIGHT, DARK, DARK) + r"""
:root{
  --teal:rgb(var(--teal-rgb)); --coral:rgb(var(--coral-rgb)); --mustard:rgb(var(--mustard-rgb));
  --accent-rgb:var(--blue-rgb); --accent:var(--blue);
  --f-d:'Bitter','Rockwell','Roboto Slab',Georgia,serif;
  --f-b:'Atkinson Hyperlegible','Verdana','Segoe UI',Arial,sans-serif;
  --f-m:'Martian Mono','IBM Plex Mono',Consolas,'SF Mono',Menlo,monospace;
}
/* square corners everywhere; a round dot only for a single-choice option */
*,*::before,*::after{border-radius:0!important}
.wg .opts:not(.multi) .opt .bub{border-radius:50%!important}
body{font-size:calc(1.02rem*var(--fs))}
.mod.m1,.mod.m2,.mod.m3,.mod.m4{--accent-rgb:var(--blue-rgb);--accent:var(--blue)}
#top{border-bottom:0;box-shadow:0 1px 0 var(--rule),0 3px 0 var(--void),0 4px 0 var(--rule)}
.brand{font-weight:700;color:var(--blue);font-family:var(--f-d);display:flex;align-items:center;gap:.5rem;letter-spacing:0}
.brand .logo{width:1.7rem;height:1.7rem;flex:none;display:block}
.progbar{display:none}
#ringp{stroke:var(--mustard)}
.masthead .kick{display:inline-block;background:var(--exam-bg);color:var(--exam-ink);padding:.26rem .65rem;
  font-family:var(--f-m);font-size:.68rem;letter-spacing:.14em;text-transform:uppercase;font-weight:700;margin:0 0 .55rem}
.masthead h1{position:relative;background:var(--navy);color:var(--on-navy);font-family:var(--f-d);font-weight:800;letter-spacing:0;
  padding:.7rem .9rem .75rem;margin:0 0 1.1rem;font-size:clamp(1.45rem,5.6vw,2.4rem);border:0;border-bottom:5px solid var(--mustard)}
.masthead h1 em{font-style:normal;color:var(--navy-hi)}
.mh .mt b{font-family:var(--f-d);font-weight:700;color:var(--blue)}
.unit>.uh{background:var(--bench);color:var(--ink);border:1px solid var(--rule);border-left:6px solid var(--teal)}
.unit>.uh h3{font-family:var(--f-d);font-weight:700;color:var(--blue)}
.unit>.uh h3 small{color:rgb(var(--green-rgb));font-family:var(--f-m);letter-spacing:.04em}
.unit.open>.uh{background:var(--navy);border-color:var(--navy-hi);border-left-color:var(--navy-hi)}
.unit.open>.uh h3{color:var(--on-navy)} .unit.open>.uh h3 small{color:var(--navy-hi)}
.unit.open>.uh .star,.unit.open>.uh .tick{color:var(--on-navy);border-color:rgba(255,255,255,.5)}
.tunit>.th{border-left:5px solid var(--teal);background:var(--bench)}
.tunit.open>.th{background:var(--tealbg)}
.th h4{font-family:var(--f-d);font-weight:700;color:var(--blue)}
h5{display:inline-block;font-family:var(--f-d);font-weight:700;font-size:.98rem;background:var(--navy);color:var(--on-navy);padding:.2rem .65rem;border-bottom:1px solid var(--navy-hi)}
b.term{color:rgb(var(--green-rgb))} b.lab{color:var(--blue)} b.warnm{color:rgb(var(--red-rgb))}
/* the GATE question: a deep verdigris plate with ivory cards inside */
.wg.exam{border:1px solid var(--exam-rule);outline:3px solid var(--exam-bg);background:var(--exam-bg);color:var(--exam-ink);box-shadow:none}
.wg.exam .wh{background:transparent;border-bottom:1px solid var(--exam-rule)}
.wg.exam .wh .tag,.wg.exam .wh .ttl{color:var(--navy-hi)}
.wg.exam .wb>p,.wg.exam .wb>.dm{color:var(--exam-ink)}
.wg.exam .opt{background:var(--bench);color:var(--ink)}
.wg.exam .tblwrap{background:var(--bench);color:var(--ink)}
.wg.exam .qmsg{color:var(--exam-ink)}
.wg.exam .nat input{background:var(--bench);color:var(--ink)}
.wg.exam.q .opt.sel{background:color-mix(in srgb,var(--bench) 80%,rgb(var(--blue-rgb)))}
.wg.exam.q .opt.right{background:color-mix(in srgb,var(--bench) 76%,var(--teal))}
.wg.exam.q .opt.wrong{background:color-mix(in srgb,var(--bench) 78%,var(--coral))}
.wg.exam.q .opt.miss{background:color-mix(in srgb,var(--bench) 86%,var(--teal))}
.wg.exam figcaption{color:var(--exam-ink)}
.wg.check{border:1px solid var(--rule);border-top:4px solid var(--navy);background:var(--bench)}
.wg.check .wh{background:transparent;border-bottom:0}
.wg.check .wh .tag{background:var(--navy);color:var(--on-navy);padding:.12rem .5rem}
.wg.check.msq .wh .tag{background:rgb(var(--teal-rgb));color:#fff}
.wg.prac{border:1px solid var(--rule);border-top:4px solid var(--teal);background:var(--bench)}
.wg.prac .wh .tag{background:var(--exam-bg);color:var(--exam-ink);padding:.12rem .5rem}
.wg .opts.multi .opt .bub{border-radius:0!important}
.note.see{border:1px solid rgba(var(--teal-rgb),.55);border-left:6px solid var(--teal);background:var(--tealbg)}
.note.see .nh{color:rgb(var(--green-rgb))}
.note.see table.ref th{background:rgba(var(--teal-rgb),.28);color:var(--ink)}
.note.see .tblwrap{background:var(--bench)}
table.ref th{background:var(--exam-bg);color:var(--exam-ink)}
.note.look{background:var(--mustbg);border:1px solid rgba(var(--mustard-rgb),.8);border-left:6px solid var(--mustard)}
.note.look .nh{color:rgb(var(--amber-rgb))}
.note.card{border:1.5px solid rgb(var(--mustard-rgb));background:var(--bench);padding-top:0;overflow:hidden}
.note.card .nh{background:var(--exam-bg);color:var(--exam-ink);margin:0 -.85rem .45rem;padding:.42rem .85rem}
.note.card li{margin:.35rem 0}
.note.card li::marker{color:var(--blue);font-weight:700;font-family:var(--f-d)}
.note.card .ex1{display:block;margin-top:.15rem;font-size:.92em;color:var(--dim)}
.note.card .ex1 b{font-family:var(--f-m);font-size:.64rem;letter-spacing:.1em;text-transform:uppercase;color:rgb(var(--red-rgb));margin-right:.3rem}
details.reveal.ans>summary{color:rgb(var(--green-rgb))}
details.reveal.sol{border-left:4px solid var(--teal);background:var(--tealbg)}
details.reveal.sol>summary{color:rgb(var(--green-rgb))}
.btn.tosol{color:rgb(var(--green-rgb));border-color:rgba(var(--teal-rgb),.5);background:rgba(var(--teal-rgb),.08)}
.wg.exam .btn.tosol{color:var(--exam-ink);border-color:var(--exam-rule);background:rgba(255,255,255,.08)}
.cue{border-left:4px solid var(--teal)}
.cue .cimg{background:var(--plate);aspect-ratio:auto}
.cue .cimg img{height:auto;object-fit:contain}   /* the whole picture: a square frame cut the sides off wide cues */
.btn.primary{background:var(--navy);color:var(--on-navy)}
#nav{border-top:1px solid var(--rule)}
#nav button.on{color:var(--blue)} #nav button.on::before{background:var(--mustard)}
.btn,#nav button span,.wg .wh .ttl,.ph b,.set-card h3,.seg button{font-family:var(--f-m)}
"""

EXTRA_CSS = r"""
/* ===== Day 4 boxes and mechanics ===== */
.seerow{display:flex;flex-wrap:wrap;gap:.3rem 1rem;align-items:flex-start}
.seerow+.seerow{margin-top:.45rem;padding-top:.45rem;border-top:1px dashed var(--rule)}
.seep{flex:1 1 9.5rem;min-width:0}
.seep:has(>.dm){flex:0 1 auto;max-width:100%}
.seep>.dm{margin:.3rem 0}
.note.card .mj-w svg{max-width:100%;height:auto}
.note.card ol{padding-left:1.25rem;margin:.3rem 0}
.cue .cimgs{display:flex;flex-direction:column;gap:.35rem;flex:none}
.cue .cimgs .cimg{margin:0}
.rb a,.tbody a,.lead a{color:rgb(var(--green-rgb));text-decoration:underline;text-underline-offset:2px}
#nav button[hidden],.modebar,.set-card[hidden],.set-row[hidden],.mintro,.donebar .btn.bm{display:none!important}
.wg.q [data-multigo],.wg.q [data-natgo]{display:none!important}
.ndm{display:none}
@media (max-width:640px){.wdm{display:none}.ndm{display:block}}
.ndm .rsn,.ndm [class~="rsn"]{fill:var(--dim);color:var(--dim)}
.dm>svg,.mj-w>svg{max-width:100%;height:auto}
.dm{overflow-x:auto;overflow-y:hidden;scrollbar-width:thin}
/* sizes: one reading column; pictures and tables never larger than they need to be */
body[data-view="read"].reading-wide main#app{max-width:min(50rem,calc(100vw - 2rem))}
.fig{max-width:min(100%,33rem)}
.fig.diagram img{width:auto;max-width:100%;max-height:22rem}
.fig.photo img{width:auto;max-width:100%;max-height:22rem;margin:0 auto}
.tblwrap{display:block;width:fit-content;max-width:100%}
table.ref{width:auto;min-width:10rem}
.cue{grid-template-columns:min(38%,7.6rem) minmax(0,1fr)}
@media (min-width:900px){.cue{grid-template-columns:9.5rem minmax(0,1fr)}.fig{max-width:32.5rem}}
.wg.exam .tblwrap,.wg.prac .tblwrap{display:inline-block;vertical-align:top;margin-right:.6rem;width:auto;max-width:100%}
.wg table.ref,.note table.ref,.wrong table.ref{width:auto!important}
table.ref.twocol td:first-child{width:auto}
img,svg{-webkit-touch-callout:none}
/* segmented progress: one segment per topic */
#tsegs{display:flex;gap:4px;padding:0 .75rem .4rem;max-width:62rem;margin:0 auto}
#tsegs .sg{flex:1;display:flex;gap:2px}
#tsegs .sg i{flex:1;height:5px;background:var(--rule-soft);border:1px solid var(--rule)}
#tsegs .sg i.on{background:var(--mustard);border-color:var(--mustard)}
.uh .segs{display:flex;gap:2px;margin:.35rem 0 0;width:100%;max-width:12rem}
.uh .segs i{flex:1;height:5px;background:var(--rule-soft);border:1px solid var(--rule)}
.uh .segs i.on{background:var(--mustard);border-color:var(--mustard)}
.unit.open>.uh .segs i{background:rgba(255,255,255,.18);border-color:rgba(255,255,255,.35)}
.unit.open>.uh .segs i.on{background:var(--navy-hi);border-color:var(--navy-hi)}
.unit>.uh h3{flex:1;min-width:0}
/* evaluation, per topic */
.evalbar{margin:1.2rem 0 .4rem;border:2px solid var(--navy);border-top:5px solid var(--mustard);background:var(--bench);padding:.75rem .9rem .9rem}
.evalbar .evh{font-family:var(--f-m);font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;color:var(--blue);font-weight:600}
.evalbar p{margin:.35rem 0 .7rem}
.evalbar .evscore b{font-family:var(--f-d);font-size:1.5rem;color:var(--blue)}
.evalbar .evwarn{color:rgb(var(--red-rgb));font-weight:600}
.evalbar .btn{margin:0 .4rem .3rem 0}
.unans{margin-top:.7rem;border-top:1px solid var(--rule);padding-top:.5rem;display:flex;flex-direction:column;gap:.3rem}
.unans .ua-h{font-family:var(--f-m);font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;color:rgb(var(--red-rgb));font-weight:600}
.unans button.ua{display:flex;align-items:center;gap:.5rem;text-align:left;width:100%;border:1px solid var(--rule);background:var(--paper);
  color:var(--ink);padding:.4rem .6rem;font:inherit;font-size:.9em;cursor:pointer}
.unans button.ua b{font-family:var(--f-m);font-size:.72rem;color:var(--blue);flex:none}
.unans button.ua span{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--dim)}
.unans button.ua i{font-style:normal;color:rgb(var(--green-rgb));flex:none}
.wronglist{margin-top:.8rem;display:flex;flex-direction:column;gap:.7rem}
.wronglist .wl-h{font-family:var(--f-m);font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;color:rgb(var(--red-rgb));font-weight:600}
.wrong{border:1px solid rgba(var(--coral-rgb),.55);border-left:5px solid var(--coral);padding:.55rem .75rem .65rem;background:var(--paper)}
.wrong .wl-lab{font-family:var(--f-m);font-size:.7rem;color:var(--dim);margin-bottom:.2rem}
.wrong .wq>p{margin:.25rem 0}
.wrong .wq .tblwrap{display:inline-block;vertical-align:top;margin:.2rem .5rem .2rem 0}
.wrong .wopts{display:flex;flex-direction:column;gap:.25rem;margin:.45rem 0}
.wrong .wo{display:flex;gap:.5rem;align-items:flex-start;border:1px solid var(--rule-soft);padding:.3rem .45rem;background:var(--bench)}
.wrong .wo .bub{flex:none;width:1.45rem;height:1.45rem;display:grid;place-items:center;border:1.5px solid var(--rule);font-family:var(--f-m);font-size:.75rem}
.wrong .wo .ot{flex:1;min-width:0}
.wrong .wo .wtag{flex:none;font-family:var(--f-m);font-size:.62rem;letter-spacing:.06em;text-transform:uppercase;color:var(--dim);align-self:center}
.wrong .wo.k{border-color:rgba(var(--teal-rgb),.7);background:rgba(var(--teal-rgb),.1)}
.wrong .wo.k .bub{background:var(--teal);border-color:var(--teal);color:#fff}
.wrong .wo.c:not(.k){border-color:rgba(var(--coral-rgb),.7);background:rgba(var(--coral-rgb),.08)}
.wrong .wo.c:not(.k) .bub{background:var(--coral);border-color:var(--coral);color:#fff}
.wrong .wo.k .wtag{color:rgb(var(--green-rgb))} .wrong .wo.c:not(.k) .wtag{color:rgb(var(--red-rgb))}
.wrong .wnat{display:flex;flex-direction:column;gap:.15rem;margin:.4rem 0;font-size:.93em}
.wrong .wnat b{font-family:var(--f-m);font-size:.66rem;letter-spacing:.08em;text-transform:uppercase;margin-right:.35rem}
.wrong .wnat .you b{color:rgb(var(--red-rgb))} .wrong .wnat .key b{color:rgb(var(--green-rgb))}
.wrong .wblank{font-family:var(--f-m);font-size:.7rem;color:rgb(var(--red-rgb));letter-spacing:.06em;text-transform:uppercase}
.wrong .wsol{margin-top:.45rem;border-left:4px solid var(--teal);background:var(--tealbg);padding:.4rem .65rem}
.wrong .wsol .wl-lab{color:rgb(var(--green-rgb));text-transform:uppercase;letter-spacing:.1em}
.wrong .wsol p{margin:.25rem 0}
.tunit:not(.evald) .wg.q details.reveal,.tunit:not(.evald) details[data-sol],.unit:not(.exev) .wg.exam [data-tosol]{display:none!important}
.tunit:not(.evald):has(details[data-sol])>.tbody>.in::before{content:'The worked solution opens after you evaluate your GATE answer below.';
  display:block;color:var(--dim);font-style:italic;margin:.4rem 0}
.wg.q .opt.sel{border-color:var(--blue);background:rgba(var(--blue-rgb),.12)}
.wg.q .opt.sel .bub{background:var(--navy);border-color:var(--navy);color:var(--on-navy)}
.qmsg.saved{color:var(--dim);font-style:italic}
.wg.prac .nat{margin-top:.4rem}
/* long-press pins: drag by the title bar, resize from the corner */
#pins{position:fixed;right:.5rem;top:calc(var(--toph) + .5rem);z-index:95;display:flex;flex-direction:column;gap:.45rem;align-items:flex-end;pointer-events:none}
.pin{pointer-events:auto;position:relative;width:max-content;max-width:min(calc(100vw - 1rem),44rem);max-height:calc(100vh - var(--toph) - var(--navh) - 1.5rem);
  display:flex;flex-direction:column;background:var(--bench);border:2px solid var(--navy);box-shadow:0 6px 22px rgba(0,0,0,.22);font-size:.86rem;min-width:9rem}
.pin.free{position:fixed;z-index:96;max-width:calc(100vw - .5rem)}
.pin .pinh{display:flex;align-items:center;gap:.3rem;background:var(--navy);color:var(--on-navy);padding:.2rem .35rem .2rem .55rem;cursor:grab;touch-action:none;user-select:none;-webkit-user-select:none;flex:none}
.pin .pinh:active{cursor:grabbing}
.pin .pinh span{flex:1;min-width:0;font-family:var(--f-b);font-size:.86rem;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pin .pinh button{border:0;background:rgba(255,255,255,.16);color:var(--on-navy);width:1.7rem;height:1.5rem;font-size:.85rem;line-height:1}
.pin .pinb{padding:.4rem;overflow:auto;flex:1;min-height:0}
.pin .pinz{width:max-content;max-width:100%}
.pin .pinz:has(table),.pin .pinz:has(.dm){max-width:none}
.pin .pinb img{display:block;max-width:100%;height:auto;margin:0 auto;max-height:calc(100vh - var(--toph) - var(--navh) - 5rem)}
.pin .pinb .tblwrap,.pin .pinb .fig{margin:0;max-width:none;width:auto}
.pin .pinb .dm{margin:0;overflow:visible}
.pin .pinb .cimg{max-width:12rem;margin:0 auto}
.pin .pingrip{position:absolute;right:0;bottom:0;width:1.35rem;height:1.35rem;cursor:nwse-resize;touch-action:none;
  background:linear-gradient(135deg,transparent 0 50%,var(--navy) 50% 58%,transparent 58% 68%,var(--navy) 68% 76%,transparent 76%)}
.pin.sized .pinz{max-width:none}
.pressing{outline:3px solid rgba(var(--mustard-rgb),.8);outline-offset:2px;transition:outline-color .2s}
/* interactive graphs: only the graph and its legend */
.igraph{margin:.9rem 0;border:1px solid var(--rule);border-top:4px solid var(--teal);background:var(--bench);padding:.5rem .65rem .6rem;max-width:34rem}
.igraph .ig-h b{font-family:var(--f-d);font-weight:700;color:var(--blue);font-size:1rem}
.igraph .ig-leg{display:flex;flex-wrap:wrap;gap:.3rem;margin:.4rem 0 0}
.pin .igraph .ig-h{display:none}
.igraph .ig-leg button{border:1px solid var(--rule);background:var(--paper);color:var(--ink);font-family:var(--f-m);font-size:.78rem;padding:.22rem .55rem;cursor:pointer;min-height:2rem;touch-action:manipulation}
.igraph .ig-leg button.on{background:var(--exam-bg);color:var(--exam-ink);border-color:var(--exam-bg)}
.igraph canvas{display:block;width:100%;height:15.5rem;margin:.45rem 0 0;touch-action:pan-y;cursor:crosshair;background:var(--paper);border:1px solid var(--rule-soft)}
.pin .igraph{margin:0;border:0;padding:0;max-width:none;width:100%}
.pin .igraph canvas{height:13rem}
/* the GATE virtual scientific calculator (TCS iON layout) */
#gcalc{position:fixed;z-index:120;display:none;background:#ECEDEF;border:1px solid #8C939E;box-shadow:0 14px 40px rgba(0,0,0,.35);
  font-family:Arial,'Helvetica Neue',sans-serif;color:#111;user-select:none;-webkit-user-select:none;touch-action:manipulation;width:31rem;
  right:1.25rem;bottom:1.25rem}
#gcalc.show{display:block}
#gcalc .gc-title{display:flex;align-items:center;gap:.35rem;background:#2B5AA6;color:#fff;padding:.3rem .45rem .3rem .6rem;cursor:move;touch-action:none}
#gcalc .gc-title b{flex:1;font-size:.86rem;font-weight:700;letter-spacing:.02em}
#gcalc .gc-title button{border:1px solid rgba(255,255,255,.55);background:rgba(255,255,255,.12);color:#fff;font-size:.74rem;padding:.15rem .45rem;cursor:pointer}
#gcalc .gc-use{display:none}#gcalc.target .gc-use{display:inline-block}
#gcalc .gc-body{padding:.45rem}
#gcalc .gc-disp{background:#fff;border:1px solid #9AA1AB;padding:.25rem .45rem;margin-bottom:.4rem}
#gcalc .gc-expr{font-size:.78rem;color:#444;min-height:1.05rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;direction:rtl;text-align:right}
#gcalc .gc-expr bdi{direction:ltr;unicode-bidi:isolate}
#gcalc .gc-val{font-size:1.35rem;font-weight:700;text-align:right;min-height:1.7rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#gcalc .gc-row1{display:flex;align-items:center;gap:.3rem;margin-bottom:.35rem;flex-wrap:wrap}
#gcalc .gc-radio{display:flex;align-items:center;gap:.25rem;font-size:.78rem;border:0;background:none;padding:.1rem .25rem;cursor:pointer;color:#111}
#gcalc .gc-radio i{width:.8rem;height:.8rem;border:1.5px solid #555;border-radius:50%!important;display:inline-block;position:relative}
#gcalc .gc-radio.on i::after{content:'';position:absolute;inset:2px;background:#2B5AA6;border-radius:50%!important}
#gcalc .gc-m{font-size:.72rem;font-weight:700;color:#2B5AA6;visibility:hidden;margin-left:auto;padding:0 .2rem}
#gcalc .gc-m.on{visibility:visible}
#gcalc .gc-keys{display:grid;grid-template-columns:6fr 5fr;gap:.45rem}
#gcalc .gc-fn,#gcalc .gc-num{display:grid;gap:3px}
#gcalc .gc-fn{grid-template-columns:repeat(6,1fr)}
#gcalc .gc-num{grid-template-columns:repeat(5,1fr)}
#gcalc button.k{border:1px solid #A6ACB5;background:linear-gradient(#FDFDFD,#E3E5E8);color:#111;font:inherit;font-size:.74rem;padding:.42rem 0;
  min-height:1.95rem;cursor:pointer;line-height:1.05;white-space:nowrap}
#gcalc button.k:active{background:#D3D7DD}
#gcalc button.k sup,#gcalc button.k sub{font-size:.62em}
#gcalc .gc-num button.k{font-size:.86rem;font-weight:600}
#gcalc button.k.red{color:#fff;background:linear-gradient(#E0584A,#C23B2C);border-color:#9E2D21}
#gcalc button.k.eq{color:#fff;background:linear-gradient(#3FA35B,#2C8546);border-color:#226B37;grid-row:span 2}
#gcalc button.k.w2{grid-column:span 2}
#gcalc .gc-row1 button.k{min-height:1.6rem;padding:.2rem .45rem;font-size:.72rem}
@media (max-width:640px){
  #gcalc{left:0!important;right:0!important;top:auto!important;bottom:var(--navh)!important;width:100%}
  #gcalc .gc-title{cursor:default}
  #gcalc .gc-keys{grid-template-columns:1fr;gap:.3rem}
  #gcalc button.k{min-height:1.85rem;padding:.3rem 0;font-size:.7rem}
  #gcalc .gc-num button.k{font-size:.85rem;min-height:2.05rem}
}
/* ===== the phone layout ===== */
@media (max-width:640px){
  html{font-size:15px}
  body{font-size:.95rem;line-height:1.5}
  main#app{padding-left:.5rem!important;padding-right:.5rem!important}
  .masthead h1{font-size:1.45rem;padding:.45rem .65rem .6rem;margin-bottom:.7rem;border-bottom-width:4px}
  .masthead .kick{font-size:.62rem;padding:.2rem .5rem;margin-bottom:.4rem}
  .hero{max-height:9rem;overflow:hidden}
  .hero img{object-fit:cover;max-height:9rem;width:100%}
  .unit>.uh{padding:.5rem .6rem}
  .unit>.uh h3{font-size:.98rem;line-height:1.25}
  .unit>.uh h3 small{font-size:.66rem}
  .tunit>.th{padding:.45rem .55rem!important}
  .th h4{font-size:.93rem;line-height:1.25}
  .mod.has-open .unit.open .tunit.open>.tbody{padding:.2rem .5rem .8rem!important}
  .mod.has-open .unit.open>.ubody>.in>:not(.tunit):not(.tblwrap){margin-left:.4rem;margin-right:.4rem}
  p{margin:.45rem 0}
  .wg{margin:.6rem 0}
  .wg .wh{padding:.35rem .55rem}
  .wg .wb{padding:.4rem .55rem .55rem}
  .wg .opt{padding:.38rem .5rem;gap:.45rem;font-size:.93rem}
  .wg .opt .bub{width:1.35rem;height:1.35rem;font-size:.72rem}
  .note{padding:.5rem .6rem;margin:.6rem 0}
  .note .nh{font-size:.64rem}
  .note.card .nh{margin:0 -.6rem .35rem;padding:.32rem .6rem}
  .note.card ol{padding-left:1.05rem}
  .seerow{gap:.25rem .6rem}
  .seep{flex-basis:8rem}
  table.ref{font-size:.8rem;min-width:0}
  table.ref th,table.ref td{padding:.22rem .4rem}
  .cue{display:block;padding:.45rem .55rem}
  .cue>.cimg,.cue>.cimgs{float:left;width:5.8rem;margin:.1rem .6rem .3rem 0}
  .cue .ctext .dm,.cue .ctext .tblwrap{clear:left}
  .cue::after{content:'';display:block;clear:both}
  .fig{margin:.6rem auto}
  .fig.diagram img,.fig.photo img{max-height:15rem}
  .evalbar{padding:.55rem .6rem .65rem}
  .wrong{padding:.45rem .55rem .55rem}
  .igraph{padding:.4rem .45rem .5rem}
  .igraph canvas{height:13rem}
  h5{font-size:.88rem}
  .dm{font-size:.95em}
  #tsegs{padding:0 .5rem .35rem;gap:3px}
  .pin{font-size:.8rem}
}
""" + r"""
/* ===== Week 4, Day 1 parts ===== */
/* the GATE question as in the paper: caption and table are one block; the tables of a question side by side */
figure.tcap{margin:0;display:flex;flex-direction:column;align-items:center;flex:none}
figure.tcap figcaption{font-family:var(--f-b);font-weight:700;font-size:1em;margin:0 0 .15rem}
figure.tcap .tblwrap{margin:0!important;display:block}
.tblrow{display:flex;flex-wrap:wrap;gap:.4rem 1.4rem;align-items:flex-start;margin:.35rem 0 .45rem}
.wg.exam .tblrow{flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start;padding-bottom:2px}
.wg.exam .wb>p{margin:.3rem 0}
.wg.exam .wb>.dm{margin:.35rem 0}
.wg.exam .opts{gap:.3rem;margin-top:.35rem}
.wg.exam table.ref{min-width:0}
.wg.exam table.ref th,.wg.exam table.ref td{padding:.2rem .6rem;text-align:center}
/* the top bar: column switch, notes, timer */
.tbtn{display:inline-flex;align-items:center;gap:.3rem;border:1px solid var(--rule);background:var(--bench);color:var(--ink);height:2.1rem;padding:0 .5rem;cursor:pointer;font-family:var(--f-m);font-size:.78rem;touch-action:manipulation}
.tbtn svg{width:1.15rem;height:1.15rem;flex:none}
.tbtn.on{background:var(--navy);color:var(--on-navy);border-color:var(--navy)}
#timerbtn.run{background:var(--exam-bg);color:var(--exam-ink);border-color:var(--exam-bg)}
#timerbtn b{font-weight:700;font-variant-numeric:tabular-nums}
#timerbtn b:empty{display:none}
#laysw{display:none;border:1px solid var(--rule)}
#laysw button{border:0;background:var(--bench);color:var(--dim);width:2.1rem;height:2.1rem;cursor:pointer;display:grid;place-items:center}
#laysw button+button{border-left:1px solid var(--rule)}
#laysw button.on{background:var(--navy);color:var(--on-navy)}
#laysw svg{width:1.1rem;height:1.1rem}
.topwrap{gap:.4rem}
@media (min-width:1100px){#laysw{display:inline-flex}}
/* the side view (desktop) */
#side{display:none}
@media (min-width:1100px){
  body.lay-left main#app,body.lay-right main#app{margin-left:1rem!important;margin-right:auto!important}
  body.lay-right main#app{margin-left:auto!important;margin-right:1rem!important}
  body.lay-left #side,body.lay-right #side{display:flex;flex-direction:column;gap:.8rem;position:fixed;top:calc(var(--toph) + .6rem);bottom:calc(var(--navh) + .6rem);
    width:calc(100vw - min(50rem,calc(100vw - 2rem)) - 3.2rem);overflow-y:auto;overscroll-behavior:contain;z-index:60;padding:.1rem .2rem .6rem}
  body.lay-left #side{right:.9rem} body.lay-right #side{left:.9rem}
  body.lay-left #pins,body.lay-right #pins{display:none}
}
.sd-sec{border:1px solid var(--rule);background:var(--bench);padding:.55rem .65rem .65rem}
.sd-h{display:flex;align-items:center;gap:.5rem;font-family:var(--f-m);font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--blue);font-weight:700;margin:0 0 .45rem}
.sd-h small{font-family:var(--f-b);letter-spacing:0;text-transform:none;font-size:.85rem;color:var(--dim);font-weight:400;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.sd-empty{color:var(--faint);font-style:italic;margin:.2rem 0}
#side-pins{display:flex;flex-direction:column;gap:.55rem}
#side-pins:has(.pin) .sd-empty{display:none}
body.strip #pins{top:calc(var(--toph) + 12.5vh + .5rem)}
#side-pins .pin{position:static;width:auto;max-width:none;max-height:none;box-shadow:none;border:2px solid var(--navy)}
#side-pins .pin .pingrip{display:none}
#side-pins .pin .pinh{cursor:default}
#side-pins .pin .pinb{max-height:26rem}
/* notes */
.ntag{display:inline-flex;border:1px solid var(--rule)}
.ntag button{border:0;background:var(--paper);color:var(--dim);font-family:var(--f-m);font-size:.74rem;padding:.3rem .6rem;cursor:pointer;min-height:2rem;touch-action:manipulation}
.ntag button+button{border-left:1px solid var(--rule)}
.ntag button.on[data-ntag="createday"]{background:var(--navy);color:var(--on-navy)}
.ntag button.on[data-ntag="review"]{background:var(--exam-bg);color:var(--exam-ink)}
#note-in{display:block;width:100%;box-sizing:border-box;margin:.45rem 0;min-height:5.5rem;resize:vertical;border:1px solid var(--rule);background:var(--paper);color:var(--ink);
  font-family:var(--f-b);font-size:16px;line-height:1.4;padding:.45rem .55rem}
.nb-row{display:flex;flex-wrap:wrap;gap:.4rem;align-items:center}
.nb-st{flex:1;font-family:var(--f-m);font-size:.7rem;color:var(--faint);min-width:5rem}
#note-list{display:flex;flex-direction:column;gap:.4rem;margin-top:.6rem}
.nl-g{font-family:var(--f-d);font-weight:700;color:var(--blue);font-size:.92rem;margin:.35rem 0 0}
.nitem{display:flex;gap:.45rem;align-items:flex-start;border:1px solid var(--rule-soft);background:var(--paper);padding:.35rem .45rem;cursor:pointer}
.nitem.cur{border-color:var(--navy);box-shadow:inset 3px 0 0 var(--navy)}
.nitem .nt{flex:none;font-family:var(--f-m);font-size:.6rem;letter-spacing:.06em;text-transform:uppercase;padding:.12rem .35rem;color:#fff;background:var(--navy)}
.nitem .nt.review{background:var(--exam-bg)}
.nitem .nx{flex:1;min-width:0}
.nitem .nx p{margin:0;white-space:pre-wrap;word-break:break-word}
.nitem .nx small{display:block;color:var(--faint);font-size:.78rem}
.nitem .ndel{flex:none;border:0;background:none;color:var(--faint);cursor:pointer;font-size:.9rem;width:1.8rem;height:1.8rem}
/* the phone: the notes strip (one eighth of the screen) while a Reading topic is open; notes as a sheet */
#nstrip{display:none}
@media (max-width:1099px){
  body.strip #nstrip{display:flex;flex-direction:column;gap:.25rem;position:fixed;left:0;right:0;top:var(--toph);height:12.5vh;min-height:5.6rem;z-index:70;
    background:var(--bench);border-bottom:1px solid var(--rule);padding:.3rem .5rem;box-sizing:border-box}
  body.strip main#app{padding-top:calc(12.5vh + .2rem)}
  #nstrip .ns-row{display:flex;gap:.35rem;align-items:center}
  #nstrip input{flex:1;min-width:0;font-size:16px;font-family:var(--f-b);border:1px solid var(--rule);background:var(--paper);color:var(--ink);height:2.1rem;padding:0 .5rem}
  #nstrip .ntag button{padding:.25rem .45rem;min-height:2.1rem}
  #nstrip .ns-chips{display:flex;gap:.35rem;overflow-x:auto;overflow-y:hidden;flex:1;min-height:0;align-items:center;scrollbar-width:none}
  #nstrip .ns-chips::-webkit-scrollbar{display:none}
  #nstrip .chip{flex:none;max-width:14rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;border:1px solid var(--rule);background:var(--paper);font-size:.85rem;padding:.15rem .45rem;cursor:pointer}
  #nstrip .chip b{font-family:var(--f-m);font-size:.6rem;margin-right:.3rem;color:var(--blue)}
  #nstrip .chip.review b{color:rgb(var(--green-rgb))}
  #nstrip .chip.cur{border-color:var(--navy)}
  #nstrip .ns-empty{color:var(--faint);font-size:.82rem;font-style:italic}
  body.side-sheet #side{display:flex;flex-direction:column;gap:.7rem;position:fixed;left:0;right:0;top:var(--toph);bottom:var(--navh);z-index:110;overflow-y:auto;
    background:var(--void);padding:.6rem .6rem 1rem;overscroll-behavior:contain}
  body.side-sheet #side .sd-pins{display:none}
}
#notesbtn.on{background:var(--navy);color:var(--on-navy)}
/* the study timer */
#gtimer{position:fixed;z-index:121;display:none;right:1rem;top:calc(var(--toph) + .5rem);width:17rem;background:var(--bench);border:1px solid var(--navy);box-shadow:0 12px 34px rgba(0,0,0,.28)}
#gtimer.show{display:block}
#gtimer .gt-h{display:flex;align-items:center;background:var(--navy);color:var(--on-navy);padding:.3rem .45rem .3rem .65rem;cursor:move;touch-action:none}
#gtimer .gt-h b{flex:1;font-family:var(--f-m);font-size:.74rem;letter-spacing:.12em;text-transform:uppercase}
#gtimer .gt-h button{border:0;background:rgba(255,255,255,.15);color:var(--on-navy);width:1.8rem;height:1.6rem;cursor:pointer}
#gtimer .gt-b{padding:.7rem .8rem .8rem;text-align:center}
#gtimer .gt-t{font-family:var(--f-m);font-size:2.2rem;font-weight:700;font-variant-numeric:tabular-nums;color:var(--ink);letter-spacing:.02em}
#gtimer .gt-go{margin:.45rem 0 .3rem;width:100%;min-height:2.6rem;font-size:.9rem}
#gtimer .gt-go.stop{background:var(--coral);color:#fff;border-color:var(--coral)}
#gtimer .gt-day{font-family:var(--f-m);font-size:.74rem;color:var(--dim)}
@media (max-width:640px){#gtimer{left:.5rem;right:.5rem;width:auto}}
/* Settings > Sessions: a day view */
.sess-nav{display:flex;align-items:center;gap:.5rem;margin:.2rem 0 .5rem}
.sess-nav b{flex:1;text-align:center;font-family:var(--f-d);font-size:1.02rem}
.sess-nav button{min-width:2.4rem;min-height:2.2rem}
.sess-sum{font-family:var(--f-m);font-size:.76rem;color:var(--dim);margin:0 0 .5rem;text-align:center}
.sess-cal{position:relative;height:26rem;overflow-y:auto;border:1px solid var(--rule);background:var(--paper)}
.sess-grid{position:relative;height:calc(24 * 3rem);margin-left:3.3rem;border-left:1px solid var(--rule)}
.sess-hr{position:absolute;left:-3.3rem;right:0;height:0;border-top:1px solid var(--rule-soft)}
.sess-hr span{position:absolute;left:.3rem;top:-.55rem;font-family:var(--f-m);font-size:.66rem;color:var(--faint);background:var(--paper);padding:0 .15rem}
.sess-ev{position:absolute;left:.3rem;right:.4rem;background:rgba(var(--teal-rgb),.22);border:1px solid var(--teal);border-left:4px solid var(--teal);
  padding:.1rem .4rem;font-family:var(--f-m);font-size:.68rem;color:var(--ink);overflow:hidden;min-height:1.1rem;box-sizing:border-box}
.sess-ev.live{background:rgba(var(--coral-rgb),.18);border-color:var(--coral)}
.sess-now{position:absolute;left:0;right:0;border-top:2px solid var(--coral)}
.sess-now::before{content:'';position:absolute;left:-5px;top:-5px;width:8px;height:8px;background:var(--coral);border-radius:50%!important}
/* ===== Week 4, Day 2 ===== */
/* Martian Mono is a wide face: labels a step smaller */
.wg .wh .tag,.note .nh,.sd-h,.evalbar .evh,.wrong .wl-lab,.set-card h3{font-size:.62rem;letter-spacing:.05em}
.btn,.tbtn,.ntag button,.seg button{font-size:.7rem;letter-spacing:0}
#nav button span{font-size:.6rem;letter-spacing:0}
.brand{font-size:.98rem}
.ex pre,.ex textarea{font-size:.74rem}
/* index cards: a small folder tab on the top left edge */
.wg.check,.wg.prac,.note.see,.note.look,.note.card,.igraph,.ex{position:relative;border:1px solid var(--rule);margin-top:1.35rem}
.wg.check,.wg.prac{border-top:1.5px solid var(--navy)}
.note.see{border-top:1.5px solid var(--teal)} .note.look{border-top:1.5px solid rgb(var(--amber-rgb))} .note.card{border:1.5px solid var(--navy);overflow:visible}
.igraph{border-top:1.5px solid var(--teal)}
.wg.check::before,.wg.prac::before,.note.see::before,.note.look::before,.note.card::before,.igraph::before,.ex::before{content:'';position:absolute;left:-1px;top:-.5rem;
  width:1.9rem;height:.5rem;background:var(--teal);border:1px solid var(--navy);border-bottom:0;box-sizing:border-box}
.wg.prac::before{background:var(--mustard)} .note.look::before{background:var(--navy-hi)} .note.card::before,.ex::before{background:var(--navy)}
.wg.twin::before,.pin .igraph::before,.wrong .ex::before{display:none}
.note.look{border-left:1px solid var(--rule)} .note.see{border-left:1px solid var(--rule)}
.unit>.uh{border-left:6px solid var(--teal)}
.wg.exam{outline:0;border:1px solid var(--exam-rule)}
.cue{border-left:3px solid var(--teal)}
.btn.primary{background:rgb(var(--red-rgb));color:var(--on-accent);border-color:transparent}
/* a term with a definition: tap it to put it into the notes */
b.term.tt{cursor:pointer;text-decoration:underline dotted 1.5px;text-underline-offset:3px;touch-action:manipulation}
b.term.tt.in{text-decoration-style:solid}
/* twins: hidden at home, shown inside a wrong-answer card */
.twinhome{display:none}
.wrong>.wg.twin{margin:.7rem 0 .1rem;border:1.5px solid var(--mustard);background:var(--bench)}
.wrong>.wg.twin .wh .tag{background:rgb(var(--mustard-rgb));color:var(--on-accent);padding:.12rem .5rem}
.wg.twin:not(.graded) details.reveal{display:none!important}
.wg.twin.graded details.reveal{display:block!important}
.twinbar{display:flex;gap:.45rem;flex-wrap:wrap;margin-top:.5rem}
/* Python boxes can be edited and reset */
.ex textarea{display:block;width:100%;box-sizing:border-box;border:0;border-top:2px solid var(--mustard);background:var(--bench);color:var(--ink);padding:.6rem .8rem;
  font-family:var(--f-m);line-height:1.55;tab-size:4;white-space:pre;overflow:auto;resize:vertical}
.ex .exh{flex-wrap:wrap}
@media (max-width:1099px){.ex textarea{font-size:16px}}
/* pins in the side view: small ones side by side, then the next row */
#side-pins{flex-direction:row;flex-wrap:wrap;align-items:flex-start}
#side-pins .pin{flex:0 1 auto;width:auto;max-width:100%;min-width:9rem}
#side-pins .pin.gpin{flex:1 1 100%;width:100%}
#side-pins .sd-empty{flex:1 1 100%}
#side-pins .pin .pinh{contain:inline-size}   /* the title never makes a small pin wide */
#side-pins .pin .pinb .cimg{max-width:9.5rem}
@media(max-width:700px){.pin:not(.sized){max-height:56vh}}   /* a new pin leaves room to read under it; the grip makes it larger */
/* titles and table heads hold maths (ax² + bx + c, x): never in capitals */
.note .nh,table.ref th,table.ref.cards td::before,.pin .pinh span{text-transform:none;letter-spacing:.02em;font-size:.76rem}
table.ref.cards td::before{font-family:var(--f-b);font-size:.74rem;letter-spacing:0}
/* notes: sort, place, terms */
.nl-top{display:flex;align-items:center;gap:.5rem;margin:.7rem 0 .1rem}
.nl-top b{flex:1;font-family:var(--f-m);font-size:.66rem;letter-spacing:.05em;text-transform:uppercase;color:var(--dim)}
.nl-top select{font-family:var(--f-b);font-size:16px;border:1px solid var(--rule);background:var(--paper);color:var(--ink);min-height:2.2rem;padding:0 .4rem}
.nitem .npos{display:block;border:0;background:none;color:rgb(var(--green-rgb));font:inherit;font-size:.78rem;text-align:left;padding:.2rem 0 0;cursor:pointer;text-decoration:underline;text-underline-offset:2px}
.nitem .nt.term{background:rgb(var(--mustard-rgb));color:var(--on-accent)}
.nitem .ndef{cursor:text;touch-action:manipulation}
.nitem textarea{display:block;width:100%;box-sizing:border-box;min-height:4.5rem;font-family:var(--f-b);font-size:16px;border:1px solid var(--teal);background:var(--bench);color:var(--ink);padding:.35rem .45rem}
.nitem .nreset{margin-top:.3rem;min-height:2rem}
#nstrip .chip.term b{color:rgb(var(--mustard-rgb))}
/* Settings > Progress and forecast */
.prog-line{margin:.1rem 0 .5rem}
.prog-line b{font-family:var(--f-b);font-size:1.35rem;color:var(--ink)}
.prog-plot{position:relative;background:var(--bench);border:1px solid var(--rule-soft);touch-action:pan-y}
.prog-plot svg{display:block;width:100%;height:auto;overflow:visible}
.prog-plot text{font-family:var(--f-b);font-size:11px;fill:var(--dim)}
.prog-plot .gl{stroke:var(--rule-soft);stroke-width:1;fill:none} .prog-plot .ax{stroke:var(--rule);stroke-width:1;fill:none}
.prog-plot .m{stroke:var(--teal);stroke-width:2;fill:none;stroke-linejoin:round} .prog-plot .f{stroke:var(--mustard);stroke-width:2;fill:none;stroke-dasharray:6 5}
.prog-plot .pt{fill:var(--teal);stroke:var(--bench);stroke-width:2} .prog-plot .pf{fill:var(--mustard);stroke:var(--bench);stroke-width:2}
.prog-plot .xh{stroke:var(--faint);stroke-width:1}
.prog-tip{position:absolute;pointer-events:none;background:var(--navy);color:var(--on-navy);font-size:.78rem;padding:.25rem .5rem;white-space:nowrap;transform:translate(-50%,-130%)}
.prog-leg{display:flex;gap:1.1rem;flex-wrap:wrap;font-size:.82rem;color:var(--dim);margin:.1rem 0 .4rem}
.prog-leg i{display:inline-block;width:1.4rem;height:0;border-top:2px solid var(--teal);vertical-align:middle;margin-right:.35rem}
.prog-leg i.f{border-top:2px dashed var(--mustard)}
#progcard details{margin-top:.5rem} #progcard summary{cursor:pointer;color:var(--dim);font-size:.85rem}
#progcard .tblwrap{max-height:14rem;overflow:auto}
"""

# ------------------------------------------------------------------ the logo (an icon of the day's theme)
# A prussian-blue plate: an isometric walkway between two copper end posts, with a flag on the right post. Both ends
# belong to the set, and the highest place is an end.
ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" fill="#0B3C6B"/>
<path d="M16 41 L46 24 L52 27.5 L22 44.5 Z" fill="#F6DDB0"/>
<path d="M22 44.5 L52 27.5 L52 32 L22 49 Z" fill="#6DB6E6"/>
<path d="M27 38.2 l6 3.5 M34 34.2 l6 3.5" stroke="#0B3C6B" stroke-width="1.3"/>
<path d="M8 34 L15 30 L22 34 L22 50 L15 54 L8 50 Z" fill="#C4570F"/>
<path d="M8 34 L15 30 L22 34 L15 38 Z" fill="#F4A268"/>
<path d="M15 38 L22 34 L22 50 L15 54 Z" fill="#E2701F"/>
<path d="M43 23 L50 19 L57 23 L57 36 L50 40 L43 36 Z" fill="#C4570F"/>
<path d="M43 23 L50 19 L57 23 L50 27 Z" fill="#F4A268"/>
<path d="M50 27 L57 23 L57 36 L50 40 Z" fill="#E2701F"/>
<path d="M50 23 L50 7" stroke="#F6DDB0" stroke-width="2.2"/>
<path d="M49 7 L37 11 L49 15.5 Z" fill="#F6DDB0"/>
</svg>"""


def write_icons():
    (OUTDIR / "icon.svg").write_text(ICON_SVG)
    for size, name, pad in ((192, "icon-192.png", 0), (512, "icon-512.png", 0),
                            (192, "icon-maskable-192.png", 1), (512, "icon-maskable-512.png", 1)):
        out = OUTDIR / name
        if pad:
            subprocess.run(["magick", "-background", "#0B3C6B", "-density", "600", str(OUTDIR / "icon.svg"),
                            "-resize", "%dx%d" % (int(size * .8), int(size * .8)), "-gravity", "center",
                            "-extent", "%dx%d" % (size, size), str(out)], check=True)
        else:
            subprocess.run(["magick", "-background", "none", "-density", "600", str(OUTDIR / "icon.svg"),
                            "-resize", "%dx%d" % (size, size), str(out)], check=True)


# ------------------------------------------------------------------ scripts
# Declarations here come later in the same IIFE as the review's own, so they replace pick(), restoreIn(),
# gradeMulti(), gradeNat(), fill(), paint(), openCalc() and closeCalc().
DAY_JS = ((DAY / "reader_day.js").read_text().replace("__DAYLABEL__", DAYLABEL).replace("__DAYNAME__", DAYNAME)
          .replace("__BRAND__", BRAND))


def day_js():
    """The day's script with the term definitions (known only after the readings are read)."""
    if DAY_JS.count("__TERMS__") != 1:
        sys.exit("reader_day.js: __TERMS__ is missing")
    return DAY_JS.replace("__TERMS__", json.dumps(TERMS, ensure_ascii=False).replace("</", "<\\/"))

LAY_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="4" width="19" height="16" fill="none" stroke="currentColor" stroke-width="1.6"/>'
            '<rect x="%s" y="6.5" width="8" height="11" fill="currentColor"/></svg>')
TOP_TOOLS = (
    '<div id="laysw" role="group" aria-label="Reading column">'
    '<button type="button" data-lay="left" title="Column at the left, side view at the right">%s</button>'
    '<button type="button" data-lay="centre" title="Column in the centre">%s</button>'
    '<button type="button" data-lay="right" title="Column at the right, side view at the left">%s</button></div>'
    '<button type="button" class="tbtn" id="notesbtn" title="Notes" aria-label="Notes"><svg viewBox="0 0 24 24" aria-hidden="true">'
    '<path d="M4 20h4l10.5-10.5-4-4L4 16v4zM13.5 7l4 4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg></button>'
    '<button type="button" class="tbtn" id="timerbtn" title="Study timer" aria-label="Study timer"><svg viewBox="0 0 24 24" aria-hidden="true">'
    '<circle cx="12" cy="13.5" r="7.5" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M12 13.5V9.5M10 2.8h4M18.2 6.6l1.4-1.4" '
    'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="square"/></svg><b id="timert"></b></button>'
) % (LAY_ICON % "4.5", LAY_ICON % "8", LAY_ICON % "11.5")
SESS_CARD = (
    '<div class="set-card" id="sesscard">\n    <h3>Sessions</h3>\n'
    '    <div class="sess-nav"><button type="button" class="btn" data-sday="-1" aria-label="Previous day">‹</button><b id="sess-date"></b>'
    '<button type="button" class="btn" data-sday="1" aria-label="Next day">›</button></div>\n'
    '    <p class="sess-sum" id="sess-sum"></p>\n    <div class="sess-cal" id="sess-cal"></div>\n   </div>\n   ')


PROG_CARD = (
    '<div class="set-card" id="progcard">\n    <h3>Progress and forecast</h3>\n    <p class="prog-line" id="prog-line"></p>\n'
    '    <div class="prog-leg"><span><i></i>Topics done</span><span><i class="f"></i>Forecast</span></div>\n'
    '    <div class="prog-plot" id="prog-plot"></div>\n    <details><summary>The numbers</summary><div id="prog-table"></div></details>\n   </div>\n   ')


def patch_page():
    """Point the review page template at this day: brand and logo, headline, storage, sync path, theme,
    the Day 4 scripts; no OMR practice tab, no study-mode and topic settings, no old calculator."""
    old_fonts = re.search(r'href="(https://fonts\.googleapis\.com/css2[^"]*)"', BRH.TEMPLATE)[1]
    old_calc = re.search(r'<div id="calc-dock".*?\n</div>\n(?=<div id="lb")', BRH.TEMPLATE, re.S)[0]
    logo = '<img class="logo" src="icon.svg" alt="" width="28" height="28">'
    reps = [
        (BRH.TEMPLATE, "TEMPLATE", [
            ("localStorage.getItem('w2rev_v1'", "localStorage.getItem('%s'" % STORE_KEY),
            ("<h1>Week 2 <em>Review</em></h1>",
             '<p class="kick">GATE DA · today</p><h1>Week 4 · <em>Day 2</em></h1>'),
            ('<button class="iconbtn" id="calcbtn"', TOP_TOOLS + '<button class="iconbtn" id="calcbtn"'),
            ('<div class="set-card">\n    <h3>Cloud sync &amp; app</h3>', PROG_CARD + SESS_CARD + '<div class="set-card">\n    <h3>Cloud sync &amp; app</h3>'),
            ('<span class="brand" id="brand"><span>', '<span class="brand" id="brand">%s<span>' % logo),
            ('<button data-view="practice">', '<button data-view="practice" hidden>'),
            ('<div class="set-card">\n    <h3>Study mode</h3>', '<div class="set-card" hidden>\n    <h3>Study mode</h3>'),
            ('<div class="set-row"><span>Topics</span>', '<div class="set-row" hidden><span>Topics</span>'),
            (old_fonts, FONTS),
            ('<meta name="theme-color" content="#F3EEE5"', '<meta name="theme-color" content="%s"' % LIGHT_BAR),
            ("dark?'#111013':'#F3EEE5'", "dark?'%s':'%s'" % (DARK_BAR, LIGHT_BAR)),
            (old_calc, ""),
        ]),
        (BRH.JS, "JS", [
            ("var KEY='w2rev_v1';", "var KEY='%s';" % STORE_KEY),
            ("/gate_week2_review/universal.json", "/%s/universal.json" % CLOUD_PATH),
            ("dark?'#111013':'#F3EEE5'", "dark?'%s':'%s'" % (DARK_BAR, LIGHT_BAR)),
            ("/* ---------------- cue cards (Leitner", day_js() + "/* ---------------- cue cards (Leitner"),
        ]),
    ]
    for src, name, pairs in reps:
        for a, b in pairs:
            if src.count(a) != 1:
                sys.exit("%s: expected one '%s', found %d" % (name, a[:50], src.count(a)))
            src = src.replace(a, b)
        setattr(BRH, name, src)
    BRH.CSS = BRH.CSS + THEME_CSS + EXTRA_CSS
    # the review page links a favicon? keep the day's own
    BRH.TEMPLATE = BRH.TEMPLATE.replace('<link rel="manifest" href="manifest.webmanifest">',
                                        '<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" href="icon.svg" type="image/svg+xml">', 1)


MANIFEST = """{
  "id": "%(scope)s",
  "name": "GATE Today · Week 4 Day 2",
  "short_name": "GATE Today",
  "description": "Interactive GATE DA reading for Week 4, Day 2: extremes on a closed interval, inversions and insertion sort, random subsets, and the largest value on the unit sphere.",
  "start_url": "%(scope)s",
  "scope": "%(scope)s",
  "display": "standalone",
  "background_color": "#E4EEF4",
  "theme_color": "#0B3C6B",
  "icons": [
    { "src": "icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any" },
    { "src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any" },
    { "src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any" },
    { "src": "icon-maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable" },
    { "src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ],
  "shortcuts": [
    { "name": "Read", "url": "%(scope)s#read" },
    { "name": "Cue cards", "url": "%(scope)s#cards" },
    { "name": "Saved for later", "url": "%(scope)s#saved" }
  ]
}
"""


def write_shell():
    (OUTDIR / "manifest.webmanifest").write_text(MANIFEST % dict(scope=SCOPE))
    sw = (REVIEW / "sw.js").read_text()
    sw = re.sub(r"var VERSION = 'w2rev-gate-v\d+';", "var VERSION = 'w2rev-gate-v3';", sw)
    for a, b in (("Week 2 Review app shell service worker (scoped to /review/gate/)",
                  "GATE Today app shell service worker (scoped to %s)" % SCOPE),
                 ("var VERSION = 'w2rev-gate-v3';", "var VERSION = '%s';" % SW_VERSION),
                 ("k.indexOf('w2rev-gate-') === 0", "k.indexOf('gate-today-') === 0")):
        if sw.count(a) != 1:
            sys.exit("sw.js: expected one '%s'" % a)
        sw = sw.replace(a, b)
    (OUTDIR / "sw.js").write_text(sw)
    write_icons()


def main():
    OUTDIR.mkdir(exist_ok=True)
    unique_keys()
    bad = verify_keys.check()
    if bad:
        sys.exit("answer keys that do not agree with the worked-out answers:\n  " + "\n  ".join(bad))
    mine = [re.sub(r"\W", "", k) for _, k, _ in answer_keys()]
    if mine != verify_keys.exam_keys():
        sys.exit("index.md: GATE keys %s, worked out %s" % (mine, verify_keys.exam_keys()))
    SOURCES[PART_ID], total = day_source()
    BR.parse_source = parse_source
    BRH.HERE = DAY
    BRH.OUT = OUTDIR / "index.html"
    BRH.BRAND = BRAND
    BRH.PARTS = [PART_ID]
    BRH.Book = DayBook
    patch_page()
    errs = []
    old_render = BRH.render_math

    def render_math(items):
        svgs, defs = old_render(items)
        errs.extend(i for i, s in enumerate(svgs) if s is None)
        return svgs, defs
    BRH.render_math = render_math
    BRH.main()
    write_shell()
    if errs:
        sys.exit("%d formulas failed to render (see TeX errors above)" % len(errs))
    print("checks in the readings:", total, " each with a twin; terms with a definition:", len(TERMS))


if __name__ == "__main__":
    main()
