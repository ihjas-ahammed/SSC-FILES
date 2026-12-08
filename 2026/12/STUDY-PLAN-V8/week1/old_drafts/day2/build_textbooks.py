"""Build both Day 2 editions from the index, exam HTML, and reading notes.

Run with Python, beautifulsoup4, mistune, PyMuPDF, Pillow, and XeLaTeX installed.
"""
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from urllib.parse import unquote

from bs4 import BeautifulSoup, Comment, NavigableString
import fitz
import mistune
from PIL import Image, ImageOps

from figlabels import CROP, LABELS, PANELS, SHEETS

INSET = 0.04
COLORS = {"ink": "ink", "rust": "saffrondeep", "blue": "teal", "white": "white"}
PRACTICE_PER_PYQ = {"Nanoscience and Technology": 4, "Electronics II": 1, "Thermodynamics": 1}
QUESTION_COUNT = 62


DAY = Path(__file__).resolve().parent
DESIGNS = DAY / "textbook-designs"
MARKDOWN = mistune.create_markdown(renderer="ast", plugins=["math"])
LATEX = {
    "\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "%": r"\%",
    "$": r"\$", "&": r"\&", "#": r"\#", "_": r"\_", "^": r"\textasciicircum{}",
    "~": r"\textasciitilde{}", "−": r"\ensuremath{-}", "×": r"\ensuremath{\times}",
    "′": r"\ensuremath{^\prime}", "’": "’", "∆": r"\ensuremath{\Delta}",
    "Ω": r"\ensuremath{\Omega}", "Ω": r"\ensuremath{\Omega}",
    "β": r"\ensuremath{\beta}", "γ": r"\ensuremath{\gamma}",
    "μ": r"\ensuremath{\mu}", "π": r"\ensuremath{\pi}",
    "°": r"\ensuremath{{}^\circ}",
}


@dataclass
class ExamQuestion:
    paper: str
    number: str
    page: int
    fragments: list


@dataclass
class Reading:
    title: str
    course: str
    ranks: list[int]
    notes: str


def escape(text):
    return "".join(LATEX.get(char, char) for char in text)


def read_questions():
    index = (DAY / "index.md").read_text(encoding="utf-8")
    sources = {
        code: BeautifulSoup((DAY / unquote(href)).read_text(encoding="utf-8"), "html.parser")
        for code, href in re.findall(r"\[([CD] \d+)\]\(([^)]+\.html)\)", index)
    }
    paper_questions = {}
    for paper, source in sources.items():
        current = None
        for page, sheet in enumerate(source.select("section.paper-page"), 1):
            for row in sheet.select(".q-row"):
                identifier = row.select_one(".q-num")
                fragment = row.select_one(".q-text")
                if identifier is None or fragment is None:
                    continue
                number = identifier.get_text(strip=True).rstrip(".")
                if number:
                    current = ExamQuestion(paper, number, page, [fragment])
                    paper_questions[(paper, number)] = current
                elif current is not None:
                    current.fragments.append(fragment)
    questions = {}
    for course, table in re.findall(r"^### ([^·\n]+) · \d+ questions\n(.*?)(?=^### |^## |\Z)", index, re.M | re.S):
        for rank, paper, number, page in re.findall(
            r"^\| (\d+) \| ([CD] \d+) · Q\.(\d+) · p\. (\d+) \|", table, re.M
        ):
            question = paper_questions.get((paper, number))
            if question is None or question.page != int(page):
                raise ValueError(f"Could not locate {paper} Q.{number} on page {page}")
            questions[(course.strip(), int(rank))] = question
    return questions


def read_readings():
    document = (DAY / "readings.md").read_text(encoding="utf-8")
    readings = []
    for section in re.split(r"^## ", document, flags=re.M)[1:]:
        title, rest = section.split("\n", 1)
        mapping, notes = rest.strip().split("\n", 1)
        course, ranks = mapping.removeprefix("@ ").split(":")
        readings.append(Reading(title, course.strip(), [int(rank) for rank in ranks.split(",")], notes.strip()))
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


def question_tex(question, build_dir):
    format_hint = ""
    code = question.paper.replace(" ", "")
    body = "".join(convert_exam(fragment, build_dir, f"exam-{code}-q{question.number}")
                   for fragment in question.fragments)
    return (r"\Exam{" + escape(question.paper) + r" · Q." + question.number + r" · p. "
            + str(question.page) + "}{" + format_hint + body + "}\n")


def fragments(tokens):
    output = []
    for token in tokens:
        kind = token["type"]
        inner = fragments(token.get("children", []))
        if kind == "text":
            output.append(escape(token["raw"]))
        elif kind == "inline_math":
            output.append(r"\(" + token["raw"] + r"\)")
        elif kind == "block_math":
            output.append(r"\[" + token["raw"] + r"\]")
        elif kind == "strong":
            output.append(r"\textbf{" + inner + "}")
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
            output.append("\\begin{" + environment + "}\n")
            output.extend(r"\item " + fragments(item["children"]) + "\n" for item in token["children"])
            output.append("\\end{" + environment + "}\n")
        elif kind in {"linebreak", "softbreak", "blank_line"}:
            output.append(" ")
        else:
            raise ValueError(f"Unsupported Markdown token: {token}")
    return "".join(output)


def notes_tex(notes):
    output = []
    previous_end = 0
    for match in re.finditer(r"^@ (cue|example|figure|point|wide) ([\w-]+) \| (.+)$", notes, re.M):
        output.append(fragments(MARKDOWN(notes[previous_end:match.start()])))
        kind, diagram, prose = match.groups()
        text = fragments(MARKDOWN(prose)).strip()
        if kind == "point":
            output.append(r"\StudyPoint{" + diagram + "}{" + text + "}\n")
        elif kind == "wide":
            output.append(r"\WideFigure{" + diagram + "}{" + text + "}\n")
        else:
            if kind in {"cue", "example"}:
                kind = "panel" + kind
            output.append(r"\Illustration{" + kind + "}{" + diagram + "}{" + text + "}\n")
        previous_end = match.end()
    output.append(fragments(MARKDOWN(notes[previous_end:])))
    return "".join(output)


def prepare_art(build_dir, readings):
    with Image.open(DESIGNS / "cover-art.png") as cover:
        ImageOps.fit(cover.convert("RGB"), (1240, 1754)).save(
            build_dir / "cover.jpg", quality=86, optimize=True, progressive=True
        )
    every = "\n".join(r.notes for r in readings)
    for usage in sorted(set(re.findall(r"^@ (?:cue|example|wide) ([\w-]+)", every, re.M))):
        sheet_key, position = PANELS[usage]
        sheet_file, grid = SHEETS[sheet_key]
        with Image.open(DESIGNS / sheet_file) as sheet:
            cell_w, cell_h = sheet.width // grid, sheet.height // grid
            left, top = (position % grid) * cell_w, (position // grid) * cell_h
            inset = CROP.get(usage, INSET)
            dx, dy = int(cell_w * inset), int(cell_h * inset)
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
            page.insert_text((43, 42), f"DAY 2  /  DEFINITION CUES  /  {1 + first // 9:02}", fontsize=15)
            for position, (name, term) in enumerate(cues[first:first + 9]):
                left = 43 + (position % 3) * 255
                top = 65 + (position // 3) * 167
                page.insert_image(fitz.Rect(left, top, left + 229, top + 125), filename=str(build_dir / f"{name}.jpg"), keep_proportion=True)
                page.insert_text((left + 5, top + 147), term, fontsize=12)
        sheets.set_metadata({"title": "Day 2 definition cues"})
        sheets.save(DESIGNS / "definition-cues.pdf", garbage=4, deflate=True)


PREAMBLE = r"""
\documentclass[a4paper,11pt]{article}
\usepackage[top=17mm,bottom=16mm,left=18mm,right=18mm,headheight=12pt]{geometry}
\usepackage{fontspec}
\setmainfont{SourceSerifPro}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-RegularIt,BoldItalicFont=*-SemiboldIt]
\setsansfont{FiraSans}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-SemiBold,ItalicFont=*-Italic]
\usepackage{amsmath,graphicx,multicol,xcolor,enumitem,fancyhdr,needspace,tikz}
\definecolor{teal}{HTML}{0E5A5E}
\definecolor{saffron}{HTML}{E39B1B}
\definecolor{saffrondeep}{HTML}{A9590B}
\definecolor{plum}{HTML}{7A4466}
\definecolor{ink}{HTML}{1F2528}
\definecolor{muted}{HTML}{4B5A5E}
\definecolor{exam}{HTML}{EAF3F2}
\definecolor{method}{HTML}{2D6A3E}
\definecolor{prerequisite}{HTML}{213A73}
\definecolor{check}{HTML}{9A4420}
\definecolor{methodback}{HTML}{EDF5EE}
\definecolor{prerequisiteback}{HTML}{EDF1F9}
\definecolor{checkback}{HTML}{FAEFE6}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\sffamily\fontsize{8}{10}\selectfont\color{muted} CU-FYUGP PHYSICS \enspace / \enspace MODULE 1}
\fancyhead[R]{\sffamily\fontsize{8}{10}\selectfont\color{muted} WEEK 1 \enspace / \enspace DAY 2}
\fancyfoot[R]{\sffamily\fontsize{8}{10}\selectfont\color{muted}\thepage}
\renewcommand{\headrulewidth}{0.35pt}
\renewcommand{\headrule}{{\color{plum}\hrule height\headrulewidth}}
\setlength{\columnsep}{7mm}
\setlength{\columnseprule}{0.24pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt plus 1pt}
\setlength{\emergencystretch}{2em}
\setlist[enumerate]{leftmargin=1.7em,itemsep=3pt,topsep=2pt,parsep=0pt}
\setlength{\fboxsep}{5pt}
\newif\ifcompact
\newcommand{\sizing}{\ifcompact\fontsize{9.7}{12.7}\else\fontsize{10.8}{14.5}\fi\selectfont}
\newcommand{\ReaderHeading}[1]{%
  \par\Needspace{5\baselineskip}\addvspace{7pt}\noindent{\sffamily\bfseries\color{teal}#1}\par\nobreak\vspace{1pt}\nobreak}
\newcommand{\SubHeading}[1]{%
  \par\Needspace{4\baselineskip}\addvspace{6pt}\noindent{\sffamily\bfseries\color{method}\fontsize{9.8}{12}\selectfont #1}\par\nobreak\vspace{1pt}\nobreak}
\newcommand{\WideFigure}[2]{%
  \par\addvspace{4pt}\begin{minipage}{\linewidth}\centering
  \csname pic@#1\endcsname{\ifcompact\linewidth\else.62\linewidth\fi}{10.5}\par\smallskip
  {\raggedright\sffamily\fontsize{8.6}{10.6}\selectfont\color{muted} #2\par}\end{minipage}\par\addvspace{4pt}}
\newcommand{\Exam}[2]{%
  \par\noindent{\color{saffron}\vrule width 2.2pt}\colorbox{exam}{\parbox{\dimexpr\linewidth-2\fboxsep-2.2pt}{%
  {\sffamily\bfseries\color{saffrondeep}\fontsize{8.2}{10.5}\selectfont #1}\par
  \sizing\raggedright\setlength{\parskip}{2pt}#2}}\par
  \ifcompact\vspace{-2pt}\else\vspace{-3pt}\fi}
\expandafter\def\csname pointmethod\endcsname{Method}
\expandafter\def\csname pointprerequisite\endcsname{Electronics I prerequisite}
\expandafter\def\csname pointcheck\endcsname{Check}
\newcommand{\StudyPoint}[2]{%
 \par\smallskip\noindent
 \colorbox{#1back}{\parbox{\dimexpr\linewidth-2\fboxsep}{%
 {\sffamily\bfseries\color{#1}\fontsize{8.6}{10.5}\selectfont\csname point#1\endcsname}\par
 \raggedright #2}}\par\smallskip}
\newcommand{\Illustration}[3]{%
 \par\addvspace{3pt}\noindent
 \def\labeltype{#1}\def\isexample{panelexample}\def\ispcue{panelcue}\def\isfigure{figure}%
 \ifx\labeltype\isexample\def\picwidth{44mm}\ifcompact\def\picwidth{37mm}\fi\else
 \ifx\labeltype\ispcue\def\picwidth{38mm}\ifcompact\def\picwidth{32mm}\fi\else\def\picwidth{32mm}\fi\fi
 \begin{minipage}[c]{\picwidth}\ifx\labeltype\isfigure\includegraphics[width=\linewidth]{#2.jpg}\else\csname pic@#2\endcsname{\linewidth}{7.6}\fi\end{minipage}%
 \hspace{3mm}\begin{minipage}[c]{\dimexpr\linewidth-\picwidth-3mm}\raggedright\rightskip=0pt plus 1.5em\relax%
 \ifx\labeltype\isexample{\sffamily\color{saffrondeep}\fontsize{8.2}{10}\selectfont Worked example}\par\fi
 #3\end{minipage}\par\addvspace{3pt}}
\newcommand{\ReadingTitle}[2]{%
 \noindent{\fontsize{9}{11}\selectfont\sffamily\color{saffrondeep} #1}\par\nobreak
 {\fontsize{25}{29}\selectfont\color{teal}\bfseries\raggedright #2\par}\nobreak
 \vspace{2pt}{\color{saffron}\hrule height .65pt}\vspace{3pt}}
\newcommand{\ColumnTitle}[3]{%
 \par\addvspace{12pt}\noindent
 \begin{minipage}{\linewidth}\label{#1}
 {\fontsize{8.2}{10}\selectfont\sffamily\color{saffrondeep} #2}\par
 {\fontsize{17.5}{20}\selectfont\color{teal}\bfseries\raggedright #3\par}
 \vspace{2pt}{\color{saffron}\hrule height .65pt}
 \end{minipage}\par\nobreak\vspace{3pt}\nobreak}
\newcommand{\NextReading}{%
 \par\ifdim\dimexpr\pagegoal-\pagetotal\relax<118pt\clearpage\else\bigskip\fi}
"""


def cover_and_contents(readings, compact):
    edition = "Two-column edition" if compact else "Single-column edition"
    cover = r"""
\begin{titlepage}
\thispagestyle{empty}
\setlength{\unitlength}{1mm}
\begin{picture}(0,0)
\put(-18,-278){\includegraphics[width=210mm,height=297mm]{cover.jpg}}
\end{picture}
\vspace*{9mm}
{\sffamily\bfseries\color{saffrondeep}\fontsize{11}{15}\selectfont UNIVERSITY OF CALICUT \enspace / \enspace CU-FYUGP\par}
\vspace{8mm}
{\color{teal}\bfseries\fontsize{38}{42}\selectfont Physics Module 1\par}
\vspace{4mm}
{\sffamily\color{ink}\fontsize{16}{22}\selectfont Week 1 · Day 2\par}
{\sffamily\color{ink}\fontsize{11}{15}\selectfont Semester VI · B.Sc. Physics (Honours)\par}
\vspace{4mm}
{\sffamily\color{muted}\fontsize{10}{13}\selectfont 62 previous-year questions · 68 practice questions · """ + edition + r"""\par}
\end{titlepage}
\setcounter{page}{2}
\ReadingTitle{WEEK 1 · DAY 2}{Contents}
"""
    previous = None
    for number, reading in enumerate(readings, 1):
        if previous != reading.course:
            cover += r"\ReaderHeading{" + escape(reading.course) + "}\n"
            previous = reading.course
        cover += (r"\noindent " + escape(reading.title)
                  + r"\dotfill\pageref{page-reading-" + str(number) + "}\\par\n")
    cover += (r"\bigskip{\small All 62 questions are grouped by topic. "
              r"Paper IDs, question numbers, and original pages appear above each question. "
              r"Use the Day 2 index to find textbook pages, source papers, and answer checks. "
              r"The practice questions after each reading are original.}\par" "\n")
    return cover


def picture_macros(readings):
    every = "\n".join(r.notes for r in readings)
    macros = []
    for usage in sorted(set(re.findall(r"^@ (?:cue|example|wide) ([\w-]+)", every, re.M))):
        nodes = "".join(
            f"\\node[text={COLORS[color]},inner sep=0.6pt,font=\\fontsize{{#2}}{{#2}}\\selectfont\\sffamily] at ({x},{1 - y}) {{{tex}}};"
            for x, y, tex, color in LABELS.get(usage, [])
        )
        macros.append(
            "\\expandafter\\newcommand\\csname pic@" + usage + "\\endcsname[2]{\\begin{tikzpicture}"
            "\\node[anchor=south west,inner sep=0] (img) {\\includegraphics[width=#1]{" + usage + ".jpg}};"
            "\\begin{scope}[x={(img.south east)},y={(img.north west)}]" + nodes + "\\end{scope}"
            "\\pgfresetboundingbox\\useasboundingbox (img.south west) rectangle (img.north east);\\end{tikzpicture}}"
        )
    return "\n".join(macros)


def document_tex(readings, questions, build_dir, compact):
    output = [PREAMBLE, picture_macros(readings), r"\compacttrue" if compact else r"\compactfalse", r"\begin{document}\ifcompact\def\Needspace#1{}\fi\color{ink}\sizing"]
    output.append(cover_and_contents(readings, compact))
    if compact:
        output.append(r"\clearpage\begin{multicols*}{2}\raggedcolumns")
    for number, reading in enumerate(readings, 1):
        key = f"reading-{number}"
        number_line = escape(reading.course) + " · " + str(len(reading.ranks)) + " PYQs"
        if compact:
            output.append(r"\ColumnTitle{page-" + key + "}{" + number_line + "}{" + escape(reading.title) + "}")
        else:
            new_page = number == 1
            output.append((r"\clearpage" if new_page else r"\NextReading") + r"\label{page-" + key + "}")
            output.append(r"\ReadingTitle{" + number_line + "}{" + escape(reading.title) + "}")
        output.append(r"\ReaderHeading{Previous-year questions}")
        output.extend(question_tex(questions[(reading.course, rank)], build_dir) for rank in reading.ranks)
        output.append(notes_tex(reading.notes))
    if compact:
        output.append(r"\end{multicols*}")
    output.append(r"\end{document}")
    return "\n".join(output)


def compile_edition(build_dir, readings, questions, compact):
    name = "day2_textbook_adapt" if compact else "day2_textbook"
    filepath = build_dir / f"{name}.tex"
    filepath.write_text(document_tex(readings, questions, build_dir, compact), encoding="utf-8")
    command = ["xelatex", "--interaction=nonstopmode", "--halt-on-error", filepath.name]
    for _ in range(2):
        build = subprocess.run(command, cwd=build_dir, capture_output=True, text=True, encoding="utf-8", errors="replace")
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
        for number, reading in enumerate(readings, 1):
            page = page_labels[number]
            hits = pdf[1].search_for(reading.title)
            if not hits or not 3 <= page <= len(pdf):
                raise ValueError(f"Could not locate reading heading: {reading.title}")
            heading_prefix = " ".join(reading.title.split()[:3])
            destinations = pdf[page - 1].search_for(heading_prefix)
            destination = fitz.Point(max(0, destinations[0].x0 - 10), max(0, destinations[0].y0 - 25)) \
                if destinations else fitz.Point(0, 0)
            toc.append([1, reading.title, page, {"kind": fitz.LINK_GOTO, "to": destination, "zoom": 0}])
            for hit in hits:
                pdf[1].insert_link({"kind": fitz.LINK_GOTO, "from": hit, "page": page - 1, "to": destination})
        pdf.set_toc(toc)
        pdf.set_metadata({**pdf.metadata, "title": "Physics Module 1 — Week 1, Day 2",
                          "subject": "CU-FYUGP Semester VI B.Sc. Physics"})
        text = "\n".join(page.get_text() for page in pdf).replace("ꞏ", "·")
        for question in questions.values():
            marker = rf"{question.paper}\s*·\s*Q\.{question.number}\s*·\s*p\.\s*{question.page}\b"
            if len(re.findall(marker, text)) != 1:
                raise ValueError(f"Missing or repeated PDF question: {question}")
        print(f"{document.name}: {len(pdf)} pages, {len(questions)} questions, {len(toc)} bookmarks")
        pdf.save(final, garbage=4, deflate=True)
    return final


def main():
    questions = read_questions()
    readings = read_readings()
    counts = Counter((reading.course, rank) for reading in readings for rank in reading.ranks)
    if len(questions) != QUESTION_COUNT or counts != Counter(questions.keys()):
        raise ValueError(f"Each of the {QUESTION_COUNT} indexed questions must appear once per edition")
    for reading in readings:
        practice = reading.notes.split("### Practice", 1)[1]
        found = len(re.findall(r"^\d+\. ", practice, re.M))
        wanted = PRACTICE_PER_PYQ[reading.course] * len(reading.ranks)
        if found != wanted:
            raise ValueError(f"{reading.title}: {found} practice items, expected {wanted}")
    used = set(re.findall(r"^@ (?:cue|example|wide) ([\w-]+)", "\n".join(r.notes for r in readings), re.M))
    if used - PANELS.keys():
        raise ValueError(f"Figures without a panel: {sorted(used - PANELS.keys())}")
    with TemporaryDirectory(prefix="fyug-day2-") as directory:
        build_dir = Path(directory)
        prepare_art(build_dir, readings)
        outputs = [compile_edition(build_dir, readings, questions, compact) for compact in (False, True)]
        for output in outputs:
            shutil.copyfile(output, DAY / output.name.removeprefix("final-"))


if __name__ == "__main__":
    main()
