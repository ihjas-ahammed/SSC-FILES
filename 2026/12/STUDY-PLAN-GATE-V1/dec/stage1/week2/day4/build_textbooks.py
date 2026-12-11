"""Build Week 2, Day 4 in two editions with XeLaTeX.

python build_textbooks.py            # writes day4_textbook(.tex/.pdf) and day4_textbook_adapt(.tex/.pdf)

The readings are Markdown with three colour marks for emphasis:
  **term**   defined term (magenta bold); a bold label that ends in '.' or ':' is a cobalt label
  ==text==   method or result (cobalt bold)
  !!text!!   check or common mistake (vermilion bold)
Boxes (remake after the Day 2 review):
  > [check N] ...      a numbered check question; under a cue it shares the cue's block
  > [look] Title ...   a "Just look" box with a short derivation; an image inside sits beside it
  $$...$$ in the exam  the formatted expression box
  ## Check answers     numbered answers, printed in a box between the Reading and the Practice
Images: assets/term-cues/* are definition cues and sit at the left of the paragraph before them.
Other images sit beside (single column) or above (two columns) the paragraph that follows them.
A TikZ diagram compiled to assets/<name>.pdf replaces assets/<name>.png in print.
Requires XeLaTeX with tcolorbox, multicol, listings, needspace, tabularx, Erewhon, Cooper Hewitt and Inconsolata.
"""
from pathlib import Path
import re
import subprocess

from PIL import Image

DAY = Path(__file__).resolve().parent
LESSONS = (
    ("root-limits", "Calculus & Optimization", "GATE DA 2025 · Q.32"),
    ("all-ones", "Linear Algebra", "GATE DA 2025 · Q.13"),
    ("equivalence", "General Aptitude", "GATE DA 2025 · Q.15"),
    ("bayes-boxes", "Machine Learning", "GATE DA 2025 · Q.31"),
)
TITLE = "Rewrite it until the answer shows"
SUBTITLE = "Conjugates, the all-ones vector, equivalent columns and Bayes' theorem"
RUNNING = "WEEK 2  /  DAY 4"

PREAMBLE = r"""
\documentclass[a4paper]{article}
\usepackage[a4paper,top=21mm,bottom=19mm,left=%(margin)s,right=%(margin)s,headsep=6mm,footskip=9mm]{geometry}
\usepackage{fontspec}
\usepackage{unicode-math}
\setmainfont{Erewhon}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,ItalicFont=*-Italic,BoldItalicFont=*-BoldItalic]
\setsansfont{CooperHewitt}[Extension=.otf,UprightFont=*-Book,BoldFont=*-Semibold,ItalicFont=*-BookItalic,BoldItalicFont=*-SemiboldItalic]
\setmonofont{Inconsolatazi4}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,Scale=0.95]
\setmathfont{Erewhon-Math.otf}
\usepackage{xcolor,graphicx,tikz,multicol,needspace,array,booktabs,enumitem,fancyhdr,listings,ragged2e,tabularx,colortbl}
\raggedcolumns
\usepackage[most]{tcolorbox}
\usepackage[hidelinks,bookmarksnumbered=false]{hyperref}
\definecolor{cobalt}{HTML}{1F3F9A}\definecolor{magenta}{HTML}{B0185E}\definecolor{vermil}{HTML}{D9481F}
\definecolor{ochre}{HTML}{E2A21E}\definecolor{slate}{HTML}{5E6B7D}\definecolor{ink}{HTML}{24262C}
\definecolor{exambg}{HTML}{E8EEFA}\definecolor{practice}{HTML}{FBF1D6}\definecolor{rulegrey}{HTML}{BAC3D2}
\definecolor{codebg}{HTML}{F3F5FB}\definecolor{numcol}{HTML}{0F7A8A}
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
\newtcolorbox{checkbox}[1]{enhanced,colback=white,colframe=vermil!70,boxrule=0.5pt,leftrule=2.4pt,
  arc=1.5pt,left=6pt,right=6pt,top=3pt,bottom=3pt,before skip=4pt,after skip=5pt,
  fontupper=\fontsize{%(small)s}\selectfont,
  title={\sffamily\bfseries\scriptsize\color{vermil}CHECK #1},coltitle=vermil,colbacktitle=white,
  attach title to upper,after title={\ \ }}
\newtcolorbox{lookbox}[1]{enhanced,colback=ochre!9,colframe=ochre,boxrule=0pt,leftrule=2.4pt,arc=0pt,
  left=7pt,right=7pt,top=4pt,bottom=4pt,before skip=5pt,after skip=6pt,
  title={\sffamily\bfseries\scriptsize\color{ochre!55!black}JUST LOOK\ \ \textcolor{cobalt}{\textbullet}\ \ \normalfont\sffamily\color{cobalt}#1},
  coltitle=cobalt,colbacktitle=ochre!9,attach title to upper,after title={\par\vspace{-2pt}}}
\newtcolorbox{exprbox}{enhanced,colback=white,colframe=cobalt!45,boxrule=0.5pt,arc=1.5pt,left=6pt,right=6pt,
  top=2pt,bottom=2pt,before skip=5pt,after skip=5pt,halign=center}
\newtcolorbox{answersbox}{enhanced,breakable,colback=magenta!6,colframe=magenta,boxrule=0pt,leftrule=3pt,arc=0pt,
  left=8pt,right=8pt,top=5pt,bottom=5pt,fontupper=\fontsize{%(small)s}\selectfont,
  title={\sffamily\bfseries\large\color{magenta}Check answers},coltitle=magenta,colbacktitle=magenta!6,
  attach title to upper,after title={\par\smallskip}}
\newcommand{\readinghead}{\par\needspace{4\baselineskip}\medskip\leavevmode{\sffamily\Large\bfseries\color{cobalt}Reading}\par
  \nobreak\vspace{-2pt}\leavevmode{\color{ochre}\rule{18mm}{1.4pt}}\par\nobreak\smallskip}
\newcommand{\topic}[1]{\par\penalty-50\medskip\leavevmode{\sffamily\large\bfseries\color{cobalt}#1}\par\nobreak
  \vspace{1pt}}
\clubpenalty=10000 \widowpenalty=10000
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
            tag = re.match(r"\[(check (\d+)|look)\]\s*(.*)", body[0])
            if not tag:
                raise ValueError("unknown box: " + body[0])
            rest = ([tag[3]] if tag[3] else []) + body[1:]
            # an options line starting with (a) is its own paragraph
            rest = sum(([""] + [l] if re.match(r"\(a\) ", l) else [l] for l in rest), [])
            if tag[2]:
                out.append(("check", (int(tag[2]), "\n".join(rest))))
            else:
                out.append(("look", (tag[3], "\n".join(body[1:]))))
            i = j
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
            items, j = [], i
            while j < len(lines) and (re.match(r"\d+\. ", lines[j]) or not lines[j].strip()
                                      or lines[j].startswith("   ")):
                if re.match(r"\d+\. ", lines[j]):
                    width = len(re.match(r"\d+\. ", lines[j])[0])
                    items.append([lines[j][width:]])
                else:
                    items[-1].append(lines[j][width:] if lines[j].startswith(" " * width) else lines[j].lstrip())
                j += 1
            out.append(("olist", ["\n".join(it).strip("\n") for it in items]))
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
    def __init__(self, two):
        self.two = two
        self.cue = "33mm" if two else "42mm"
        self.size, self.lead = ("9.8", "13.0") if two else ("10.8", "14.4")
        self.checks = []
        self.in_answers = False

    def check(self, data):
        number, body = data
        self.checks.append(number)
        text = self.render(blocks(body)).strip()
        # options: bold vermil letters, a quad between options
        text = re.sub(r"(?<![\w$\\{])\(([a-e])\)", r"\\textbf{\\color{vermil}(\1)}", text)
        text = re.sub(r"  +(?=\\textbf\{\\color\{vermil\}\()", r"\\quad ", text)
        return r"\begin{checkbox}{%d}" % number + text + r"\end{checkbox}"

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

    def cue_block(self, text, cues, check=""):
        width = float(self.cue.removesuffix("mm"))
        tall = sum(width / aspect(graphic(c, self.two)) for c in cues) + 3
        pics = "\\\\[3pt]".join(r"\includegraphics[width=\linewidth]{%s}" % graphic(c, self.two) for c in cues)
        keep = "" if self.two else r"\needspace{%dmm}" % round(tall)
        inside, after = ("", check) if self.two else (check, "")
        # in two columns the check follows the cue block; \nobreak keeps it in the same column
        glue = r"\nobreak" if after else ""
        return (r"\par%s\noindent\begin{minipage}[t]{%s}\vspace{0pt}%s\end{minipage}\hfill"
                r"\begin{minipage}[t]{\dimexpr\linewidth-%s-3.5mm\relax}\vspace{1pt}%s%s\end{minipage}\par"
                r"%s\addvspace{6pt}%s" % (keep, self.cue, pics, self.cue, text, inside, glue, after))

    def figure(self, src, alt, follower=None):
        path = graphic(src, self.two)
        if Path(src).name.startswith("setup-"):
            # small setup diagrams for the check questions: never wider than needed
            width = r"0.82\linewidth" if self.two else r"0.52\linewidth"
            keep = "" if self.two else r"\needspace{52mm}"
            pic = (r"\par%s\begin{center}\includegraphics[width=%s,height=48mm,keepaspectratio]{%s}"
                   r"\end{center}\par" % (keep, width, path))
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
        plain = [re.sub(r"\$[^$]*\$", "xx", item) for item in items]
        longest = max(len(p) for p in plain)
        if longest < 16 and not self.two or longest < 12:
            return (r"\par\noindent\begin{tabular*}{\linewidth}{@{}" + "@{\\extracolsep{\\fill}}l" * len(cells) +
                    r"@{}}" + " & ".join(cells) + r"\end{tabular*}\par")
        if longest < 46:
            rows = [cells[k:k + 2] for k in range(0, len(cells), 2)]
            body = r"\\[3pt]".join(" & ".join(r) for r in rows)
            return r"\par\noindent\begin{tabular*}{\linewidth}{@{}p{0.48\linewidth}p{0.48\linewidth}@{}}%s\end{tabular*}\par" % body
        return (r"\begin{itemize}[leftmargin=0pt,label={},itemsep=3pt,topsep=2pt]" +
                "".join(r"\item " + c for c in cells) + r"\end{itemize}")

    def item(self, text):
        """One list item: its first paragraph inline, then any nested blocks (code, display)."""
        parts = blocks(text)
        head = inline(parts[0][1]) if parts and parts[0][0] == "para" else ""
        rest = parts[1:] if head else parts
        return r"\item " + head + (self.render(rest) if rest else "")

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
            if kind == "topic":
                first = not any(k == "topic" for k, _ in items[:i])
                need = "" if first or self.two else r"\par\needspace{%dmm}" % (14 + self.first_height(items[i + 1:]))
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
                    out.append(r"\begin{exprbox}\mbox{$\displaystyle %s$}\end{exprbox}" % data)
                else:
                    out.append(r"\[%s\]" % data)
            elif kind == "check":
                out.append(r"\par" + self.check(data))
            elif kind == "look":
                out.append(r"\par" + self.look(data))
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

    def practice(self, items):
        (_, problems), = [b for b in items if b[0] == "olist"]
        if len(problems) != 4:
            raise ValueError("Each reading needs exactly four practice problems")
        label = r"label={\sffamily\bfseries\color{vermil}\arabic*.},leftmargin=15pt,topsep=0pt,start=%d"
        parts = []
        for k, p in enumerate(problems, 1):
            opts = ["top=7pt", "arc=2pt", "sharp corners=south"] if k == 1 else []
            if k == 4:
                opts = ["bottom=7pt", "arc=2pt", "sharp corners=north"]
            head = (r"{\sffamily\bfseries\large\color{cobalt}Practice\par\vspace{-2pt}"
                    r"{\color{ochre}\rule{\linewidth}{0.8pt}}}\par\smallskip") if k == 1 else ""
            parts.append(r"\begin{practicepart}[%s]" % ",".join(opts) + head +
                         r"\begin{enumerate}[%s]" % (label % k) + self.item(p) + r"\end{enumerate}\end{practicepart}")
        return r"\par\medskip" + "\n\\penalty0\\nointerlineskip\n".join(parts) + r"\par\medskip"

    def chapter(self, slug, discipline, question, first):
        source = (DAY / f"{slug}.md").read_text()
        title, body = source.removeprefix("# ").split("\n## Previous-year question\n", 1)
        exam, body = body.split("\n## Reading\n", 1)
        reading, practice = body.split("\n## Practice\n", 1)
        reading, answers = reading.split("\n## Check answers\n", 1)
        title = title.strip()
        whole = "![" in exam
        lines = [r"\par\needspace{0.42\textheight}\bigskip"]
        lines.append(r"\pdfbookmark[1]{%s}{%s}" % (title, slug))
        kicker = r"{\sffamily\bfseries\footnotesize\color{vermil}\MakeUppercase{%s}}\par\smallskip" % tex_text(discipline)
        if self.two:
            lines.append(kicker + r"\noindent\colorbox{cobalt}{\parbox{\dimexpr\linewidth-2\fboxsep}{\vspace{4pt}"
                         r"\hspace{2pt}{\sffamily\fontsize{20}{24}\selectfont\bfseries\color{white}%s}\vspace{4pt}}}\par\medskip"
                         % tex_text(title))
        else:
            lines.append(kicker + r"{\sffamily\fontsize{23}{28}\selectfont\bfseries\color{cobalt}%s}\par"
                         r"\vspace{1pt}{\color{ochre}\rule{\linewidth}{0.8pt}}\par\medskip" % tex_text(title))
        lines.append(r"\begin{exambox}{%s}" % question + self.render(blocks(exam), exam=True) + r"\end{exambox}")
        if whole:
            lines[1:] = [r"\noindent\begin{minipage}{\linewidth}" + "\n".join(lines[1:]).replace(
                r"\begin{exambox}", r"\begin{exambox}[breakable=false]") + r"\end{minipage}\par"]
        if self.two:
            lines.append(r"\begin{multicols}{2}[\readinghead][40mm]")
        else:
            lines.append(r"\readinghead")
        self.checks = []
        lines.append(self.render(blocks(reading)))
        if self.checks != list(range(1, len(self.checks) + 1)):
            raise ValueError(f"{slug}: checks are not numbered 1..n: {self.checks}")
        (_, keys), = [b for b in blocks(answers) if b[0] == "olist"]
        self.in_answers = True
        if len(keys) != len(self.checks):
            raise ValueError(f"{slug}: {len(self.checks)} checks but {len(keys)} answers")
        lines.append(r"\par\medskip\begin{answersbox}\begin{enumerate}[label=\textbf{\sffamily\color{magenta}\arabic*.},"
                     r"leftmargin=17pt,itemsep=1.5pt,topsep=0pt]" + "".join(self.item(k) for k in keys) +
                     r"\end{enumerate}\end{answersbox}")
        self.in_answers = False
        # no \needspace here: after a breakable answers box it misjudges the space left on the page
        lines.append(r"\par\medskip")
        lines.append(self.practice(blocks(practice)))
        if self.two:
            lines.append(r"\end{multicols}")
        return "\n".join(lines)

    def cover(self):
        art = DAY / "textbook-designs" / "cover.jpg"
        return (r"""\thispagestyle{empty}
\begin{tikzpicture}[remember picture,overlay]
\node[anchor=center,inner sep=0] at (current page.center) {\includegraphics[width=\paperwidth,height=\paperheight,keepaspectratio=false,trim=0 40 0 40,clip]{%s}};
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
                           "code": "9.8}{12.2" if self.two else "10.6}{13.2", "parskip": "4pt" if self.two else "5pt",
                           "title": TITLE, "examsize": "normalsize",
                           "small": "9.0}{11.8" if self.two else "10.0}{13.0"}
        parts = [head, self.cover()]
        for k, (slug, discipline, question) in enumerate(LESSONS):
            parts.append(self.chapter(slug, discipline, question, k == 0))
        parts.append(r"\end{document}")
        return "\n".join(parts)


def prepare_cover():
    src = DAY / "textbook-designs" / "cover.png"
    dst = DAY / "textbook-designs" / "cover.jpg"
    if src.exists() and (not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime):
        Image.open(src).convert("RGB").save(dst, quality=86, optimize=True)


def main():
    prepare_cover()
    for two, name in ((False, "day4_textbook"), (True, "day4_textbook_adapt")):
        (DAY / f"{name}.tex").write_text(Edition(two).document())
        for _ in range(2):
            run = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", f"{name}.tex"],
                                 cwd=DAY, capture_output=True, text=True)
            if run.returncode:
                print(run.stdout[-3000:])
                raise SystemExit(f"XeLaTeX failed for {name}")
        log = (DAY / f"{name}.log").read_text(errors="replace")
        over = [float(v) for v in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log)]
        tall = [float(v) for v in re.findall(r"Overfull \\vbox \(([\d.]+)pt too high\)", log)]
        if tall:
            print(f"{name}: overfull pages {tall} pt")
        if any(v > 1.0 for v in over):
            raise SystemExit(f"{name}: overfull lines {sorted(over)[-5:]} pt; see {name}.log")
        for junk in (".aux", ".log", ".out"):
            (DAY / f"{name}{junk}").unlink(missing_ok=True)
        print("built", name + ".pdf")


if __name__ == "__main__":
    main()
