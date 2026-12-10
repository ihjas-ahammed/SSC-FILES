"""Build both Day 3 special editions (Rietveld and Williamson-Hall) from the reading notes.

The model questions are written in readings.md; no past paper in the local collection covers these topics.

Run with Python, beautifulsoup4, mistune, PyMuPDF, Pillow, and XeLaTeX installed.
"""
from dataclasses import dataclass
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

import fitz
import mistune
from PIL import Image, ImageOps

from figlabels import CROP, CROPBOX, LABELS, PANELS, SHEETS
from plots import SCHEMATICS, tikz

INSET = 0.04
COLORS = {"ink": "ink", "rust": "warmdeep", "blue": "accent", "white": "white"}
# Practice items per merged question.
PRACTICE_PER_PYQ = {"Nanoscience and Technology": 4}
QUESTION_COUNT = 4
NAME = "day_3-special"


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
class Reading:
    title: str
    course: str
    groups: list[str]
    questions: list  # (identifier, kind, markdown)
    notes: str


def escape(text):
    return "".join(LATEX.get(char, char) for char in text)


def read_readings():
    document = (DAY / "readings.md").read_text(encoding="utf-8")
    readings = []
    for section in re.split(r"^## ", document, flags=re.M)[1:]:
        title, rest = section.split("\n", 1)
        mapping, notes = rest.strip().split("\n", 1)
        course, groups = mapping.removeprefix("@ ").split(":")
        block, notes = notes.split("### Reading", 1)
        block = block.split("### Model questions", 1)[1]
        questions = [(q, kind, text.strip()) for q, kind, text in
                     re.findall(r"^@ question (\w+) (\w+) \| (.*?)(?=^@ question |\Z)", block, re.M | re.S)]
        readings.append(Reading(title, course.strip(), [group.strip() for group in groups.split(",")], questions,
                                "### Reading" + notes.rstrip()))
    return readings


def question_tex(question):
    identifier, kind, text = question
    label = f"Model question {identifier} · {kind}"
    return r"\Exam{" + label + "}{" + fragments(MARKDOWN(text)).strip() + "}\n"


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
    source = (r"\documentclass[border=3pt,multi=page,11pt]{standalone}\usepackage{circuitikz,pgfplots}\pgfplotsset{compat=1.18}\usetikzlibrary{calc}\begin{document}"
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
            page.insert_text((43, 42), f"DAY 3 SPECIAL  /  DEFINITION CUES  /  {1 + first // 9:02}", fontsize=15)
            for position, (name, term) in enumerate(cues[first:first + 9]):
                left = 43 + (position % 3) * 255
                top = 65 + (position // 3) * 167
                page.insert_image(fitz.Rect(left, top, left + 229, top + 125), filename=str(build_dir / f"{name}.jpg"), keep_proportion=True)
                page.insert_text((left + 5, top + 147), term, fontsize=12)
        sheets.set_metadata({"title": "Day 3 special definition cues"})
        sheets.save(DESIGNS / "definition-cues.pdf", garbage=4, deflate=True)
    return pages


PREAMBLE = r"""
\documentclass[a4paper,11pt]{article}
\usepackage[top=17mm,bottom=16mm,left=18mm,right=18mm,headheight=12pt]{geometry}
\usepackage[no-math]{fontspec}
\setmainfont{XCharter}[Extension=.otf,UprightFont=*-Roman,BoldFont=*-Bold,ItalicFont=*-Italic,BoldItalicFont=*-BoldItalic]
\setsansfont{Archiv0}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-SemiBold,ItalicFont=*-Italic,BoldItalicFont=*-SemiBoldItalic,Scale=0.9]
\usepackage{amsmath,graphicx,multicol,xcolor,colortbl,booktabs,enumitem,fancyhdr,needspace,tikz,pgfplots,ragged2e,array,adjustbox}\pgfplotsset{compat=1.18}\usetikzlibrary{calc}
\newif\ifnolabels
\newsavebox{\wrapbox}
\newcount\wraplines
\newdimen\wrapheight
\definecolor{accent}{HTML}{7A1F3D}
\definecolor{warm}{HTML}{C9A46A}
\definecolor{warmdeep}{HTML}{0F6170}
\definecolor{sage}{HTML}{2A8C99}
\definecolor{ink}{HTML}{23252A}
\definecolor{muted}{HTML}{4D5866}
\definecolor{exam}{HTML}{F6EEDC}
\definecolor{method}{HTML}{2D6A3E}
\definecolor{prerequisite}{HTML}{213A73}
\definecolor{check}{HTML}{9A4420}
\definecolor{methodback}{HTML}{EDF5EE}
\definecolor{prerequisiteback}{HTML}{EDF1F9}
\definecolor{checkback}{HTML}{FAEFE6}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\sffamily\fontsize{8}{10}\selectfont\color{muted} CU-FYUGP PHYSICS \enspace / \enspace NANOSCIENCE \enspace / \enspace XRD}
\fancyhead[R]{\sffamily\fontsize{8}{10}\selectfont\color{muted} WEEK 1 \enspace / \enspace DAY 3 SPECIAL}
\fancyfoot[R]{\sffamily\fontsize{8}{10}\selectfont\color{muted}\thepage}
\renewcommand{\headrulewidth}{0.35pt}
\renewcommand{\headrule}{{\color{sage}\hrule height\headrulewidth}}
\setlength{\columnsep}{7mm}
\setlength{\columnseprule}{0.24pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt plus 1pt}
\setlength{\emergencystretch}{2em}
\setlist[enumerate]{leftmargin=1.7em,itemsep=3pt,topsep=2pt,parsep=0pt}\setlist[itemize]{itemsep=1pt,topsep=3pt,parsep=0pt}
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
  \csname pic@#1\endcsname{\ifcompact.6\linewidth\else.5\linewidth\fi}{\ifcompact9\else10.5\fi}\par\smallskip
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
\newcommand{\StackIllustration}[3]{%
 \par\addvspace{5pt}\def\labeltype{#1}\def\isexample{panelexample}%
 \noindent\begin{minipage}{\linewidth}\setlength{\parskip}{4pt}\ColumnSetting
 {\centering\csname pic@#2\endcsname{.8\linewidth}{7}\par}\smallskip
 \ifx\labeltype\isexample{\sffamily\color{warmdeep}\fontsize{8.2}{10}\selectfont Worked example}\par\fi
 #3\par\end{minipage}\par\addvspace{5pt}}
\newcommand{\Illustration}[3]{\ifcompact\ifcsname sch@#2\endcsname\StackIllustration{#1}{#2}{#3}\else\WrapIllustration{#1}{#2}{#3}\fi\else\SideIllustration{#1}{#2}{#3}\fi}
\newcommand{\SideIllustration}[3]{%
 \par\addvspace{3pt}\noindent
 \def\labeltype{#1}\def\isexample{panelexample}\def\ispcue{panelcue}\def\isfigure{figure}%
 \ifx\labeltype\isexample\def\picwidth{44mm}\ifcsname sch@#2\endcsname\def\picwidth{62mm}\fi\ifcompact\def\picwidth{37mm}\fi\else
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
{\color{accent}\bfseries\fontsize{34}{40}\selectfont Reading an XRD pattern\par}
\vspace{4mm}
{\sffamily\color{ink}\fontsize{16}{22}\selectfont Week 1 · Day 3 special · Rietveld refinement and Williamson–Hall analysis\par}
{\sffamily\color{ink}\fontsize{11}{15}\selectfont Semester VI · B.Sc. Physics (Honours)\par}
\vspace{4mm}
{\sffamily\color{muted}\fontsize{10}{13}\selectfont """ + f"{QUESTION_COUNT} model questions · {practice_total} practice questions · " + edition + r"""\par}
\end{titlepage}
\setcounter{page}{2}
\ReadingTitle{WEEK 1 · DAY 3 SPECIAL}{Contents}
"""
    previous = None
    for number, reading in enumerate(readings, 1):
        if previous != reading.course:
            cover += r"\ReaderHeading{" + escape(reading.course) + "}\n"
            previous = reading.course
        cover += (r"\noindent " + escape(reading.title)
                  + r"\dotfill\pageref{page-reading-" + str(number) + "}\\par\n")
    cover += (r"\bigskip{\small No past paper in the local collection asks about Rietveld or Williamson--Hall analysis, "
              r"so each reading starts with original model questions. The practice questions are also original. "
              r"Answer checks are in the Day 3 special index, outside this book.}\par" "\n")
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


def document_tex(readings, build_dir, pages, compact):
    practice_total = sum(PRACTICE_PER_PYQ[r.course] * len(r.questions) for r in readings)
    output = [PREAMBLE, picture_macros(readings, pages), r"\compacttrue" if compact else r"\compactfalse", r"\begin{document}\ifcompact\def\Needspace#1{}\fi\color{ink}\sizing"]
    output.append(cover_and_contents(readings, compact, practice_total))
    if compact:
        output.append(r"\clearpage\begin{multicols*}{2}\raggedcolumns\ColumnSetting")
    for number, reading in enumerate(readings, 1):
        key = f"reading-{number}"
        number_line = escape(reading.course) + " · " + str(len(reading.questions)) + " model questions"
        if compact:
            output.append(r"\ColumnTitle{page-" + key + "}{" + number_line + "}{" + escape(reading.title) + "}")
        else:
            output.append(r"\clearpage\label{page-" + key + "}")
            output.append(r"\ReadingTitle{" + number_line + "}{" + escape(reading.title) + "}")
        output.append(r"\ReaderHeading{Model questions}")
        output.extend(question_tex(question) for question in reading.questions)
        output.append(notes_tex(reading.notes))
    if compact:
        output.append(r"\end{multicols*}")
    output.append(r"\end{document}")
    return "\n".join(output)


def compile_edition(build_dir, readings, pages, compact):
    name = f"{NAME}_textbook_adapt" if compact else f"{NAME}_textbook"
    filepath = build_dir / f"{name}.tex"
    filepath.write_text(document_tex(readings, build_dir, pages, compact), encoding="utf-8")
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
        pdf.set_metadata({**pdf.metadata, "title": "Reading an XRD pattern — Week 1, Day 3 special",
                          "subject": "CU-FYUGP Semester VI B.Sc. Physics"})
        text = "\n".join(page.get_text() for page in pdf).replace("ꞏ", "·")
        every = [question for reading in readings for question in reading.questions]
        for identifier, kind, _ in every:
            if len(re.findall(rf"Model question {identifier}\s*·\s*{kind}", text)) != 1:
                raise ValueError(f"Missing or repeated model question {identifier}")
        print(f"{document.name}: {len(pdf)} pages, {len(every)} model questions, {len(toc)} bookmarks")
        pdf.save(final, garbage=4, deflate=True)
    return final


def main():
    readings = read_readings()
    total = sum(len(reading.questions) for reading in readings)
    if total != QUESTION_COUNT or any([q[0] for q in r.questions] != r.groups for r in readings):
        raise ValueError(f"Expected {QUESTION_COUNT} model questions matching the reading headers, got {total}")
    for reading in readings:
        practice = reading.notes.split("### Practice", 1)[1]
        found = len(re.findall(r"^\d+\. ", practice, re.M))
        wanted = PRACTICE_PER_PYQ[reading.course] * len(reading.questions)
        if found != wanted:
            raise ValueError(f"{reading.title}: {found} practice items, expected {wanted}")
    used = set(re.findall(r"^@ (?:cue|example|wide) ([\w-]+)", "\n".join(r.notes for r in readings), re.M))
    if used - PANELS.keys() - SCHEMATICS.keys():
        raise ValueError(f"Figures without a drawing: {sorted(used - PANELS.keys() - SCHEMATICS.keys())}")
    with TemporaryDirectory(prefix="fyug-day3-special-") as directory:
        build_dir = Path(directory)
        pages = prepare_art(build_dir, readings)
        outputs = [compile_edition(build_dir, readings, pages, compact) for compact in (False, True)]
        for output in outputs:
            shutil.copyfile(output, DAY / output.name.removeprefix("final-"))


if __name__ == "__main__":
    main()
