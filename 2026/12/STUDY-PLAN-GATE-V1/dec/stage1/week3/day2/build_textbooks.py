"""Build Week 3, Day 2 in two editions with XeLaTeX.

python build_textbooks.py            # writes day1_textbook(.tex/.pdf) and day1_textbook_adapt(.tex/.pdf)

The readings are Markdown with three colour marks for emphasis:
  **term**   defined term (teal bold); a bold label that ends in '.' or ':' is an indigo label
  ==text==   method or result (indigo bold)
  !!text!!   check or common mistake (coral bold)
Boxes:
  > [check N] ...      a numbered check question; under a cue it shares the cue's block.
                       Its title shows N / checks in the reading and a bar with the count for the whole book.
  > [look] Title ...   a "Just look" box with a short derivation; an image inside sits beside it
  $$...$$ in the exam  the formatted expression box
  #### Check answers · <topic>   the answers of one topic, placed one topic later (the last after Practice)
Images: assets/term-cues/* are definition cues and sit at the left of the paragraph before them.
Other images sit beside (single column) or above (two columns) the paragraph that follows them.
A TikZ diagram compiled to assets/<name>.pdf replaces assets/<name>.png in print.
Requires XeLaTeX with tcolorbox, multicol, needspace, tabularx, Libertinus, Inter and Inconsolata.
"""
from pathlib import Path
import re
import subprocess

from PIL import Image
import pymupdf

DAY = Path(__file__).resolve().parent
LESSONS = (
    ("z-score", "Database Management & Warehousing", "GATE DA 2024 · Q.27"),
    ("select-join", "Database Management & Warehousing", "GATE DA 2025 · Q.17"),
    ("seams", "Calculus & Optimization", "GATE DA 2024 · Q.37"),
    ("halving", "Programming, Data Structures & Algorithms", "GATE DA 2024 · Q.40"),
)
TITLE = "One step at a time"
SUBTITLE = "Shift and scale a value, filter and join tables, match pieces at a seam, halve a search"
RUNNING = "WEEK 3  /  DAY 2"

PREAMBLE = r"""
\documentclass[a4paper]{article}
\usepackage[a4paper,top=21mm,bottom=19mm,left=%(margin)s,right=%(margin)s,headsep=6mm,footskip=9mm]{geometry}
\usepackage{fontspec}
\usepackage{unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Semibold,ItalicFont=*-Italic,BoldItalicFont=*-SemiboldItalic]
\setsansfont{Inter}[Extension=.otf,UprightFont=*-Medium,BoldFont=*-Bold,ItalicFont=*-MediumItalic,BoldItalicFont=*-BoldItalic,Scale=0.92]
\setmonofont{Inconsolatazi4}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,Scale=0.98]
\setmathfont{LibertinusMath-Regular.otf}
\usepackage{xcolor,graphicx,tikz,multicol,needspace,array,booktabs,enumitem,fancyhdr,listings,ragged2e,tabularx,colortbl}
\raggedcolumns
\usepackage[most]{tcolorbox}
\usepackage{amsmath}
\usepackage[hidelinks,bookmarksnumbered=false]{hyperref}
\definecolor{cobalt}{HTML}{5B1F5E}\definecolor{magenta}{HTML}{1F5FB0}\definecolor{vermil}{HTML}{D2601A}
\definecolor{ochre}{HTML}{6E8B2A}\definecolor{slate}{HTML}{5C6170}\definecolor{ink}{HTML}{1F1D26}
\definecolor{exambg}{HTML}{E7EEF9}\definecolor{practice}{HTML}{F4EAF4}\definecolor{rulegrey}{HTML}{C9CBD6}
\definecolor{codebg}{HTML}{F3F5F9}\definecolor{numcol}{HTML}{1F5FB0}\definecolor{ansbg}{HTML}{E9F0FA}
\definecolor{tang}{HTML}{E8701A}\definecolor{seebg}{HTML}{EEF3E2}
\color{ink}
\setlength{\parindent}{0pt}
\setlength{\parskip}{%(parskip)s plus 1pt}
\setlength{\columnsep}{7mm}
\setlength{\columnseprule}{0.4pt}
\renewcommand{\columnseprulecolor}{\color{rulegrey}}
\linespread{1.0}
\newcommand{\term}[1]{\textbf{\color{magenta}#1}}
\newcommand{\method}[1]{\textbf{\color{cobalt}#1}}
\newcommand{\warnmark}[1]{\textbf{\color{vermil}#1}}
\newcommand{\lab}[1]{\textbf{\color{cobalt}#1}}
\pagestyle{fancy}\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyhead[L]{\sffamily\bfseries\footnotesize\color{cobalt}GATE DATA SCIENCE \& AI}
\fancyhead[R]{\sffamily\bfseries\footnotesize\color{cobalt}%(running)s}
\fancyfoot[L]{\sffamily\footnotesize\color{slate}\MakeUppercase{%(title)s}}
\fancyfoot[R]{\sffamily\bfseries\footnotesize\color{cobalt}\thepage}
\fancyhead[C]{\begin{tikzpicture}[remember picture,overlay]\draw[ochre,line width=0.9pt]
  ([xshift=%(margin)s,yshift=-15.5mm]current page.north west) -- ([xshift=-%(margin)s,yshift=-15.5mm]current page.north east);\end{tikzpicture}}
\lstdefinestyle{py}{language=Python,basicstyle=\ttfamily\fontsize{%(code)s}\selectfont,backgroundcolor=\color{codebg},
  keywordstyle=\color{cobalt}\bfseries,stringstyle=\color{vermil},commentstyle=\color{magenta}\itshape,
  showstringspaces=false,frame=leftline,rulecolor=\color{ochre},
  framerule=1.6pt,xleftmargin=7pt,framexleftmargin=3pt,aboveskip=5pt,belowskip=5pt,columns=fixed,keepspaces=true,
  basewidth=0.53em,
  emph={print,len,range,append,list,dict,set,None,True,False},emphstyle=\color{ochre!65!black}\bfseries,
  literate={0}{{\textcolor{numcol}{0}}}1 {1}{{\textcolor{numcol}{1}}}1 {2}{{\textcolor{numcol}{2}}}1
    {3}{{\textcolor{numcol}{3}}}1 {4}{{\textcolor{numcol}{4}}}1 {5}{{\textcolor{numcol}{5}}}1
    {6}{{\textcolor{numcol}{6}}}1 {7}{{\textcolor{numcol}{7}}}1 {8}{{\textcolor{numcol}{8}}}1
    {9}{{\textcolor{numcol}{9}}}1}
\newtcolorbox{exambox}[2][]{enhanced,breakable,colback=exambg,colframe=cobalt,boxrule=0pt,leftrule=3.2pt,
  arc=0pt,left=9pt,right=9pt,top=7pt,bottom=7pt,fontupper=\fontsize{%(size)s}{%(lead)s}\selectfont,
  title={\sffamily\bfseries\footnotesize\color{vermil}PREVIOUS-YEAR QUESTION \ \textcolor{ochre}{\textbullet}\ \color{cobalt}#2},
  coltitle=cobalt,colbacktitle=exambg,attach title to upper,after title={\par\smallskip},#1}
\newtcolorbox{practicepart}[1][]{enhanced,colback=practice,frame hidden,boxrule=0pt,sharp corners,
  left=9pt,right=9pt,top=3pt,bottom=3pt,before skip=0pt,after skip=0pt,#1}
\newtcolorbox{checkbox}[4]{enhanced,colback=white,colframe=vermil!70,boxrule=0.5pt,leftrule=2.4pt,
  arc=1.5pt,left=6pt,right=6pt,top=3pt,bottom=3pt,before skip=4pt,after skip=5pt,
  fontupper=\fontsize{%(small)s}\selectfont,
  title={\sffamily\bfseries\scriptsize\color{vermil}CHECK #1 / #2\quad\textcolor{slate}{BOOK #3 / #4}\ \ \begin{tikzpicture}[baseline=0pt]
  \fill[rulegrey!60] (0,0) rectangle (15mm,1.5mm);\fill[ochre] (0,0) rectangle ({15*#3/#4*1mm},1.5mm);\end{tikzpicture}},
  coltitle=vermil,colbacktitle=white,attach title to upper,after title={%(aftercheck)s}}
\newtcolorbox{lookbox}[1]{enhanced,colback=tang!9,colframe=tang,boxrule=0pt,leftrule=2.4pt,arc=0pt,
  left=7pt,right=7pt,top=4pt,bottom=4pt,before skip=5pt,after skip=6pt,
  title={\sffamily\bfseries\scriptsize\color{tang!60!black}JUST LOOK\ \ \textcolor{cobalt}{\textbullet}\ \ \normalfont\sffamily\color{cobalt}#1},
  coltitle=cobalt,colbacktitle=tang!9,attach title to upper,after title={\par\vspace{-2pt}}}
\newtcolorbox{seebox}[1]{enhanced,breakable,colback=seebg,colframe=ochre,boxrule=0pt,leftrule=2.4pt,arc=0pt,
  left=7pt,right=7pt,top=4pt,bottom=5pt,before skip=6pt,after skip=7pt,fontupper=\fontsize{%(small)s}\selectfont,
  title={\sffamily\bfseries\scriptsize\color{ochre!70!black}SEE IT\ \ \textcolor{cobalt}{\textbullet}\ \ \normalfont\sffamily\color{cobalt}#1},
  coltitle=cobalt,colbacktitle=seebg,attach title to upper,after title={\par\smallskip}}
\newtcolorbox{cardbox}[1]{enhanced,colback=white,colframe=cobalt,boxrule=0.9pt,arc=2pt,
  left=8pt,right=8pt,top=5pt,bottom=5pt,before skip=7pt,after skip=7pt,fontupper=\fontsize{%(small)s}\selectfont,
  title={\sffamily\bfseries\footnotesize RULES CARD\ \ \textcolor{tang}{\textbullet}\ \ \normalfont\sffamily #1},
  coltitle=white,colbacktitle=cobalt,toptitle=2pt,bottomtitle=2pt}
\newtcolorbox{exprbox}{enhanced,colback=white,colframe=cobalt!45,boxrule=0.5pt,arc=1.5pt,left=6pt,right=6pt,
  top=2pt,bottom=2pt,before skip=5pt,after skip=5pt,halign=center}
\newtcolorbox{answersbox}[1]{enhanced,breakable,colback=ansbg,colframe=magenta,boxrule=0pt,leftrule=3pt,arc=0pt,
  left=8pt,right=8pt,top=5pt,bottom=5pt,fontupper=\fontsize{%(small)s}\selectfont,before skip=6pt,after skip=6pt,
  title={\sffamily\bfseries\normalsize\color{magenta}Check answers\quad\textcolor{cobalt}{\normalfont\sffamily\small #1}},coltitle=magenta,colbacktitle=ansbg,
  attach title to upper,after title={\par\smallskip}}
\newcommand{\readinghead}{\par\needspace{4\baselineskip}\medskip\leavevmode{\sffamily\Large\bfseries\color{cobalt}Reading}\par
  \nobreak\vspace{-2pt}\leavevmode{\color{ochre}\rule{18mm}{1.4pt}}\par\nobreak\smallskip}
\newcommand{\topic}[1]{\needspace{40mm}\medskip\leavevmode{\sffamily\large\bfseries\color{cobalt}#1}\par\nobreak
  \vspace{1pt}}
\clubpenalty=10000 \widowpenalty=10000
\setlength{\headheight}{15pt}\setlength{\emergencystretch}{1.5em}
%% break only when the space is really short (the package version adds a negative penalty that
%% pulls breaks forward on ragged pages and leaves large gaps)
\makeatletter\renewcommand{\needspace}[1]{\par\penalty0\ifdim\dimexpr\pagegoal-\pagetotal\relax<\dimexpr#1\relax
  \ifdim\pagegoal<\maxdimen\newpage\fi\fi}
%% lists (center, itemize) add a -51 penalty before them; on ragged pages it wins every tie and breaks early
\@beginparpenalty=0 \@endparpenalty=0 \@itempenalty=0 \makeatother
\begin{document}
\fontsize{%(size)s}{%(lead)s}\selectfont
"""


def tex_text(text):
    """Escape LaTeX specials in plain text (math and code are protected before this runs)."""
    text = re.sub(r"\\([_*#\[\]()|`=!])", lambda m: "\x01%d\x01" % ord(m[1]), text)
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("#", r"\#"),
                 ("_", r"\_"), ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"),
                 ("^", r"\textasciicircum{}")):
        text = text.replace(a, b)
    text = re.sub(r"\x01(\d+)\x01", lambda m: {"_": r"\_", "#": r"\#"}.get(chr(int(m[1])), chr(int(m[1]))),
                  text)
    # typographic double quotes
    out, opening = [], True
    for ch in text:
        if ch == '"':
            out.append("“" if opening else "”")
            opening = not opening
        else:
            out.append(ch)
    return "".join(out)


def inline(text, exam=False):
    keep = []

    def stash(value):
        keep.append(value)
        return "\x02%d\x02" % (len(keep) - 1)

    text = re.sub(r"`([^`]+)`", lambda m: stash(r"\texttt{%s}" % tex_text(m[1])), text)
    text = re.sub(r"(?<!\\)\$([^$]+)\$", lambda m: stash("$%s$" % m[1]), text)
    text = tex_text(text)

    def bold(m):
        body = m[1]
        if exam:
            return r"\textbf{%s}" % body
        return (r"\lab{%s}" if body.rstrip().endswith((".", ":")) else r"\term{%s}") % body

    text = re.sub(r"\*\*(.+?)\*\*", bold, text)
    text = re.sub(r"==(.+?)==", lambda m: r"\method{%s}" % m[1], text)
    text = re.sub(r"!!(.+?)!!", lambda m: r"\warnmark{%s}" % m[1], text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*", lambda m: r"\emph{%s}" % m[1], text)
    for _ in range(2):
        text = re.sub(r"\x02(\d+)\x02", lambda m: keep[int(m[1])], text)
    return text


def blocks(markdown):
    """Split Markdown into (kind, payload) blocks."""
    lines = markdown.strip("\n").split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith(("~~~", "```")):
            fence, lang = line[:3], line[3:].strip()
            j = i + 1
            while not lines[j].startswith(fence):
                j += 1
            out.append(("code", (lang, "\n".join(lines[i + 1:j]))))
            i = j + 1
            continue
        if line.strip().startswith("$$"):
            j = i
            body = line.strip()
            while not (body.endswith("$$") and len(body) > 2):
                j += 1
                body += "\n" + lines[j].strip()
            out.append(("display", body[2:-2].strip()))
            i = j + 1
            continue
        if line.startswith(">"):
            j = i
            body = []
            while j < len(lines) and lines[j].startswith(">"):
                body.append(re.sub(r"^> ?", "", lines[j]))
                j += 1
            tag = re.match(r"\[(check (\d+)|look|see|card)\]\s*(.*)", body[0])
            if not tag:
                raise ValueError("unknown box: " + body[0])
            rest = ([tag[3]] if tag[3] else []) + body[1:]
            # an options line starting with (a) is its own paragraph
            rest = sum(([""] + [l] if re.match(r"\(a\) ", l) else [l] for l in rest), [])
            if tag[2]:
                out.append(("check", (int(tag[2]), "\n".join(rest))))
            else:
                out.append((tag[1], (tag[3], "\n".join(body[1:]))))
            i = j
            continue
        if line.startswith("#### Check answers · "):
            out.append(("answers", line.removeprefix("#### Check answers · ").strip()))
            i += 1
            continue
        if line.startswith("### "):
            out.append(("topic", line[4:].strip()))
            i += 1
            continue
        if re.match(r"!\[[^\]]*\]\([^)]+\)\s*$", line):
            alt, src = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line).groups()
            out.append(("image", (alt, src)))
            i += 1
            continue
        if re.match(r"\d+\. ", line):
            items, nums, j = [], [], i
            while j < len(lines) and (re.match(r"\d+\. ", lines[j]) or not lines[j].strip()
                                      or lines[j].startswith("   ")):
                if re.match(r"\d+\. ", lines[j]):
                    width = len(re.match(r"\d+\. ", lines[j])[0])
                    nums.append(int(lines[j][:width - 2]))
                    items.append([lines[j][width:]])
                else:
                    items[-1].append(lines[j][width:] if lines[j].startswith(" " * width) else lines[j].lstrip())
                j += 1
            out.append(("olist", ["\n".join(it).strip("\n") for it in items]))
            NUMBERS[id(out[-1][1])] = nums
            i = j
            continue
        j = i
        while j < len(lines) and lines[j].strip():
            j += 1
        chunk = lines[i:j]
        if all(l.startswith("|") for l in chunk):
            rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in chunk]
            out.append(("table", [r for r in rows if not set("".join(r)) <= set("-: ")]))
        elif all(l.startswith("- ") for l in chunk):
            out.append(("ulist", [l[2:] for l in chunk]))
        else:
            out.append(("para", " ".join(l.strip() for l in chunk)))
        i = j
    return out


NUMBERS = {}


def is_cue(src):
    return src.startswith("assets/term-cues/")


def graphic(src, two):
    path = DAY / src
    if path.suffix == ".png":
        narrow = path.with_name(path.stem + "-narrow.pdf")
        if two and narrow.exists():
            return narrow
        if path.with_suffix(".pdf").exists():
            return path.with_suffix(".pdf")
    return path


def aspect(path):
    if path.suffix == ".pdf":
        import fitz
        rect = fitz.open(path)[0].rect
        return rect.width / rect.height
    with Image.open(path) as im:
        return im.width / im.height


class Edition:
    def __init__(self, two, totals):
        self.two = two
        self.cue = "33mm" if two else "42mm"
        self.size, self.lead = ("9.8", "13.0") if two else ("10.8", "14.4")
        self.checks = []
        self.in_answers = False
        self.totals = totals          # checks in each reading
        self.offset = 0               # checks in the readings before this one
        self.reading_total = 0
        self.topic = None
        self.by_topic = {}

    def check(self, data):
        number, body = data
        # options written one per source line: join them, and keep one per printed line
        stacked = bool(re.search(r"\n\(b\) ", body))
        body = re.sub(r"\n(?=\([b-e]\) )", "  ", body)
        self.checks.append(number)
        self.by_topic.setdefault(self.topic, []).append(number)
        text = self.render(blocks(body)).strip()
        # options: bold coral letters, a quad between options
        text = re.sub(r"(?<![\w$\\{])\(([a-e])\)", r"\\textbf{\\color{vermil}(\1)}", text)
        text = re.sub(r"  +(?=\\textbf\{\\color\{vermil\}\()", r"\\quad ", text)
        # long options: one per line
        line = next((l for l in body.split("\n") if l.lstrip("> ").startswith("(a)")), "")
        plain = re.sub(r"\$([^$]*)\$", lambda m: re.sub(r"\\[a-zA-Z]+|[{}_^ ]", "", m[1]), line)
        longest = max((len(o) for o in re.split(r"\([a-e]\)", plain)), default=0)
        if stacked or longest > (24 if self.two else 34):
            text = text.replace(r"\quad \textbf{\color{vermil}(", r"\newline\textbf{\color{vermil}(")
        return (r"\begin{checkbox}{%d}{%d}{%d}{%d}\RaggedRight " % (number, self.reading_total, self.offset + number,
                                                               sum(self.totals)) + text + r"\end{checkbox}")

    def look(self, data):
        title, body = data
        # reasons (after &&) in slate; in two columns each reason drops to its own line under its step
        if self.two:
            body = re.sub(r"&&(.*?)(?=\\\\|\\end\{aligned\})",
                          lambda m: r"\\[-2pt] &\quad {\color{slate}%s}" % m[1], body)
        else:
            body = re.sub(r"&&(.*?)(?=\\\\|\\end\{aligned\})", lambda m: r"&&{\color{slate}%s}" % m[1], body)
        size = r"\small" if self.two else ""
        parts = blocks(body)
        pics = [d for k, d in parts if k == "image"]
        inner = self.render([(k, d) for k, d in parts if k != "image"])
        if pics:
            path = graphic(pics[0][1], self.two)
            if self.two:
                inner = (r"\par{\centering\includegraphics[width=0.62\linewidth,height=34mm,keepaspectratio]{%s}\par}"
                         % path) + inner
            else:
                inner = (r"\noindent\begin{minipage}[c]{0.34\linewidth}\centering\includegraphics[width=\linewidth,"
                         r"height=42mm,keepaspectratio]{%s}\end{minipage}\hfill\begin{minipage}[c]{0.62\linewidth}%s"
                         r"\end{minipage}" % (path, inner))
        return (r"\begin{lookbox}{%s}" % inline(title) + size + inner + r"\end{lookbox}")

    def see(self, data):
        title, body = data
        rows = [r.strip("\n") for r in re.split(r"\n<==>\n", body)]   # <==> stacks parts in every edition
        saved = self.in_answers
        self.in_answers = True          # pictures inside the box stay small

        def part(src):
            items = blocks(src)
            out = []
            for k, d in items:
                if k == "image":
                    out.append(r"\par{\centering\includegraphics[width=\linewidth,height=%s,keepaspectratio]{%s}\par}"
                               % ("40mm" if self.two else "46mm", graphic(d[1], self.two)))
                elif k == "table":
                    out.append(self.table(d))
                elif k == "display":
                    out.append(r"\[%s\]" % d)
                else:
                    out.append(self.render([(k, d)]))
            return "\n".join(out)

        def row(src):
            cols = [c.strip("\n") for c in re.split(r"\n<->\n", src)]
            if len(cols) == 1 or self.two:
                return r"\par\medskip ".join(part(c) for c in cols)
            gap = 0.035
            w = (1 - gap * (len(cols) - 1)) / len(cols)
            return r"\noindent" + (r"\hspace{%.3f\linewidth}" % gap).join(
                r"\begin{minipage}[t]{%.3f\linewidth}\vspace{0pt}\RaggedRight %s\end{minipage}" % (w, part(c))
                for c in cols)

        inner = r"\par\medskip ".join(row(r) for r in rows)
        self.in_answers = saved
        return r"\begin{seebox}{%s}\RaggedRight " % inline(title) + inner + r"\end{seebox}"

    def card(self, data):
        title, body = data
        items = blocks(body)
        rows = items[0][1]
        text = r"\begin{enumerate}[label=\textbf{\sffamily\color{tang}\arabic*},leftmargin=13pt,itemsep=2pt,topsep=0pt]" + \
            "".join(self.item(x) for x in rows) + r"\end{enumerate}"
        return r"\begin{cardbox}{%s}\RaggedRight " % inline(title) + text + r"\end{cardbox}"

    def cue_block(self, text, cues, check=""):
        width = float(self.cue.removesuffix("mm"))
        tall = sum(width / aspect(graphic(c, self.two)) for c in cues) + 3
        pics = "\\\\[3pt]".join(r"\includegraphics[width=%s]{%s}" % (self.cue, graphic(c, self.two)) for c in cues)
        if self.two:
            # the picture hangs at the left of the first lines; the text wraps beside it and then under it
            rows = int(tall * 2.845 / 13.0 + 0.95)
            # text box 2 wraps beside the pictures (box 0); if the text is shorter, pad below it
            body = (r"\sbox0{\begin{minipage}[t]{%s}\vspace{0pt}%s\end{minipage}}" % (self.cue, pics) +
                    r"\sbox2{\begin{minipage}[t]{\linewidth}\RaggedRight\hangindent=\dimexpr%s+3mm\relax"
                    r"\hangafter=-%d\noindent\makebox[0pt][r]{\raisebox{\dimexpr\ht\strutbox-\ht0}[0pt][0pt]"
                    r"{\usebox0}\hspace{3mm}}%s\par\end{minipage}}" % (self.cue, rows, text) +
                    r"\par\noindent\usebox2\par\ifdim\dimexpr\ht2+\dp2\relax<\dimexpr\ht0+\dp0\relax"
                    r"\nointerlineskip\noindent\rule{0pt}{\dimexpr\ht0+\dp0-\ht2-\dp2+2pt\relax}\par\fi")
            # keep the check in the same column as its cue
            # measure the real picture column: the hanging pictures have no height of their own on the page
            body = body.replace(r"\par\noindent\usebox2", r"\par\needspace{\dimexpr\ht0+\dp0+%dmm\relax}\noindent\usebox2"
                                % (16 if check else 4), 1)
            return r"\par\needspace{%dmm}" % round(tall + 22) + body + (r"\par\nobreak" + check if check else "") + \
                r"\par\addvspace{6pt}"
        keep = r"\needspace{%dmm}" % round(tall)
        return (r"\par%s\noindent\begin{minipage}[t]{%s}\vspace{0pt}%s\end{minipage}\hfill"
                r"\begin{minipage}[t]{\dimexpr\linewidth-%s-3.5mm\relax}\vspace{1pt}\RaggedRight %s%s\end{minipage}\par"
                r"\addvspace{6pt}" % (keep, self.cue, pics, self.cue, text, check))

    def figure(self, src, alt, follower=None):
        path = graphic(src, self.two)
        if Path(src).name.startswith("setup-"):
            # small setup diagrams for the check questions: never wider than needed
            # one scale for all exact diagrams, so their labels print at one size
            room = 84 if self.two else 176
            natural = pymupdf.open(path)[0].rect.width / 2.835 if path.suffix == ".pdf" else room * 0.6
            width = "%.1fmm" % min(1.35 * natural, room)
            keep = "" if self.two else r"\needspace{40mm}"
            pic = (r"\par%s\begin{center}\includegraphics[width=%s,height=%s,keepaspectratio]{%s}"
                   r"\end{center}\par" % (keep, width, "70mm" if self.two else "88mm", path))
            return pic + ("\n" + follower if follower else "")
        ratio = aspect(path)
        wide = ratio > 2.2 or path.suffix == ".pdf"
        if self.two or wide or follower is None:
            if self.two:
                width = r"\linewidth" if wide else r"0.66\linewidth"
                limit = ("45mm" if self.in_answers else "82mm") if path.name.endswith("-narrow.pdf") \
                    else "56mm" if wide else "36mm"
            else:
                width = r"\linewidth" if ratio > 3.5 else r"0.78\linewidth" if wide else r"0.5\linewidth"
                if self.in_answers:
                    width = r"0.55\linewidth"
                limit = "70mm"
            if self.two:
                pic = (r"\par\vspace{3pt}{\centering\includegraphics[width=%s,height=%s,keepaspectratio]{%s}\par}"
                       r"\vspace{5pt}" % (width, limit, path))
                return pic + ("\n" + follower if follower else "")
            pic = (r"\par\needspace{%s}\begin{center}\includegraphics[width=%s,height=%s,keepaspectratio]{%s}"
                   r"\end{center}\par" % (limit, width, limit, path))
            return pic + ("\n" + follower if follower else "")
        share = 0.40 if ratio > 1.5 else 0.31
        return (r"\par\needspace{48mm}\noindent\begin{minipage}[c]{%.2f\linewidth}\includegraphics[width=\linewidth,"
                r"height=60mm,keepaspectratio]{%s}\end{minipage}\hfill\begin{minipage}[c]{%.2f\linewidth}%s"
                r"\end{minipage}\par\addvspace{6pt}" % (share, path, 0.96 - share, follower))

    def first_height(self, rest):
        """Rough height in mm of the block after a heading, so the heading never ends a page alone."""
        if not rest:
            return 0
        kind, data = rest[0]
        if kind == "para" and len(rest) > 1 and rest[1][0] == "image" and is_cue(rest[1][1][1]):
            width = float(self.cue.removesuffix("mm"))
            return round(width / aspect(graphic(rest[1][1][1], self.two))) + 4
        if kind == "image" and not is_cue(data[1]):
            return self.fig_height(data[1], len(rest) > 1 and rest[1][0] == "para") + 6
        if kind == "code":
            return round(data[1].count("\n") * 4.2) + 8
        if kind == "para" and len(rest) > 1 and rest[1][0] == "table":
            return 14 + len(rest[1][1]) * (8 if self.two else 5)
        return 14

    def fig_height(self, src, has_follower):
        """Printed height in mm of a non-cue figure, following the rules in figure()."""
        path = graphic(src, self.two)
        ratio = aspect(path)
        wide = ratio > 2.2 or path.suffix == ".pdf"
        line = 85.0 if self.two else 176.0
        if self.two:
            width = line if wide else 0.66 * line
            limit = (45 if self.in_answers else 82) if path.name.endswith("-narrow.pdf") else 56 if wide else 36
        elif wide or not has_follower:
            width = line if ratio > 3.5 else 0.78 * line if wide else 0.5 * line
            limit = 70
        else:
            width, limit = (0.40 if ratio > 1.5 else 0.31) * line, 60
        return round(min(limit, width / ratio))

    def options(self, items):
        cells = [inline(item) for item in items]
        plain = [re.sub(r"\$([^$]*)\$", lambda m: re.sub(r"\\[a-zA-Z]+|[{}_^]", "", m[1]), item) for item in items]
        longest = max(len(p) for p in plain)
        if longest < 16 and not self.two or longest < 12:
            return (r"\par\noindent\begin{tabular*}{\linewidth}{@{}" + "@{\\extracolsep{\\fill}}l" * len(cells) +
                    r"@{}}" + " & ".join(cells) + r"\end{tabular*}\par")
        if longest < (26 if self.two else 38):
            rows = [cells[k:k + 2] for k in range(0, len(cells), 2)]
            body = r"\\[3pt]".join(" & ".join(r) for r in rows)
            return r"\par\noindent\begin{tabular*}{\linewidth}{@{}p{0.47\linewidth}p{0.47\linewidth}@{}}%s\end{tabular*}\par" % body
        return (r"\begin{itemize}[leftmargin=0pt,label={},itemsep=3pt,topsep=2pt]" +
                "".join(r"\item " + c for c in cells) + r"\end{itemize}")

    def item(self, text):
        """One list item: its first paragraph inline, sub-parts a), b) ... on their own lines, then nested blocks."""
        lines = text.split("\n")
        parts = [l for l in lines if re.match(r"[a-e]\) ", l)]
        if parts:
            lead = [l for l in lines if not re.match(r"[a-e]\) ", l)]
            out = r"\item " + inline(" ".join(l.strip() for l in lead))
            for part in parts:
                out += (r"\par\vspace{1pt}\hangindent=14pt\hangafter=1\noindent\makebox[14pt][l]{\method{%s}}%s"
                        % (part[:2], inline(part[3:])))
            return out
        parts = blocks(text)
        head = inline(parts[0][1]) if parts and parts[0][0] == "para" else ""
        rest = parts[1:] if head else parts
        return r"\item " + head + (self.render(rest) if rest else "")

    def answers(self, topic, keys):
        numbers = NUMBERS[id(keys)]
        if numbers != self.by_topic.get(topic):
            raise ValueError(f"answers for {topic!r} are {numbers}, checks are {self.by_topic.get(topic)}")
        self.answered.append(topic)
        self.in_answers = True
        body = "".join(r"\item[\textbf{\sffamily\color{magenta}%d.}]" % n + self.item(k).removeprefix(r"\item ")
                       for n, k in zip(numbers, keys))
        self.in_answers = False
        keep = min(len(numbers), 8) * 1.4 + 3     # a short key never leaves one line alone on the next page
        return (r"\par\needspace{%.1f\baselineskip}\begin{answersbox}{%s}\RaggedRight\begin{itemize}[leftmargin=19pt,labelsep=4pt,itemsep=1.5pt,"
                r"topsep=0pt]" % (keep, inline(topic)) + body + r"\end{itemize}\end{answersbox}")

    def table(self, rows):
        cols = len(rows[0])
        plain = [[re.sub(r"\$[^$]*\$", "xxx", c) for c in r] for r in rows]
        widest = [max(len(r[k]) for r in plain) for k in range(cols)]
        limit = 24 if self.two else 34
        wrap = [w > limit for w in widest]
        if not any(wrap) and sum(widest) > (46 if self.two else 80):
            wrap[widest.index(max(widest))] = True
        spec = "@{}" + "".join(r">{\RaggedRight\arraybackslash}X" if w else "l" for w in wrap) + "@{}"
        head = " & ".join(r"\leavevmode\textcolor{cobalt}{\sffamily\bfseries %s}" % inline(c) for c in rows[0])
        body = r"\\ ".join(" & ".join(inline(c) for c in r) for r in rows[1:])
        size = r"\fontsize{8.8}{11.2}\selectfont" if self.two else r"\fontsize{9.6}{12.2}\selectfont"
        env = "tabularx" if any(wrap) else "tabular*"
        return (r"\par\smallskip\noindent{%s\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.22}"
                r"\begin{%s}{\linewidth}{%s}\arrayrulecolor{ochre}\toprule %s\\ \arrayrulecolor{rulegrey}\midrule"
                r" %s\\ \arrayrulecolor{ochre}\bottomrule\end{%s}}\par\smallskip" % (
                    size, env, spec if any(wrap) else spec.replace("@{}l", "@{}l@{\\extracolsep{\\fill}}", 1),
                    head, body, env))

    def render(self, items, exam=False):
        out, i = [], 0
        while i < len(items):
            kind, data = items[i]
            nxt = items[i + 1] if i + 1 < len(items) else (None, None)
            if kind == "answers":
                out.append(self.answers(data, items[i + 1][1]))
                i += 2
                continue
            if kind == "topic":
                self.topic = data
                first = not any(k == "topic" for k, _ in items[:i])
                # keep the heading with its first block (for the first topic, also with the reading head)
                need = "" if self.two else r"\par\needspace{%dmm}" % ((30 if first else 14) + self.first_height(items[i + 1:]))
                out.append(need + r"\topic{%s}" % inline(data))
                i += 1
                continue
            elif kind == "para":
                cues = []
                j = i + 1
                while j < len(items) and items[j][0] == "image" and is_cue(items[j][1][1]):
                    cues.append(items[j][1][1])
                    j += 1
                text = inline(data, exam)
                if nxt[0] == "table" and not exam and not cues:
                    out.append(r"\par\noindent\begin{minipage}{\linewidth}\setlength{\parskip}{4pt}" + text +
                               self.table(nxt[1]) + r"\end{minipage}\par\medskip")
                    i += 2
                    continue
                if nxt[0] in ("display", "code") and not exam and not self.two:
                    lines = data.count(" ") // (9 if self.two else 16) + 1
                    extra = nxt[1][1].count("\n") + 2 if nxt[0] == "code" else 3
                    if lines + extra < 26:
                        out.append(r"\par\needspace{%d\baselineskip}" % (lines + extra))
                if cues and not exam:
                    check = ""
                    if j < len(items) and items[j][0] == "check":
                        check = self.check(items[j][1])
                        j += 1
                    out.append(self.cue_block(text, cues, check))
                    i = j
                    continue
                out.append(r"\par " + text + r"\par")
            elif kind == "image":
                alt, src = data
                if exam:
                    width = r"0.62\linewidth" if self.two else r"0.46\linewidth"
                    out.append(r"\par\begin{center}\includegraphics[width=%s]{%s}\end{center}\par" % (
                        width, graphic(src, self.two)))
                elif is_cue(src):
                    out.append(self.cue_block("", [src]))
                elif nxt[0] == "para":
                    follower_cues = i + 2 < len(items) and items[i + 2][0] == "image" and is_cue(items[i + 2][1][1])
                    if follower_cues:
                        out.append(self.figure(src, alt))
                    else:
                        out.append(self.figure(src, alt, inline(nxt[1])))
                        i += 1
                else:
                    out.append(self.figure(src, alt))
            elif kind == "display":
                if exam:
                    out.append(r"\begin{exprbox}\sbox0{$\displaystyle %s$}\ifdim\wd0>\linewidth\resizebox{\linewidth}{!}{\usebox0}"
                               r"\else\usebox0\fi\end{exprbox}" % data)
                else:
                    out.append(r"\[%s\]" % data)
            elif kind == "check":
                out.append(r"\par" + self.check(data))
            elif kind == "look":
                out.append(r"\par" + self.look(data))
            elif kind == "see":
                out.append(r"\par" + self.see(data))
            elif kind == "card":
                out.append(r"\par" + self.card(data))
            elif kind == "ulist":
                out.append(self.options(data) if exam else r"\begin{itemize}[itemsep=2pt]" +
                           "".join(r"\item " + inline(x) for x in data) + r"\end{itemize}")
            elif kind == "olist":
                out.append(r"\begin{enumerate}[label=\textbf{\color{cobalt}\arabic*.},leftmargin=16pt,"
                           r"itemsep=2pt,topsep=3pt]" + "".join(self.item(x) for x in data) +
                           r"\end{enumerate}")
            elif kind == "table":
                out.append(self.table(data))
            elif kind == "code":
                lang, code = data
                style = "style=py" if lang.startswith("py") else r"basicstyle=\ttfamily\small"
                n = code.count("\n") + 1
                keep = r"\par\needspace{%d\baselineskip}" % (n + 2) if n < 30 and not exam else ""
                listing = r"\begin{lstlisting}[%s]" % style + "\n" + code + "\n" + r"\end{lstlisting}"
                if self.two and not exam and n < 30:
                    glue = r"\par\nobreak" if i and items[i - 1][0] == "para" else r"\par"
                    listing = glue + r"\noindent\begin{minipage}{\linewidth}" + listing + r"\end{minipage}\par"
                    keep = ""
                out.append(keep + listing)
            i += 1
        return "\n".join(out)

    def practice(self, problems):
        if len(problems) != 4:
            raise ValueError("Each reading needs exactly four practice problems")
        label = r"label={\sffamily\bfseries\color{vermil}\arabic*.},leftmargin=15pt,topsep=0pt,start=%d"
        parts = []
        for k, prob in enumerate(problems, 1):
            opts = ["top=7pt", "arc=2pt", "sharp corners=south"] if k == 1 else []
            if k == 4:
                opts = ["bottom=7pt", "arc=2pt", "sharp corners=north"]
            head = (r"{\sffamily\bfseries\large\color{cobalt}Practice\par\vspace{-2pt}"
                    r"{\color{ochre}\rule{\linewidth}{0.8pt}}}\par\smallskip") if k == 1 else ""
            parts.append(r"\begin{practicepart}[%s]\RaggedRight " % ",".join(opts) + head +
                         r"\begin{enumerate}[%s]" % (label % k) + self.item(prob) + r"\end{enumerate}\end{practicepart}")
        return r"\par\medskip" + "\n\\penalty0\\nointerlineskip\n".join(parts) + r"\par\medskip"

    def chapter(self, k, slug, discipline, question):
        source = (DAY / f"{slug}.md").read_text()
        title, body = source.removeprefix("# ").split("\n## Previous-year question\n", 1)
        exam, body = body.split("\n## Reading\n", 1)
        reading, practice = body.split("\n## Practice\n", 1)
        title = title.strip()
        self.offset = sum(self.totals[:k])
        self.reading_total = self.totals[k]
        self.checks, self.by_topic, self.answered, self.topic = [], {}, [], None
        lines = [r"\par\needspace{0.4\textheight}" + (r"\bigskip" if k else "")]
        lines.append(r"\pdfbookmark[1]{%s}{%s}" % (title, slug))
        kicker = r"{\sffamily\bfseries\footnotesize\color{vermil}\MakeUppercase{%s}}\par\smallskip" % tex_text(discipline)
        if self.two:
            lines.append(r"\noindent\parbox{\linewidth}{" + kicker + r"\noindent\colorbox{cobalt}{\parbox{\dimexpr\linewidth-2\fboxsep}"
                         r"{\vspace{3pt}\RaggedRight{\sffamily\fontsize{15}{18.5}\selectfont\bfseries\color{white}%s}\vspace{3pt}}}}"
                         r"\par\nobreak\medskip\nobreak" % tex_text(title))
        else:
            lines.append(kicker + r"\noindent\colorbox{cobalt}{\parbox{\dimexpr\linewidth-2\fboxsep}{\vspace{5pt}"
                         r"\hspace{3pt}{\sffamily\fontsize{21}{26}\selectfont\bfseries\color{white}%s}\vspace{5pt}}}\par\medskip"
                         % tex_text(title))
        lines.append(r"\begin{exambox}{%s}\RaggedRight " % question + self.render(blocks(exam), exam=True) + r"\end{exambox}")
        first = blocks(reading)
        need = 0 if self.two or first[0][0] != "topic" else 40 + self.first_height(first[1:])
        lines.append((r"\needspace{%dmm}" % need if need else "") + r"\readinghead")
        lines.append(self.render(blocks(reading)))
        if self.checks != list(range(1, len(self.checks) + 1)) or len(self.checks) != self.reading_total:
            raise ValueError(f"{slug}: checks are not numbered 1..n: {self.checks}")
        items = blocks(practice)
        problems = items[0][1]
        lines.append(self.practice(problems))
        lines.append(self.render(items[1:]))
        topics = list(self.by_topic)
        if self.answered != topics[:-1] + topics[-1:]:
            raise ValueError(f"{slug}: answer blocks {self.answered} do not follow topics {topics}")
        return "\n".join(lines)

    def cover(self):
        art = DAY / "textbook-designs" / "cover.jpg"
        return (r"""\thispagestyle{empty}
\begin{tikzpicture}[remember picture,overlay]
\node[anchor=center,inner sep=0] at (current page.center) {\includegraphics[width=\paperwidth,height=\paperheight,keepaspectratio=false]{%s}};
\end{tikzpicture}
\vspace*{2mm}\hspace*{4mm}\begin{minipage}{168mm}\raggedright
{\sffamily\bfseries\small\color{vermil}GATE DATA SCIENCE \& AI \quad/\quad %s}\par\vspace{5mm}
{\color{ochre}\rule{34mm}{2.2pt}}\par\vspace{9mm}
{\sffamily\fontsize{38}{44}\selectfont\bfseries\color{cobalt}%s\par}\vspace{6mm}
{\large\itshape\color{magenta}%s\par}\vspace{4mm}
{\sffamily\small\color{slate}%s\par}
\end{minipage}
\clearpage
""" % (art, RUNNING.replace("  ", " "), TITLE, SUBTITLE,
       "Single-column edition" if not self.two else "Two-column edition"))

    def document(self):
        margin = "15mm" if self.two else "17mm"
        head = PREAMBLE % {"margin": margin, "size": self.size, "lead": self.lead, "running": RUNNING,
                           "code": "8.8}{11.0" if self.two else "10.2}{12.8", "parskip": "4pt" if self.two else "5pt",
                           "title": TITLE, "examsize": "normalsize",
                           "aftercheck": r"\par\smallskip" if self.two else r"\quad",
                           "small": "9.0}{11.8" if self.two else "10.0}{13.0"}
        body = "\n".join(self.chapter(k, *lesson) for k, lesson in enumerate(LESSONS))
        if self.two:
            # a breakable box splits badly inside multicols; the answer boxes are shorter than a column
            head = head.replace(r"\newtcolorbox{answersbox}[1]{enhanced,breakable,", r"\newtcolorbox{answersbox}[1]{enhanced,")
            head = head.replace(r"\newtcolorbox{seebox}[1]{enhanced,breakable,", r"\newtcolorbox{seebox}[1]{enhanced,")
            # inside multicols \pagegoal does not describe the column, so a space test cannot work there;
            # without it, the \nobreak after headings keeps each heading with what follows
            head = head.replace(r"\begin{document}", r"\renewcommand{\needspace}[1]{\par}" + "\n" + r"\begin{document}", 1)
            body = r"\begin{multicols*}{2}\RaggedRight " + body + r"\end{multicols*}"
        return "\n".join([head, self.cover(), body, r"\end{document}"])


def prepare_cover():
    src = DAY / "textbook-designs" / "cover.png"
    dst = DAY / "textbook-designs" / "cover.jpg"
    if src.exists() and (not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime):
        Image.open(src).convert("RGB").save(dst, quality=86, optimize=True)


def main():
    prepare_cover()
    totals = [(DAY / f"{slug}.md").read_text().count("> [check ") for slug, _, _ in LESSONS]
    for two, name in ((False, "day2_textbook"), (True, "day2_textbook_adapt")):
        (DAY / f"{name}.tex").write_text(Edition(two, totals).document())
        for _ in range(2):
            run = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", f"{name}.tex"],
                                 cwd=DAY, capture_output=True, text=True, errors="replace")
            if run.returncode:
                print(run.stdout[-3000:])
                raise SystemExit(f"XeLaTeX failed for {name}")
        log = (DAY / f"{name}.log").read_text(errors="replace")
        over = [float(v) for v in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log)]
        tall = [float(v) for v in re.findall(r"Overfull \\vbox \(([\d.]+)pt too high\)", log)]
        missing = sorted(set(re.findall(r"Missing character: There is no (.) ", log)))
        if tall:
            print(f"{name}: overfull pages {tall} pt")
        if missing:
            print(f"{name}: missing characters {missing}")
        if any(v > 1.0 for v in over):
            raise SystemExit(f"{name}: overfull lines {sorted(over)[-5:]} pt; see {name}.log")
        for junk in (".aux", ".log", ".out"):
            (DAY / f"{name}{junk}").unlink(missing_ok=True)
        print("built", name + ".pdf", f"{sum(totals)} checks")


if __name__ == "__main__":
    main()
