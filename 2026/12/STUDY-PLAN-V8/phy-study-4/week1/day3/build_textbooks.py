"""Build both editions of the Week 1, Day 3 textbook (Semester IV) from the index, exam HTML and reading notes.

Two headings per course: the rest of Electrodynamics I Unit 2 and the start of Unit 3, Mechanics II Units 4-5,
and the rest of Modern Physics Unit 3.
6 past-paper questions plus 2 original model questions (8 merged questions in all).
Writes day3_textbook.pdf (single column) and day3_textbook_adapt.pdf (two columns) in this folder.

Run with Python, beautifulsoup4, mistune, PyMuPDF, Pillow, numpy and XeLaTeX installed.
"""
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
import os
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from urllib.parse import unquote

from bs4 import BeautifulSoup, Comment, NavigableString
import fitz
import mistune
from PIL import Image, ImageOps

from figlabels import CROP, CROPBOX, LABELS, PANELS, SHEETS
from plots import COLOURS, SCHEMATICS, tikz
from models import MODELS

INSET = 0.04
COLORS = {"ink": "ink", "rust": "warmdeep", "blue": "accent", "white": "white"}
PRACTICE_PER_PYQ = 1
MERGED_COUNT = 8
PAPER_COUNT = 6
MODEL_COUNT = 2
PAPER = r"(?:[CD] \d+|Model)"
NAME = "day3_textbook"
COURSES = {
    "Electrodynamics I": "Electrodynamics I · Module 1, Units 2–3",
    "Mechanics II": "Mechanics II · Module 1, Units 4–5",
    "Modern Physics": "Modern Physics · Module 1, Unit 3",
}


DAY = Path(__file__).resolve().parent
OUT = DAY
DESIGNS = DAY / "textbook-designs"
MARKDOWN = mistune.create_markdown(renderer="ast", plugins=["math", "table"])
LATEX = {
    "\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "%": r"\%",
    "$": r"\$", "&": r"\&", "#": r"\#", "_": r"\_", "^": r"\textasciicircum{}",
    "~": r"\textasciitilde{}", "−": r"\ensuremath{-}", "×": r"\ensuremath{\times}",
    "′": r"\ensuremath{^\prime}", "’": "’", "∆": r"\ensuremath{\Delta}",
    "Ω": r"\ensuremath{\Omega}", "Ω": r"\ensuremath{\Omega}",
    "β": r"\ensuremath{\beta}", "γ": r"\ensuremath{\gamma}", "α": r"\ensuremath{\alpha}",
    "μ": r"\ensuremath{\mu}", "π": r"\ensuremath{\pi}", "ε": r"\ensuremath{\varepsilon}",
    "°": r"\ensuremath{{}^\circ}", "ä": "ä", "²": r"\textsuperscript{2}", "³": r"\textsuperscript{3}",
}


@dataclass
class ExamQuestion:
    paper: str
    number: str
    page: int
    fragments: list
    date: str
    group: str = ""


@dataclass
class Reading:
    title: str
    subject: str
    groups: list[str]
    notes: str

    @property
    def course(self):
        return COURSES[self.subject]


def escape(text):
    return "".join(LATEX.get(char, char) for char in text)


def parse_paper(source):
    """Map question number to (page, text fragments) for both layouts used by the exam HTML."""
    found, current = {}, None
    for page, sheet in enumerate(source.select(".paper-page"), 1):
        for row in sheet.select(".q-row, tr"):
            identifier = row.select_one(".q-num-cell, .qno") if row.name == "tr" else row.select_one(".q-num")
            if identifier is None:
                continue
            if row.name == "tr":
                parts = [cell for cell in row.find_all("td", recursive=False) if cell is not identifier]
            else:
                parts = [part for part in [row.select_one(".q-text")] if part]
            if not parts:
                continue
            number = identifier.get_text(strip=True).rstrip(".")
            if number:
                current = number
                found[number] = (page, list(parts))
            elif current is not None:
                found[current][1].extend(parts)
    return found


MONTH = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
MONTHS = rf"(?:{MONTH}/)?{MONTH} 20\d\d"


def read_questions():
    """Return {group: [questions]} in index order."""
    index = (DAY / "index.md").read_text(encoding="utf-8")
    papers, dates = {}, {}
    for code, href in re.findall(rf"\[({PAPER})\]\(([^)]+\.html)\)", index):
        source = BeautifulSoup((DAY / unquote(href)).read_text(encoding="utf-8"), "html.parser")
        papers[code] = parse_paper(source)
        dates[code] = re.search(rf"\(({MONTHS})[,)]", source.title.get_text())[1]
    groups = {}
    for course, table in re.findall(r"^### ([^·\n]+) · \d+ merged questions\n(.*?)(?=^### |^## |\Z)", index, re.M | re.S):
        for group, paper, number, page in re.findall(
            rf"^\| (\w+) \| [\d—]+ \| ({PAPER}) · Q\.(\d+) · p\. (\d+) \|", table, re.M
        ):
            if paper == "Model":
                groups.setdefault(group, []).append(ExamQuestion(paper, number, 0, [], "Model question", group))
                continue
            located = papers.get(paper, {}).get(number)
            if located is None or located[0] != int(page):
                raise ValueError(f"Could not locate {paper} Q.{number} on page {page}")
            groups.setdefault(group, []).append(ExamQuestion(paper, number, int(page), located[1], dates[paper], group))
    return groups


def read_readings():
    document = (DAY / "readings.md").read_text(encoding="utf-8")
    readings = []
    for section in re.split(r"^## ", document, flags=re.M)[1:]:
        title, rest = section.split("\n", 1)
        mapping, notes = rest.strip().split("\n", 1)
        subject, groups = re.fullmatch(r"@ ([^:]+): (.+)", mapping.strip()).groups()
        readings.append(Reading(title, subject, [group.strip() for group in groups.split(",")], notes.strip()))
    return readings


def svg_pdf(svg, destination):
    """Convert an exam SVG to PDF. rsvg-convert lays out anchored text with tspans correctly."""
    if "xmlns=" not in svg[:300]:
        svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    if shutil.which("rsvg-convert"):
        subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(destination)], input=svg.encode("utf-8"), check=True)
        return
    with fitz.open("svg", svg.encode("utf-8")) as document:
        destination.write_bytes(document.convert_to_pdf())


def latex_text(text):
    """Retain math fragments already present in the source papers."""
    pattern = r"(\\\(.*?\\\)|\\\[.*?\\\]|\$[^$]+\$)"
    result = []
    for part in re.split(pattern, text, flags=re.S):
        if part.startswith(r"\(") and part.endswith(r"\)"):
            result.append("$" + part[2:-2] + "$")
        elif part.startswith(r"\[") and part.endswith(r"\]"):
            result.append(r"\(" + part[2:-2] + r"\)")
        elif part.startswith("$") and part.endswith("$"):
            result.append(part)
        else:
            result.append(escape(re.sub(r"\s+", " ", part)))
    return "".join(result)


def convert_exam(node, build_dir, image_name):
    if isinstance(node, Comment):
        return ""
    if isinstance(node, NavigableString):
        return latex_text(str(node))
    if node.name == "svg":
        target = build_dir / f"{image_name}.pdf"
        svg_pdf(str(node), target)
        return (r"\par\smallskip\centerline{\includegraphics[width=.77\linewidth,height=40mm,keepaspectratio]{"
                + target.name + r"}}\smallskip" + "\n")
    if node.name == "img":
        raise ValueError(f"Unexpected image source in {image_name}")
    if node.name == "br":
        return r"\par " + "\n"
    classes = set(node.get("class", []))
    if "nuc" in classes:  # stacked mass number over atomic number, drawn with CSS in the paper
        mass, atomic = (part.get_text(strip=True) for part in node.find_all("span", recursive=False))
        return r"\ensuremath{{}^{" + mass + "}_{" + atomic + "}}"
    if "blank" in classes:
        return r"\rule{1.7em}{.25pt}"
    body = "".join(convert_exam(child, build_dir, image_name) for child in node.children)
    if node.name == "sub":
        return r"\textsubscript{" + body.strip() + "}"
    if node.name == "sup":
        return r"\textsuperscript{" + body.strip() + "}"
    if node.name in {"b", "strong"}:
        return r"\textbf{" + body.strip() + "}"
    if node.name in {"i", "em"}:
        return r"\textit{" + body.strip() + "}"
    if node.name in {"div", "p", "li", "tr"} and body.strip():
        return "\n" + body.strip() + r"\par " + "\n"
    if node.name in {"td", "th"}:
        return body + r"\quad "
    return body


def wording(question):
    text = " ".join(fragment.get_text(" ") for fragment in question.fragments)
    return re.sub(r"[^a-z0-9]", "", text.lower())


def question_tex(number, group, build_dir):
    """Day-book merge: print the first question in full, then the similar ones under it, each with its date."""
    def body(question):
        if question.paper == "Model":
            return MODELS[group_name]
        name = f"exam-{question.paper.replace(' ', '')}-q{question.number}"
        return re.sub(r"(\\par\s*)+$", "", "".join(convert_exam(fragment, build_dir, name)
                                                   for fragment in question.fragments).strip())

    first, *others = group
    group_name = first.group
    content = body(first) + r"\PaperDate{" + first.date + "}"
    if others:
        seen = {wording(first)}
        content += r"\par\AlsoAsked "
        for question in others:
            text = r"\textit{same wording}" if wording(question) in seen else body(question)
            content += r"\Also{" + text + "}{" + question.date + "}"
            seen.add(wording(question))
    return r"\Exam{" + str(number) + "}{" + content + "}\n"


def questions_tex(groups, build_dir):
    return "".join(question_tex(number, group, build_dir) for number, group in enumerate(groups, 1))


def fragments(tokens, bold=r"\DefTerm"):
    output = []
    for token in tokens:
        kind = token["type"]
        inner = fragments(token.get("children", []), bold)
        if kind == "text":
            output.append(escape(token["raw"]))
        elif kind == "inline_math":
            output.append(r"\(" + token["raw"] + r"\)")
        elif kind == "block_math":  # join the display to the paragraph above, so no empty line opens it
            while output and not output[-1].strip():
                output.pop()  # blank-line tokens between the paragraph and the display
            if output and output[-1].endswith("\n\n") and not output[-1].rstrip().endswith(("}", "]")):
                output[-1] = output[-1].rstrip("\n") + "\n"
            elif output and not output[-1].endswith("\n"):
                output.append("\n\n")
            output.append(r"\[" + token["raw"] + r"\]" + "\n\n")
        elif kind == "strong":
            step = re.sub(r"\\\(.*?\\\)", "", inner).rstrip().endswith(".")  # run-in step names such as "Derivation."
            output.append((r"\KeyTerm" if step and bold == r"\DefTerm" else bold) + "{" + inner + "}")
        elif kind == "emphasis":
            output.append(r"\textit{" + inner + "}")
        elif kind == "heading" and token["attrs"]["level"] == 3:
            output.append(r"\ReaderHeading{" + inner + "}\n")
        elif kind == "heading" and token["attrs"]["level"] == 4:
            output.append(r"\SubHeading{" + inner + "}\n")
        elif kind in {"paragraph", "list_item"}:
            output.append(inner + "\n\n")
        elif kind == "block_text":
            output.append(inner)
        elif kind == "list":
            environment = "enumerate" if token["attrs"]["ordered"] else "itemize"
            start = token["attrs"].get("start") or 1
            output.append("\\begin{" + environment + "}" + (f"[start={start}]" if environment == "enumerate" and start != 1 else "") + "\n")
            output.extend(r"\item " + fragments(item["children"], bold) + "\n" for item in token["children"])
            output.append("\\end{" + environment + "}\n")
        elif kind == "table":
            head, *body = token["children"]
            rows = [head["children"]] + [row["children"] for part in body for row in part["children"]]
            lines = [" & ".join(fragments(cell["children"]) for cell in row) + r" \\" for row in rows]
            lines[0] = r"\sffamily\bfseries " + lines[0].replace(" & ", r" & \sffamily\bfseries ")
            cells = [[fragments(cell["children"]) for cell in row] for row in rows]
            def width(text):  # rough printed length: math counts at half its source length
                return len(re.sub(r"\\\((.*?)\\\)", lambda m: "x" * (len(m[1]) // 2), text))
            longest = [max(21, *(width(row[j]) for row in cells)) for j in range(len(rows[0]))]
            if sum(max(width(row[j]) for row in cells[1:]) for j in range(len(rows[0]))) > 46:  # wrap long text columns, widths in proportion to their longest cell
                spec = "".join(r">{\raggedright\arraybackslash}p{" + f"{0.92 * n / sum(longest):.3f}" + r"\linewidth}" for n in longest)
            else:
                spec = "c" * len(rows[0])
            size = r"\footnotesize\setlength{\tabcolsep}{3pt}" if len(rows[0]) >= 5 else r"\ifcompact\footnotesize\else\small\fi"
            output.append("\n\\par\\smallskip{\\centering" + size + "\\arrayrulecolor{warm}\\begin{adjustbox}{max width=\\linewidth}\\begin{tabular}{" + spec + "}\\toprule\n"
                          + lines[0] + r"\midrule" + "\n" + "\n".join(lines[1:]) + "\n" + r"\bottomrule\end{tabular}\end{adjustbox}\par}\smallskip" + "\n")
        elif kind in {"table_head", "table_body", "table_row", "table_cell"}:
            output.append(inner)  # only reached while the table branch collects its cells
        elif kind == "linebreak":
            output.append(r"\newline ")
        elif kind in {"softbreak", "blank_line"}:
            output.append(" ")
        else:
            raise ValueError(f"Unsupported Markdown token: {token}")
    return "".join(output)


NOTE = re.compile(
    r"^(?:@ just\n(?P<just>.*?)\n@ end"
    r"|@ card\n(?P<card>.*?)\n@ end"
    r"|@ (?P<kind>cue|example|figure|point|wide) (?P<name>[\w-]+) \| (?P<prose>[^\n]+)(?P<checks>(?:\n@ check \| [^\n]+)*))$",
    re.M | re.S)


def notes_tex(notes):
    """Return the LaTeX for one reading and the number of check questions in it."""
    output = []
    previous_end = 0
    checks = 0
    if re.search(r"^@ check", NOTE.sub("", notes), re.M):
        raise ValueError("A check question must follow a cue or an example")
    for match in NOTE.finditer(notes):
        output.append(fragments(MARKDOWN(notes[previous_end:match.start()])))
        previous_end = match.end()
        if match["just"] is not None:
            output.append(r"\JustLook{" + fragments(MARKDOWN(match["just"])).strip() + "}\n")
            continue
        if match["card"] is not None:
            output.append(r"\SummaryCard{" + fragments(MARKDOWN(match["card"]), r"\KeyTerm").strip() + "}\n")
            continue
        kind, diagram, prose = match["kind"], match["name"], match["prose"]
        bold = {"point": {"check": r"\WarnTerm", "method": r"\KeyTerm", "seeit": r"\KeyTerm"}.get(diagram, r"\DefTerm")}.get(kind, r"\DefTerm")
        text = fragments(MARKDOWN(prose), bold).strip()
        for question in re.findall(r"^@ check \| (.+)$", match["checks"], re.M):
            checks += 1
            text += r"\CheckQ{" + str(checks) + "}{" + fragments(MARKDOWN(question)).strip() + "}"
        if kind == "cue" and not match["checks"]:
            raise ValueError(f"Cue {diagram} has no check question")
        if kind == "example" and not match["checks"]:
            raise ValueError(f"Example {diagram} has no check question")
        if kind == "point":
            output.append(r"\StudyPoint{" + diagram + "}{" + text + "}\n")
        elif kind == "wide":
            macro = r"\SchematicFigure{" if diagram in SCHEMATICS else r"\WideFigure{"
            output.append(macro + diagram + "}{" + text + "}\n")
        else:
            if kind in {"cue", "example"}:
                kind = "panel" + kind
            output.append(r"\Illustration{" + kind + "}{" + diagram + "}{" + text + "}\n")
    output.append(fragments(MARKDOWN(notes[previous_end:])))
    return "".join(output), checks


def used_figures(readings):
    every = "\n".join(r.notes for r in readings)
    return sorted(set(re.findall(r"^@ (?:cue|example|wide) ([\w-]+)", every, re.M)))


def build_schematics(build_dir, readings):
    """Draw every line diagram on its own page of schematics.pdf, and a JPG for the cue sheet."""
    names = [name for name in used_figures(readings) if name in SCHEMATICS]
    source = (r"\documentclass[border=3pt,multi=page,11pt]{standalone}\usepackage[no-math]{fontspec}\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]\usepackage{amsmath,mathrsfs,tikz,pgfplots}\pgfplotsset{compat=1.18}\usetikzlibrary{calc}" + COLOURS + r"\begin{document}"
              + "".join(r"\begin{page}" + tikz(name) + r"\end{page}" for name in names) + r"\end{document}")
    (build_dir / "schematics.tex").write_text(source, encoding="utf-8")
    build = subprocess.run(["xelatex", "--interaction=nonstopmode", "--halt-on-error", "schematics.tex"],
                           cwd=build_dir, capture_output=True, text=True, errors="replace")
    if build.returncode:
        raise RuntimeError(build.stdout[-5000:])
    with fitz.open(build_dir / "schematics.pdf") as document:
        for name, page in zip(names, document):
            page.get_pixmap(dpi=220).save(build_dir / f"{name}.jpg")
    return {name: number for number, name in enumerate(names, 1)}


def prepare_art(build_dir, readings):
    with Image.open(DESIGNS / "cover-art.png") as cover:
        ImageOps.fit(cover.convert("RGB"), (1240, 1754)).save(
            build_dir / "cover.jpg", quality=86, optimize=True, progressive=True
        )
    pages = build_schematics(build_dir, readings)
    for usage in used_figures(readings):
        if usage in SCHEMATICS:
            continue
        sheet_key, position = PANELS[usage]
        sheet_file, grid = SHEETS[sheet_key]
        with Image.open(DESIGNS / sheet_file) as sheet:
            cell_w, cell_h = sheet.width // grid, sheet.height // grid
            left, top = (position % grid) * cell_w, (position // grid) * cell_h
            inset = CROP.get(usage, INSET)
            dx, dy = int(cell_w * inset), int(cell_h * inset)
            if usage in CROPBOX:  # a tighter box for a scene that fills only part of its cell
                x0, y0, x1, y1 = CROPBOX[usage]
                panel = sheet.crop((left + int(cell_w * x0), top + int(cell_h * y0), left + int(cell_w * x1), top + int(cell_h * y1)))
            else:
                panel = sheet.crop((left + dx, top + dy, left + cell_w - dx, top + cell_h - dy))
            panel.thumbnail((700, 700))
            panel.convert("RGB").save(build_dir / f"{usage}.jpg", quality=88, optimize=True)
    cues = []
    for reading in readings:
        for name, terms in re.findall(r"^@ cue ([\w-]+) \| (.+)", reading.notes, re.M):
            cues.extend((name, term) for term in re.findall(r"\*\*([^*]+)\*\*", terms))
    with fitz.open() as sheets:
        for first in range(0, len(cues), 9):
            page = sheets.new_page(width=841.89, height=595.28)
            page.insert_text((43, 42), f"SEM IV WEEK 1 DAY 3  /  DEFINITION CUES  /  {1 + first // 9:02}", fontsize=15)
            for position, (name, term) in enumerate(cues[first:first + 9]):
                left = 43 + (position % 3) * 255
                top = 65 + (position // 3) * 167
                page.insert_image(fitz.Rect(left, top, left + 229, top + 125), filename=str(build_dir / f"{name}.jpg"), keep_proportion=True)
                page.insert_text((left + 5, top + 147), term, fontsize=12)
        sheets.set_metadata({"title": "Semester IV Physics, Week 1, Day 3 definition cues"})
        sheets.save(DESIGNS / "definition-cues.pdf", garbage=4, deflate=True)
    return pages


PREAMBLE = r"""
\documentclass[a4paper,11pt]{article}
\usepackage[top=17mm,bottom=16mm,left=18mm,right=18mm,headheight=12pt]{geometry}
\usepackage[no-math]{fontspec}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic,Scale=1.03]
\setsansfont{FiraSans}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-SemiBold,ItalicFont=*-Italic,BoldItalicFont=*-SemiBoldItalic,Scale=0.90]
\usepackage{amsmath,amssymb,mathrsfs,graphicx,multicol,xcolor,colortbl,booktabs,enumitem,fancyhdr,needspace,tikz,pgfplots,ragged2e,array,adjustbox}\pgfplotsset{compat=1.18}\usetikzlibrary{calc}
\usepackage{newunicodechar}\newunicodechar{α}{\ensuremath{\alpha}}\newunicodechar{β}{\ensuremath{\beta}}\newunicodechar{γ}{\ensuremath{\gamma}}\newunicodechar{δ}{\ensuremath{\delta}}\newunicodechar{ε}{\ensuremath{\varepsilon}}\newunicodechar{θ}{\ensuremath{\theta}}\newunicodechar{λ}{\ensuremath{\lambda}}\newunicodechar{μ}{\ensuremath{\mu}}\newunicodechar{ν}{\ensuremath{\nu}}\newunicodechar{π}{\ensuremath{\pi}}\newunicodechar{ρ}{\ensuremath{\rho}}\newunicodechar{σ}{\ensuremath{\sigma}}\newunicodechar{τ}{\ensuremath{\tau}}\newunicodechar{φ}{\ensuremath{\phi}}\newunicodechar{χ}{\ensuremath{\chi}}\newunicodechar{ψ}{\ensuremath{\psi}}\newunicodechar{ω}{\ensuremath{\omega}}\newunicodechar{Δ}{\ensuremath{\Delta}}\newunicodechar{Θ}{\ensuremath{\Theta}}\newunicodechar{Λ}{\ensuremath{\Lambda}}\newunicodechar{Σ}{\ensuremath{\Sigma}}\newunicodechar{Φ}{\ensuremath{\Phi}}\newunicodechar{Ψ}{\ensuremath{\Psi}}\newunicodechar{Ω}{\ensuremath{\Omega}}
\newif\ifnolabels
\newsavebox{\wrapbox}
\newcount\wraplines
\newdimen\wrapheight
\definecolor{accent}{HTML}{33357A}
\definecolor{warm}{HTML}{7C8A2A}
\definecolor{warmdeep}{HTML}{BC4216}
\definecolor{sage}{HTML}{7C8A2A}
\definecolor{ink}{HTML}{26262E}
\definecolor{muted}{HTML}{5C5C68}
\definecolor{exam}{HTML}{EEEEF8}
\definecolor{method}{HTML}{2E6B2E}
\definecolor{prerequisite}{HTML}{263F73}
\definecolor{check}{HTML}{A8432A}
\definecolor{seeit}{HTML}{33357A}
\definecolor{methodback}{HTML}{EEF6EC}
\definecolor{prerequisiteback}{HTML}{EDF1F8}
\definecolor{checkback}{HTML}{FBEEE8}
\definecolor{seeitback}{HTML}{EEEEF8}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\sffamily\fontsize{8}{10}\selectfont\color{muted} CU-FYUGP PHYSICS \enspace / \enspace SEMESTER IV}
\fancyhead[R]{\sffamily\fontsize{8}{10}\selectfont\color{muted} WEEK 1 \enspace / \enspace DAY 3}
\fancyfoot[R]{\sffamily\fontsize{8}{10}\selectfont\color{muted}\thepage}
\renewcommand{\headrulewidth}{0.35pt}
\renewcommand{\headrule}{{\color{sage}\hrule height\headrulewidth}}
\setlength{\columnsep}{7mm}
\setlength{\columnseprule}{0.24pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt plus 1pt}
\setlength{\emergencystretch}{2em}
\setlist[enumerate]{leftmargin=1.7em,itemsep=3pt,topsep=2pt,parsep=0pt,label={\sffamily\bfseries\color{warmdeep}\arabic*.}}\setlist[itemize]{itemsep=1pt,topsep=3pt,parsep=0pt}
\setlength{\fboxsep}{5pt}
\newif\ifcompact
\newcommand{\sizing}{\ifcompact\fontsize{9.5}{12.5}\else\fontsize{10.6}{14.4}\fi\selectfont}
\newcommand{\AlsoAsked}{\vspace{1pt}{\sffamily\bfseries\color{warmdeep}\fontsize{8}{10}\selectfont Also asked}\par}
\newcommand{\Also}[2]{{\ifcompact\fontsize{8.6}{10.8}\else\fontsize{9.4}{12}\fi\selectfont #1\PaperDate{#2}}}
\newcommand{\ReaderHeading}[1]{%
  \par\Needspace{5\baselineskip}\addvspace{7pt}\noindent{\sffamily\bfseries\color{accent}#1}\par\nobreak\vspace{1pt}\nobreak}
\newcommand{\SubHeading}[1]{%
  \par\Needspace{4\baselineskip}\addvspace{6pt}\noindent{\sffamily\bfseries\color{method}\fontsize{9.8}{12}\selectfont #1}\par\nobreak\vspace{1pt}\nobreak}
\newcommand{\WideFigure}[2]{%
  \par\addvspace{4pt}\begin{minipage}{\linewidth}\centering
  \csname pic@#1\endcsname{\ifcompact.6\linewidth\else.42\linewidth\fi}{\ifcompact8.5\else9.5\fi}\par\smallskip
  {\raggedright\sffamily\fontsize{8.6}{10.6}\selectfont\color{muted} #2\par}\end{minipage}\par\addvspace{4pt}}
\newcommand{\PaperDate}[1]{{\unskip\nobreak\hfill\penalty50\hskip.8em\null\nobreak\hfill
  \sffamily\color{muted}\fontsize{6.8}{8}\selectfont #1\par}}
\newcommand{\Exam}[2]{%
 \par\noindent{\color{accent}\vrule width 2pt}\colorbox{exam}{\parbox{\dimexpr\linewidth-2\fboxsep-2pt}{%
 \sizing\RaggedRight\setlength{\parskip}{2pt}\setlength{\parfillskip}{0pt}%
 \leftskip=1.7em\noindent\llap{\makebox[1.7em][l]{\sffamily\bfseries\color{accent}#1}}#2}}\par
 \ifcompact\vspace{-2pt}\else\vspace{-3pt}\fi}
\expandafter\def\csname pointmethod\endcsname{Method}
\expandafter\def\csname pointprerequisite\endcsname{Background}
\expandafter\def\csname pointcheck\endcsname{Watch out}
\expandafter\def\csname pointseeit\endcsname{See it}
\newcommand{\StudyPoint}[2]{%
 \par\smallskip\noindent{\color{#1}\vrule width 2.4pt}%
 \colorbox{#1back}{\parbox{\dimexpr\linewidth-2\fboxsep-2.4pt}{%
 {\sffamily\bfseries\color{#1}\fontsize{8.8}{10.5}\selectfont\csname point#1\endcsname}\par
 \RaggedRight #2}}\par\smallskip}
\newcommand{\SummaryCard}[1]{%
 \par\medskip\noindent\fcolorbox{accent}{exam}{\parbox{\dimexpr\linewidth-2\fboxsep-0.8pt}{%
 \RaggedRight\setlength{\parskip}{2pt}\setlist[itemize]{leftmargin=1.1em,itemsep=2pt,topsep=2pt}\ifcompact\small\fi #1}}\par\medskip}
\newcommand{\SchematicFigure}[2]{%
  \par\addvspace{5pt}\begin{minipage}{\linewidth}\centering
  \csname pic@#1\endcsname{\ifcompact.9\linewidth\else.84\linewidth\fi}{0}\par\smallskip
  {\RaggedRight\sffamily\fontsize{8.6}{10.6}\selectfont\color{muted} #2\par}\end{minipage}\par\addvspace{5pt}}
% Two-column settings: even word spacing, and inline formulas stay on one line.
\newcommand{\ColumnSetting}{%
 \setlength{\RaggedRightRightskip}{0pt plus 2.2em}\RaggedRight
 \relpenalty=9999 \binoppenalty=9999 \hyphenpenalty=600 \predisplaypenalty=10000 \thickmuskip=5mu \medmuskip=4mu
 \csname @beginparpenalty\endcsname=10000 }
% Two-column: a small picture with the text flowing beside and then under it.
\newcommand{\WrapIllustration}[3]{%
 \par\addvspace{5pt}%
 \def\labeltype{#1}\def\isexample{panelexample}%
 \sbox\wrapbox{\csname pic@#2\endcsname{\ifcsname sch@#2\endcsname 34mm\else 33mm\fi}{6.5}}%
 \wrapheight=\dimexpr\ht\wrapbox+\dp\wrapbox\relax
 \wraplines=\numexpr(\wrapheight+\dimexpr\baselineskip/2\relax)/\dimexpr\baselineskip\relax\relax
 \ifnum\wraplines<1 \wraplines=1 \fi
 \begingroup\interlinepenalty=10000
 \noindent\hangindent=\dimexpr\wd\wrapbox+2.5mm\relax\hangafter=-\wraplines
 \makebox[0pt][r]{\raisebox{\dimexpr\ht\strutbox-\wrapheight\relax}[0pt][0pt]{\usebox\wrapbox}\hspace{2.5mm}}%
 \ifx\labeltype\isexample{\sffamily\color{warmdeep}\fontsize{8.2}{10}\selectfont Example: check yourself}\hfill\break\fi
 #3\par
 \ifnum\prevgraf<\wraplines
  \dimen0=\baselineskip \multiply\dimen0 by \numexpr\wraplines-\prevgraf\relax
  \nobreak\vskip\dimen0
 \fi
 \endgroup\penalty0\addvspace{5pt}}
\newcommand{\StackIllustration}[3]{%
 \par\addvspace{5pt}\def\labeltype{#1}\def\isexample{panelexample}%
 \noindent\begin{minipage}{\linewidth}\setlength{\parskip}{4pt}\ColumnSetting
 {\centering\csname pic@#2\endcsname{.8\linewidth}{7}\par}\smallskip
 \ifx\labeltype\isexample{\sffamily\color{warmdeep}\fontsize{8.2}{10}\selectfont Example: check yourself}\par\fi
 #3\par\end{minipage}\par\addvspace{5pt}}
\newcommand{\Illustration}[3]{\ifcompact\ifcsname sch@#2\endcsname\StackIllustration{#1}{#2}{#3}\else\WrapIllustration{#1}{#2}{#3}\fi\else\SideIllustration{#1}{#2}{#3}\fi}
\newcommand{\SideIllustration}[3]{%
 \par\addvspace{3pt}\noindent
 \def\labeltype{#1}\def\isexample{panelexample}\def\ispcue{panelcue}\def\isfigure{figure}%
 \ifx\labeltype\isexample\def\picwidth{44mm}\ifcsname sch@#2\endcsname\def\picwidth{62mm}\fi\ifcompact\def\picwidth{37mm}\fi\else
 \ifx\labeltype\ispcue\def\picwidth{42mm}\ifcompact\def\picwidth{34mm}\fi\else\def\picwidth{34mm}\fi\fi
 \begin{minipage}[c]{\picwidth}\ifx\labeltype\isfigure\includegraphics[width=\linewidth]{#2.jpg}\else\csname pic@#2\endcsname{\linewidth}{7.6}\fi\end{minipage}%
 \hspace{3mm}\begin{minipage}[c]{\dimexpr\linewidth-\picwidth-3mm}\raggedright\rightskip=0pt plus 1.5em\relax%
 \ifx\labeltype\isexample{\sffamily\color{warmdeep}\fontsize{8.2}{10}\selectfont Example: check yourself}\par\fi
 #3\end{minipage}\par\addvspace{3pt}}
\newcommand{\DefTerm}[1]{{\bfseries\color{accent}#1}}
\newcommand{\KeyTerm}[1]{{\bfseries\color{method}#1}}
\newcommand{\WarnTerm}[1]{{\bfseries\color{check}#1}}
\newcommand{\CheckQ}[2]{\hfill\break\rule{0pt}{1.25\baselineskip}{\sffamily\bfseries\color{check}\fontsize{8.4}{10}\selectfont Check #1\enspace}#2}
\newcommand{\why}[1]{\text{\sffamily\fontsize{7.6}{9}\selectfont\color{muted}#1}}
\newcommand{\JustLook}[1]{%
 \par\smallskip\noindent\hfill\fcolorbox{warm}{white}{\parbox{\dimexpr\ifcompact\linewidth\else.82\linewidth\fi-2\fboxsep-0.8pt}{%
 {\sffamily\bfseries\color{warmdeep}\fontsize{8.4}{10}\selectfont Just look}\par\vspace{1pt}\ifcompact\footnotesize\else\small\fi\setlength{\abovedisplayskip}{2pt}\setlength{\belowdisplayskip}{0pt}#1}}\hfill\null\par\smallskip}
\newcommand{\ExprBox}[1]{%
 \par\smallskip\noindent{\setlength{\fboxsep}{4pt}\colorbox{white}{\begin{adjustbox}{max width=\dimexpr\linewidth-\leftskip-3\fboxsep}\begin{tabular}{@{}r@{\;\;=\;\;}l@{}}#1\end{tabular}\end{adjustbox}}}\par\smallskip}
\newcommand{\ReadingTitle}[2]{%
 \noindent{\fontsize{9}{11}\selectfont\sffamily\color{warmdeep} #1}\par\nobreak
 {\fontsize{25}{29}\selectfont\color{accent}\bfseries\raggedright #2\par}\nobreak
 \vspace{2pt}{\color{warm}\hrule height .65pt}\vspace{3pt}}
\newcommand{\ColumnTitle}[3]{%
 \par\addvspace{12pt}\noindent
 \begin{minipage}{\linewidth}\label{#1}
 {\fontsize{8.2}{10}\selectfont\sffamily\color{warmdeep} #2}\par
 {\fontsize{17.5}{20}\selectfont\color{accent}\bfseries\raggedright #3\par}
 \vspace{2pt}{\color{warm}\hrule height .65pt}
 \end{minipage}\par\nobreak\vspace{3pt}\nobreak}
\newcommand{\NextReading}{%
 \par\ifdim\dimexpr\pagegoal-\pagetotal\relax<118pt\clearpage\else\bigskip\fi}
"""


def cover_and_contents(readings, compact, practice_total):
    edition = "Two-column edition" if compact else "Single-column edition"
    cover = r"""
\begin{titlepage}
\thispagestyle{empty}
\setlength{\unitlength}{1mm}
\begin{picture}(0,0)
\put(-18,-278){\includegraphics[width=210mm,height=297mm]{cover.jpg}}
\end{picture}
\vspace*{9mm}
{\sffamily\bfseries\color{warmdeep}\fontsize{11}{15}\selectfont UNIVERSITY OF CALICUT \enspace / \enspace CU-FYUGP\par}
\vspace{8mm}
{\color{accent}\bfseries\fontsize{33}{39}\selectfont Integrals, orbit energy\\[2pt] and shifted light\par}
\vspace{4mm}
{\sffamily\color{ink}\fontsize{15}{21}\selectfont Week 1 · Day 3 · Module 1\par}
{\sffamily\color{ink}\fontsize{11}{15}\selectfont Electrodynamics I · Mechanics II · Modern Physics\par}
{\sffamily\color{ink}\fontsize{11}{15}\selectfont Semester IV · B.Sc. Physics (Honours)\par}
\vspace{4mm}
{\sffamily\color{muted}\fontsize{10}{13}\selectfont """ + f"{PAPER_COUNT} past-paper questions · {MODEL_COUNT} model questions · {practice_total} practice questions · " + edition + r"""\par}
\end{titlepage}
\setcounter{page}{2}
\ReadingTitle{WEEK 1 · DAY 3}{Contents}
"""
    previous = None
    for number, reading in enumerate(readings, 1):
        if previous != reading.subject:
            cover += r"\ReaderHeading{" + escape(reading.course) + "}\n"
            previous = reading.subject
        cover += (r"\noindent " + escape(reading.title)
                  + r"\dotfill\pageref{page-reading-" + str(number) + "}\\par\n")
    cover += (r"\bigskip{\small Two headings per course, continuing Module 1. "
              r"Each reading starts with its past-paper questions (similar questions merged under the first), "
              r"teaches everything they need, and ends with original practice questions. The answers to each topic's checks come at the end of the next topic. "
              r"Answers to the past-paper and practice questions are in the index, outside this book.}\par" "\n")
    return cover


def picture_macros(readings, pages):
    macros = []
    for usage in used_figures(readings):
        if usage in SCHEMATICS:
            macros.append("\\expandafter\\newcommand\\csname pic@" + usage + "\\endcsname[2]{"
                          f"\\adjustbox{{max width=#1}}{{\\includegraphics[page={pages[usage]}]{{schematics.pdf}}}}}}")
            macros.append("\\expandafter\\def\\csname sch@" + usage + "\\endcsname{}")
            continue
        nodes = "".join(
            f"\\node[text={COLORS[color]},inner sep=0.6pt,font=\\fontsize{{#2}}{{#2}}\\selectfont\\sffamily] at ({x},{1 - y}) {{{tex}}};"
            for x, y, tex, color in LABELS.get(usage, [])
        )
        macros.append(
            "\\expandafter\\newcommand\\csname pic@" + usage + "\\endcsname[2]{\\begin{tikzpicture}"
            "\\node[anchor=south west,inner sep=0] (img) {\\includegraphics[width=#1]{" + usage + ".jpg}};"
            "\\ifnolabels\\else\\begin{scope}[x={(img.south east)},y={(img.north west)}]" + nodes + "\\end{scope}\\fi"
            "\\pgfresetboundingbox\\useasboundingbox (img.south west) rectangle (img.north east);\\end{tikzpicture}}"
        )
    return "\n".join(macros)


def document_tex(readings, questions, build_dir, pages, compact):
    practice_total = sum(PRACTICE_PER_PYQ * len(r.groups) for r in readings)
    output = [PREAMBLE, picture_macros(readings, pages), r"\compacttrue" if compact else r"\compactfalse",
              r"\begin{document}\ifcompact\def\Needspace#1{}\fi\color{ink}\sizing"]
    output.append(cover_and_contents(readings, compact, practice_total))
    if compact:
        output.append(r"\clearpage\begin{multicols*}{2}\raggedcolumns\ColumnSetting")
    for number, reading in enumerate(readings, 1):
        key = f"reading-{number}"
        number_line = escape(reading.course)
        if compact:
            output.append(r"\ColumnTitle{page-" + key + "}{" + number_line + "}{" + escape(reading.title) + "}")
        else:
            output.append(r"\clearpage\label{page-" + key + "}")
            output.append(r"\ReadingTitle{" + number_line + "}{" + escape(reading.title) + "}")
        output.append(r"\ReaderHeading{Previous-year questions}")
        output.append(questions_tex([questions[group] for group in reading.groups], build_dir))
        output.append(notes_tex(reading.notes)[0])
    if compact:
        output.append(r"\end{multicols*}")
    output.append(r"\end{document}")
    return "\n".join(output)


def compile_edition(build_dir, readings, questions, pages, compact):
    name = f"{NAME}_adapt" if compact else NAME
    filepath = build_dir / f"{name}.tex"
    filepath.write_text(document_tex(readings, questions, build_dir, pages, compact), encoding="utf-8")
    if os.environ.get("KEEP_TEX"):
        shutil.copy(filepath, os.environ["KEEP_TEX"])
    command = ["xelatex", "--interaction=nonstopmode", "--halt-on-error", filepath.name]
    for _ in range(2):
        build = subprocess.run(command, cwd=build_dir, capture_output=True, text=True, encoding="utf-8", errors="replace",
                               stdin=subprocess.DEVNULL)
        if build.returncode:
            raise RuntimeError(build.stdout[-7000:] + build.stderr[-2500:])
    document = build_dir / f"{name}.pdf"
    log = (build_dir / f"{name}.log").read_text(encoding="utf-8", errors="replace")
    if "Missing character:" in log:
        raise ValueError("\n".join(line for line in log.splitlines() if "Missing character" in line))
    for warning in re.findall(r"Overfull \\[hv]box[^\n]*", log):
        print(f"{name}: {warning}")
        lines = re.search(r"lines? (\d+)", warning)
        if lines:
            print(filepath.read_text(encoding="utf-8").splitlines()[int(lines[1]) - 1][:250])
    aux = (build_dir / f"{name}.aux").read_text(encoding="utf-8")
    page_labels = {int(number): int(page) for number, page in re.findall(
        r"\\newlabel\{page-reading-(\d+)\}\{\{[^}]*\}\{(\d+)\}", aux
    )}
    final = build_dir / f"final-{name}.pdf"
    with fitz.open(document) as pdf:
        toc = [[1, "Contents", 2]]
        contents_pages = [pdf[1]] + ([pdf[2]] if len(pdf) > 2 else [])
        for number, reading in enumerate(readings, 1):
            page = page_labels[number]
            if not 3 <= page <= len(pdf):
                raise ValueError(f"Bad page for reading: {reading.title}")
            heading_prefix = " ".join(reading.title.split()[:3])
            destinations = pdf[page - 1].search_for(heading_prefix)
            destination = fitz.Point(max(0, destinations[0].x0 - 10), max(0, destinations[0].y0 - 25)) \
                if destinations else fitz.Point(0, 0)
            toc.append([1, reading.title, page, {"kind": fitz.LINK_GOTO, "to": destination, "zoom": 0}])
            found = False
            for contents in contents_pages:
                for hit in contents.search_for(reading.title) or contents.search_for(reading.title.replace("'", "’")):
                    contents.insert_link({"kind": fitz.LINK_GOTO, "from": hit, "page": page - 1, "to": destination})
                    found = True
            if not found:
                raise ValueError(f"Could not locate contents line: {reading.title}")
        pdf.set_toc(toc)
        pdf.set_metadata({**pdf.metadata, "title": "Integrals, orbit energy and shifted light — Week 1, Day 3",
                          "subject": "CU-FYUGP Semester IV B.Sc. Physics: Electrodynamics I, Mechanics II, Modern Physics"})
        text = "\n".join(page.get_text() for page in pdf).replace("ꞏ", "·")
        every = [question for group in questions.values() for question in group if question.paper != "Model"]
        dated = len(re.findall(MONTHS.replace(" ", r"\s+"), text))
        if dated != len(every):
            raise ValueError(f"{dated} date tags for {len(every)} paper questions")
        models = len(re.findall(r"Model\s+question", text))
        if models != MODEL_COUNT:
            raise ValueError(f"{models} model-question labels, expected {MODEL_COUNT}")
        if re.search(r"\b[CD]\s\d{4,6}\b", text):
            raise ValueError("A paper code is printed")
        print(f"{document.name}: {len(pdf)} pages, {len(questions)} merged / {len(every)} paper questions, {len(toc)} bookmarks")
        pdf.save(final, garbage=4, deflate=True)
    return final


def main():
    questions = read_questions()
    readings = read_readings()
    counts = Counter(group for reading in readings for group in reading.groups)
    total = sum(question.paper != "Model" for group in questions.values() for question in group)
    if len(questions) != MERGED_COUNT or total != PAPER_COUNT or counts != Counter(questions.keys()):
        raise ValueError(f"Expected {MERGED_COUNT} merged / {PAPER_COUNT} paper questions, got {len(questions)} / {total}")
    for reading in readings:
        checks = notes_tex(reading.notes)[1]
        sections = re.split(r"^### ", reading.notes, flags=re.M)
        blocks = [part for part in sections if part.startswith("Check answers")]
        if not blocks:
            raise ValueError(f"{reading.title}: no Check answers block")
        numbers = [int(n) for block in blocks for n in re.findall(r"^(\d+)\. ", block, re.M)]
        if sorted(numbers) != list(range(1, checks + 1)):
            raise ValueError(f"{reading.title}: {checks} check questions but answers {numbers}")
        if not sections[-1].startswith("Check answers"):
            raise ValueError(f"{reading.title}: the last topic's answers must come after Practice")
        practice = next(part for part in sections if part.startswith("Practice"))
        found = len(re.findall(r"^\d+\. ", practice, re.M))
        wanted = PRACTICE_PER_PYQ * len(reading.groups)
        if found != wanted:
            raise ValueError(f"{reading.title}: {found} practice items, expected {wanted}")
    if any("Worked example" in r.notes for r in readings):
        raise ValueError("Worked examples must be check questions")
    used = set(re.findall(r"^@ (?:cue|example|wide) ([\w-]+)", "\n".join(r.notes for r in readings), re.M))
    if used - PANELS.keys() - SCHEMATICS.keys():
        raise ValueError(f"Figures without a drawing: {sorted(used - PANELS.keys() - SCHEMATICS.keys())}")
    with TemporaryDirectory(prefix="fyug-sem4-week1-day3-") as directory:
        build_dir = Path(directory)
        pages = prepare_art(build_dir, readings)
        outputs = [compile_edition(build_dir, readings, questions, pages, compact) for compact in (False, True)]
        for output in outputs:
            shutil.copyfile(output, OUT / output.name.removeprefix("final-"))


if __name__ == "__main__":
    main()
