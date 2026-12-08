"""Build both Day 3 editions from the index, exam HTML, and reading notes.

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
from schematics import SCHEMATICS, tikz

INSET = 0.04
COLORS = {"ink": "ink", "rust": "warmdeep", "blue": "accent", "white": "white"}
# Practice items per merged question.
PRACTICE_PER_PYQ = {"Nanoscience and Technology": 4, "Electronics II": 1, "Thermodynamics": 1,
                    "Nuclear and Particle Physics": 1}
MERGED_COUNT = 12
PAPER_COUNT = 32
PAPER = r"(?:[CD] \d+|PHY3C10-2019)"


DAY = Path(__file__).resolve().parent
DESIGNS = DAY / "textbook-designs"
MARKDOWN = mistune.create_markdown(renderer="ast", plugins=["math", "table"])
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
    groups: list[str]
    notes: str


def escape(text):
    return "".join(LATEX.get(char, char) for char in text)


def parse_paper(source):
    """Map question number to (page, text fragments) for both layouts used by the exam HTML."""
    found, current = {}, None
    for page, sheet in enumerate(source.select(".paper-page"), 1):
        for row in sheet.select(".q-row, tr"):
            identifier = row.select_one(".q-num-cell") if row.name == "tr" else row.select_one(".q-num")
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


def read_questions():
    """Return {(course, group): [questions]} in index order. The first one is printed in full."""
    index = (DAY / "index.md").read_text(encoding="utf-8")
    papers = {
        code: parse_paper(BeautifulSoup((DAY / unquote(href)).read_text(encoding="utf-8"), "html.parser"))
        for code, href in re.findall(rf"\[({PAPER})\]\(([^)]+\.html)\)", index)
    }
    groups = {}
    for course, table in re.findall(r"^### ([^·\n]+) · \d+ merged questions\n(.*?)(?=^### |^## |\Z)", index, re.M | re.S):
        for group, paper, number, page in re.findall(
            rf"^\| (\w+) \| [\d—]+ \| ({PAPER}) · Q\.(\d+) · p\. (\d+) \|", table, re.M
        ):
            located = papers.get(paper, {}).get(number)
            if located is None or located[0] != int(page):
                raise ValueError(f"Could not locate {paper} Q.{number} on page {page}")
            groups.setdefault((course.strip(), group), []).append(ExamQuestion(paper, number, int(page), located[1]))
    return groups


def read_readings():
    document = (DAY / "readings.md").read_text(encoding="utf-8")
    readings = []
    for section in re.split(r"^## ", document, flags=re.M)[1:]:
        title, rest = section.split("\n", 1)
        mapping, notes = rest.strip().split("\n", 1)
        course, groups = mapping.removeprefix("@ ").split(":")
        readings.append(Reading(title, course.strip(), [group.strip() for group in groups.split(",")], notes.strip()))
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


def label(question):
    return f"{escape(question.paper)} · Q.{question.number} · p. {question.page}"


def wording(question):
    text = " ".join(fragment.get_text(" ") for fragment in question.fragments)
    return re.sub(r"[^a-z0-9]", "", text.lower())


def question_tex(group, build_dir):
    """Print the first question in full, then the similar ones merged under it."""
    def body(question):
        name = f"exam-{question.paper.replace(' ', '')}-q{question.number}"
        return "".join(convert_exam(fragment, build_dir, name) for fragment in question.fragments).strip()

    first, *others = group
    content = body(first)
    if others:
        seen = {wording(first)}
        content += r"\par\AlsoAsked "
        for question in others:
            content += r"\Also{" + label(question) + "}"
            if wording(question) in seen:
                content += r"{\textit{same wording}}"
            else:
                content += "{" + re.sub(r"(\\par\s*)+$", "", body(question)) + "}"
            seen.add(wording(question))
    return r"\Exam{" + label(first) + "}{" + content + "}\n"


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
        elif kind == "table":
            head, *body = token["children"]
            rows = [head["children"]] + [row["children"] for part in body for row in part["children"]]
            lines = [" & ".join(fragments(cell["children"]) for cell in row) + r" \\" for row in rows]
            lines[0] = r"\sffamily\bfseries " + lines[0].replace(" & ", r" & \sffamily\bfseries ")
            output.append("\n\\par\\smallskip{\\centering\\arrayrulecolor{warm}\\begin{tabular}{" + "c" * len(rows[0]) + "}\\toprule\n"
                          + lines[0] + r"\midrule" + "\n" + "\n".join(lines[1:]) + "\n" + r"\bottomrule\end{tabular}\par}\smallskip" + "\n")
        elif kind in {"table_head", "table_body", "table_row", "table_cell"}:
            output.append(inner)  # only reached while the table branch collects its cells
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
            macro = r"\SchematicFigure{" if diagram in SCHEMATICS else r"\WideFigure{"
            output.append(macro + diagram + "}{" + text + "}\n")
        else:
            if kind in {"cue", "example"}:
                kind = "panel" + kind
            output.append(r"\Illustration{" + kind + "}{" + diagram + "}{" + text + "}\n")
        previous_end = match.end()
    output.append(fragments(MARKDOWN(notes[previous_end:])))
    return "".join(output)


def used_figures(readings):
    every = "\n".join(r.notes for r in readings)
    return sorted(set(re.findall(r"^@ (?:cue|example|wide) ([\w-]+)", every, re.M)))


def build_schematics(build_dir, readings):
    """Draw every line diagram on its own page of schematics.pdf, and a JPG for the cue sheet."""
    names = [name for name in used_figures(readings) if name in SCHEMATICS]
    source = (r"\documentclass[border=3pt,multi=page,11pt]{standalone}\usepackage{circuitikz}\begin{document}"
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
            page.insert_text((43, 42), f"DAY 3  /  DEFINITION CUES  /  {1 + first // 9:02}", fontsize=15)
            for position, (name, term) in enumerate(cues[first:first + 9]):
                left = 43 + (position % 3) * 255
                top = 65 + (position // 3) * 167
                page.insert_image(fitz.Rect(left, top, left + 229, top + 125), filename=str(build_dir / f"{name}.jpg"), keep_proportion=True)
                page.insert_text((left + 5, top + 147), term, fontsize=12)
        sheets.set_metadata({"title": "Day 3 definition cues"})
        sheets.save(DESIGNS / "definition-cues.pdf", garbage=4, deflate=True)
    return pages


PREAMBLE = r"""
\documentclass[a4paper,11pt]{article}
\usepackage[top=17mm,bottom=16mm,left=18mm,right=18mm,headheight=12pt]{geometry}
\usepackage[no-math]{fontspec}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-SemiBold,ItalicFont=*-Italic,Scale=0.92]
\usepackage{amsmath,graphicx,multicol,xcolor,colortbl,booktabs,enumitem,fancyhdr,needspace,tikz,ragged2e}
\newif\ifnolabels
\newsavebox{\wrapbox}
\newcount\wraplines
\newdimen\wrapheight
\definecolor{accent}{HTML}{1E5634}
\definecolor{warm}{HTML}{D99A2B}
\definecolor{warmdeep}{HTML}{8C5410}
\definecolor{sage}{HTML}{3E6A9E}
\definecolor{ink}{HTML}{222428}
\definecolor{muted}{HTML}{4D5866}
\definecolor{exam}{HTML}{FBF0D4}
\definecolor{method}{HTML}{2D6A3E}
\definecolor{prerequisite}{HTML}{213A73}
\definecolor{check}{HTML}{9A4420}
\definecolor{methodback}{HTML}{EDF5EE}
\definecolor{prerequisiteback}{HTML}{EDF1F9}
\definecolor{checkback}{HTML}{FAEFE6}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\sffamily\fontsize{8}{10}\selectfont\color{muted} CU-FYUGP PHYSICS \enspace / \enspace MODULE 1}
\fancyhead[R]{\sffamily\fontsize{8}{10}\selectfont\color{muted} WEEK 1 \enspace / \enspace DAY 3}
\fancyfoot[R]{\sffamily\fontsize{8}{10}\selectfont\color{muted}\thepage}
\renewcommand{\headrulewidth}{0.35pt}
\renewcommand{\headrule}{{\color{sage}\hrule height\headrulewidth}}
\setlength{\columnsep}{7mm}
\setlength{\columnseprule}{0.24pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt plus 1pt}
\setlength{\emergencystretch}{2em}
\setlist[enumerate]{leftmargin=1.7em,itemsep=3pt,topsep=2pt,parsep=0pt}
\setlength{\fboxsep}{5pt}
\newif\ifcompact
\newcommand{\sizing}{\ifcompact\fontsize{9.5}{12.5}\else\fontsize{10.6}{14.4}\fi\selectfont}
\newcommand{\AlsoAsked}{\vspace{2pt}{\sffamily\bfseries\color{sage}\fontsize{8.2}{10.5}\selectfont Also asked}\par}
\newcommand{\Also}[2]{{\ifcompact\fontsize{8.6}{10.8}\else\fontsize{9.4}{12}\fi\selectfont
  {\sffamily\color{muted} #1}\enspace #2\par}}
\newcommand{\ReaderHeading}[1]{%
  \par\Needspace{5\baselineskip}\addvspace{7pt}\noindent{\sffamily\bfseries\color{accent}#1}\par\nobreak\vspace{1pt}\nobreak}
\newcommand{\SubHeading}[1]{%
  \par\Needspace{4\baselineskip}\addvspace{6pt}\noindent{\sffamily\bfseries\color{method}\fontsize{9.8}{12}\selectfont #1}\par\nobreak\vspace{1pt}\nobreak}
\newcommand{\WideFigure}[2]{%
  \par\addvspace{4pt}\begin{minipage}{\linewidth}\centering
  \csname pic@#1\endcsname{\ifcompact.76\linewidth\else.62\linewidth\fi}{\ifcompact9\else10.5\fi}\par\smallskip
  {\raggedright\sffamily\fontsize{8.6}{10.6}\selectfont\color{muted} #2\par}\end{minipage}\par\addvspace{4pt}}
\newcommand{\Exam}[2]{%
  \par\noindent{\color{accent}\vrule width 2.6pt}\colorbox{exam}{\parbox{\dimexpr\linewidth-2\fboxsep-2.6pt}{%
  {\sffamily\bfseries\color{warmdeep}\fontsize{8.2}{10.5}\selectfont #1}\par
  \sizing\RaggedRight\setlength{\parskip}{2pt}#2}}\par
  \ifcompact\vspace{-2pt}\else\vspace{-3pt}\fi}
\expandafter\def\csname pointmethod\endcsname{Method}
\expandafter\def\csname pointprerequisite\endcsname{Background}
\expandafter\def\csname pointcheck\endcsname{Check}
\newcommand{\StudyPoint}[2]{%
 \par\smallskip\noindent
 \colorbox{#1back}{\parbox{\dimexpr\linewidth-2\fboxsep}{%
 {\sffamily\bfseries\color{#1}\fontsize{8.6}{10.5}\selectfont\csname point#1\endcsname}\par
 \RaggedRight #2}}\par\smallskip}
\newcommand{\SchematicFigure}[2]{%
  \par\addvspace{5pt}\begin{minipage}{\linewidth}\centering
  \csname pic@#1\endcsname{\ifcompact\linewidth\else.84\linewidth\fi}{0}\par\smallskip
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
 \sbox\wrapbox{\nolabelstrue\csname pic@#2\endcsname{\ifcsname sch@#2\endcsname 27mm\else 21mm\fi}{7}}%
 \wrapheight=\dimexpr\ht\wrapbox+\dp\wrapbox\relax
 \wraplines=\numexpr(\wrapheight+\dimexpr\baselineskip/2\relax)/\dimexpr\baselineskip\relax\relax
 \ifnum\wraplines<1 \wraplines=1 \fi
 \begingroup\interlinepenalty=10000
 \noindent\hangindent=\dimexpr\wd\wrapbox+2.5mm\relax\hangafter=-\wraplines
 \makebox[0pt][r]{\raisebox{\dimexpr\ht\strutbox-\wrapheight\relax}[0pt][0pt]{\usebox\wrapbox}\hspace{2.5mm}}%
 \ifx\labeltype\isexample{\sffamily\color{warmdeep}\fontsize{8.2}{10}\selectfont Worked example}\hfill\break\fi
 #3\par
 \ifnum\prevgraf<\wraplines
  \dimen0=\baselineskip \multiply\dimen0 by \numexpr\wraplines-\prevgraf\relax
  \nobreak\vskip\dimen0
 \fi
 \endgroup\addvspace{5pt}}
\newcommand{\Illustration}[3]{\ifcompact\WrapIllustration{#1}{#2}{#3}\else\SideIllustration{#1}{#2}{#3}\fi}
\newcommand{\SideIllustration}[3]{%
 \par\addvspace{3pt}\noindent
 \def\labeltype{#1}\def\isexample{panelexample}\def\ispcue{panelcue}\def\isfigure{figure}%
 \ifx\labeltype\isexample\def\picwidth{44mm}\ifcompact\def\picwidth{37mm}\fi\else
 \ifx\labeltype\ispcue\def\picwidth{38mm}\ifcompact\def\picwidth{32mm}\fi\else\def\picwidth{32mm}\fi\fi
 \begin{minipage}[c]{\picwidth}\ifx\labeltype\isfigure\includegraphics[width=\linewidth]{#2.jpg}\else\csname pic@#2\endcsname{\linewidth}{7.6}\fi\end{minipage}%
 \hspace{3mm}\begin{minipage}[c]{\dimexpr\linewidth-\picwidth-3mm}\raggedright\rightskip=0pt plus 1.5em\relax%
 \ifx\labeltype\isexample{\sffamily\color{warmdeep}\fontsize{8.2}{10}\selectfont Worked example}\par\fi
 #3\end{minipage}\par\addvspace{3pt}}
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
{\color{accent}\bfseries\fontsize{36}{42}\selectfont Physics Module 1\par}
\vspace{4mm}
{\sffamily\color{ink}\fontsize{16}{22}\selectfont Week 1 · Day 3 · Module 1, sections 2 and 3\par}
{\sffamily\color{ink}\fontsize{11}{15}\selectfont Semester VI · B.Sc. Physics (Honours)\par}
\vspace{4mm}
{\sffamily\color{muted}\fontsize{10}{13}\selectfont """ + f"{MERGED_COUNT} questions · {practice_total} practice questions · " + edition + r"""\par}
\end{titlepage}
\setcounter{page}{2}
\ReadingTitle{WEEK 1 · DAY 3}{Contents}
"""
    previous = None
    for number, reading in enumerate(readings, 1):
        if previous != reading.course:
            cover += r"\ReaderHeading{" + escape(reading.course) + "}\n"
            previous = reading.course
        cover += (r"\noindent " + escape(reading.title)
                  + r"\dotfill\pageref{page-reading-" + str(number) + "}\\par\n")
    cover += (f"\\bigskip{{\\small {PAPER_COUNT} paper questions are merged into {MERGED_COUNT}. "
              r"Similar ones appear under Also asked. "
              r"Use the Day 3 index to find textbook pages, source papers, and answer checks. "
              r"The practice questions after each reading are original.}\par" "\n")
    return cover


def picture_macros(readings, pages):
    macros = []
    for usage in used_figures(readings):
        if usage in SCHEMATICS:
            macros.append("\\expandafter\\newcommand\\csname pic@" + usage + "\\endcsname[2]{"
                          f"\\includegraphics[width=#1,page={pages[usage]}]{{schematics.pdf}}}}")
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
    practice_total = sum(PRACTICE_PER_PYQ[r.course] * len(r.groups) for r in readings)
    output = [PREAMBLE, picture_macros(readings, pages), r"\compacttrue" if compact else r"\compactfalse", r"\begin{document}\ifcompact\def\Needspace#1{}\fi\color{ink}\sizing"]
    output.append(cover_and_contents(readings, compact, practice_total))
    if compact:
        output.append(r"\clearpage\begin{multicols*}{2}\raggedcolumns\ColumnSetting")
    for number, reading in enumerate(readings, 1):
        key = f"reading-{number}"
        number_line = escape(reading.course) + " · " + str(len(reading.groups)) + (" question" if len(reading.groups) == 1 else " questions")
        if compact:
            output.append(r"\ColumnTitle{page-" + key + "}{" + number_line + "}{" + escape(reading.title) + "}")
        else:
            new_page = number == 1
            output.append((r"\clearpage" if new_page else r"\NextReading") + r"\label{page-" + key + "}")
            output.append(r"\ReadingTitle{" + number_line + "}{" + escape(reading.title) + "}")
        output.append(r"\ReaderHeading{Previous-year questions}")
        output.extend(question_tex(questions[(reading.course, group)], build_dir) for group in reading.groups)
        output.append(notes_tex(reading.notes))
    if compact:
        output.append(r"\end{multicols*}")
    output.append(r"\end{document}")
    return "\n".join(output)


def compile_edition(build_dir, readings, questions, pages, compact):
    name = "day3_textbook_adapt" if compact else "day3_textbook"
    filepath = build_dir / f"{name}.tex"
    filepath.write_text(document_tex(readings, questions, build_dir, pages, compact), encoding="utf-8")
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
        pdf.set_metadata({**pdf.metadata, "title": "Physics Module 1 — Week 1, Day 3",
                          "subject": "CU-FYUGP Semester VI B.Sc. Physics"})
        text = "\n".join(page.get_text() for page in pdf).replace("ꞏ", "·")
        every = [question for group in questions.values() for question in group]
        for question in every:
            paper = question.paper.replace("-", r"[-‐‑‒–]")
            marker = rf"{paper}\s*·\s*Q\.{question.number}\s*·\s*p\.\s*{question.page}\b"
            if len(re.findall(marker, text)) != 1:
                raise ValueError(f"Missing or repeated PDF question: {question.paper} Q.{question.number}")
        print(f"{document.name}: {len(pdf)} pages, {len(questions)} merged / {len(every)} paper questions, {len(toc)} bookmarks")
        pdf.save(final, garbage=4, deflate=True)
    return final


def main():
    questions = read_questions()
    readings = read_readings()
    counts = Counter((reading.course, group) for reading in readings for group in reading.groups)
    total = sum(len(group) for group in questions.values())
    if len(questions) != MERGED_COUNT or total != PAPER_COUNT or counts != Counter(questions.keys()):
        raise ValueError(f"Expected {MERGED_COUNT} merged / {PAPER_COUNT} paper questions, got {len(questions)} / {total}")
    for reading in readings:
        practice = reading.notes.split("### Practice", 1)[1]
        found = len(re.findall(r"^\d+\. ", practice, re.M))
        wanted = PRACTICE_PER_PYQ[reading.course] * len(reading.groups)
        if found != wanted:
            raise ValueError(f"{reading.title}: {found} practice items, expected {wanted}")
    used = set(re.findall(r"^@ (?:cue|example|wide) ([\w-]+)", "\n".join(r.notes for r in readings), re.M))
    if used - PANELS.keys() - SCHEMATICS.keys():
        raise ValueError(f"Figures without a drawing: {sorted(used - PANELS.keys() - SCHEMATICS.keys())}")
    with TemporaryDirectory(prefix="fyug-day3-") as directory:
        build_dir = Path(directory)
        pages = prepare_art(build_dir, readings)
        outputs = [compile_edition(build_dir, readings, questions, pages, compact) for compact in (False, True)]
        for output in outputs:
            shutil.copyfile(output, DAY / output.name.removeprefix("final-"))


if __name__ == "__main__":
    main()
