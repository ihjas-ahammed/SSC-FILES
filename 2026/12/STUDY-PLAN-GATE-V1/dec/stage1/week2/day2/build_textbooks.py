"""Build Week 2, Day 2 in two editions with XeLaTeX.

python build_textbooks.py            # writes day2_textbook(.tex/.pdf) and day2_textbook_adapt(.tex/.pdf)

The readings are Markdown with three colour marks for emphasis:
  **term**   defined term (teal bold); a bold label that ends in '.' or ':' is a navy label
  ==text==   method or result (indigo bold)
  !!text!!   check or common mistake (brick bold)
Images: assets/term-cues/* are definition cues and sit at the left of the paragraph before them.
Other images sit beside (single column) or above (two columns) the paragraph that follows them.
A TikZ diagram compiled to assets/<name>.pdf replaces assets/<name>.png in print.
Requires XeLaTeX with tcolorbox, multicol, listings, needspace, TeX Gyre fonts.
"""
from pathlib import Path
import re
import subprocess

from PIL import Image

DAY = Path(__file__).resolve().parent
LESSONS = (
    ("separating-lines", "Calculus & Optimization", "GATE DA 2024 · Q.53"),
    ("projections", "Linear Algebra", "GATE DA 2024 · Q.49"),
    ("moments", "Machine Learning", "GATE DA 2025 · Q.20"),
    ("centre-measures", "Database Management & Warehousing", "GATE DA 2026 · Q.7"),
)
TITLE = "What a summary keeps"
SUBTITLE = "Separating lines, projections, moments and centre measures"
RUNNING = "WEEK 2  /  DAY 2"

PREAMBLE = r"""
\documentclass[a4paper]{article}
\usepackage[a4paper,top=21mm,bottom=19mm,left=%(margin)s,right=%(margin)s,headsep=6mm,footskip=9mm]{geometry}
\usepackage{fontspec}
\usepackage{unicode-math}
\setmainfont{texgyrepagella}[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]
\setsansfont{texgyreheros}[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]
\setmonofont{DejaVu Sans Mono}[Scale=0.86]
\setmathfont{texgyrepagella-math.otf}
\usepackage{xcolor,graphicx,tikz,multicol,needspace,array,booktabs,enumitem,fancyhdr,listings,ragged2e}
\usepackage[most]{tcolorbox}
\usepackage[hidelinks,bookmarksnumbered=false]{hyperref}
\definecolor{navy}{HTML}{1D2A4D}\definecolor{teal}{HTML}{0B6E70}\definecolor{indigo}{HTML}{33449A}
\definecolor{brick}{HTML}{B23A2B}\definecolor{saffron}{HTML}{D99300}\definecolor{ink}{HTML}{1F2430}
\definecolor{examblue}{HTML}{E9EFF7}\definecolor{examrule}{HTML}{8FA3C4}\definecolor{practice}{HTML}{FDF4E0}
\definecolor{steel}{HTML}{A9B5C8}\definecolor{codebg}{HTML}{F3F5FA}
\color{ink}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt plus 1pt}
\setlength{\columnsep}{7mm}
\setlength{\columnseprule}{0.4pt}
\renewcommand{\columnseprulecolor}{\color{steel}}
\linespread{1.0}
\newcommand{\term}[1]{\textbf{\color{teal}#1}}
\newcommand{\method}[1]{\textbf{\color{indigo}#1}}
\newcommand{\warnmark}[1]{\textbf{\color{brick}#1}}
\newcommand{\lab}[1]{\textbf{\color{navy}#1}}
\pagestyle{fancy}\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyhead[L]{\sffamily\bfseries\footnotesize\color{navy}GATE DATA SCIENCE \& AI}
\fancyhead[R]{\sffamily\bfseries\footnotesize\color{navy}%(running)s}
\fancyfoot[L]{\sffamily\footnotesize\color{navy}\MakeUppercase{%(title)s}}
\fancyfoot[R]{\sffamily\footnotesize\color{navy}\thepage}
\fancyhead[C]{\begin{tikzpicture}[remember picture,overlay]\draw[saffron,line width=0.9pt]
  ([xshift=%(margin)s,yshift=-15.5mm]current page.north west) -- ([xshift=-%(margin)s,yshift=-15.5mm]current page.north east);\end{tikzpicture}}
\lstdefinestyle{py}{language=Python,basicstyle=\ttfamily\small,backgroundcolor=\color{codebg},
  keywordstyle=\color{indigo}\bfseries,stringstyle=\color{brick},commentstyle=\color{teal}\itshape,
  numberstyle=\color{saffron},showstringspaces=false,frame=leftline,rulecolor=\color{steel},
  framerule=1.2pt,xleftmargin=6pt,aboveskip=4pt,belowskip=4pt,columns=fullflexible,keepspaces=true,
  emph={print,len,range,append,list,dict,set,None,True,False},emphstyle=\color{saffron!70!black}\bfseries}
\newtcolorbox{exambox}[1]{enhanced,breakable,colback=examblue,colframe=examrule,boxrule=0pt,leftrule=2.2pt,
  arc=1.5pt,left=8pt,right=8pt,top=6pt,bottom=6pt,fontupper=\fontsize{%(size)s}{%(lead)s}\selectfont,
  title={\sffamily\bfseries\footnotesize PREVIOUS-YEAR QUESTION \ \textcolor{saffron}{\textbullet}\ #1},
  coltitle=navy,colbacktitle=examblue,attach title to upper,after title={\par\smallskip}}
\newtcolorbox{practicebox}{enhanced,colback=practice,colframe=saffron,boxrule=0pt,toprule=1.2pt,
  arc=1.5pt,left=8pt,right=8pt,top=6pt,bottom=6pt,
  title={\bfseries\large\color{brick}Practice},coltitle=brick,colbacktitle=practice,attach title to upper,
  after title={\par\smallskip}}
\newcommand{\readinghead}{\par\needspace{4\baselineskip}\medskip{\Large\bfseries\color{navy}Reading}\par
  \vspace{-3pt}{\color{saffron}\rule{18mm}{1.2pt}}\par\smallskip}
\newcommand{\topic}[1]{\par\needspace{6\baselineskip}\medskip{\large\bfseries\color{navy}%%
  \textcolor{saffron}{\rule[1pt]{5pt}{5pt}}\hspace{5pt}#1}\par\smallskip}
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
        if line.startswith("### "):
            out.append(("topic", line[4:].strip()))
            i += 1
            continue
        if re.match(r"!\[[^\]]*\]\([^)]+\)\s*$", line):
            alt, src = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line).groups()
            out.append(("image", (alt, src)))
            i += 1
            continue
        j = i
        while j < len(lines) and lines[j].strip():
            j += 1
        chunk = lines[i:j]
        if all(l.startswith("|") for l in chunk):
            rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in chunk]
            out.append(("table", [r for r in rows if not set("".join(r)) <= set("-: ")]))
        elif all(re.match(r"\d+\. ", l) for l in chunk):
            out.append(("olist", [re.sub(r"^\d+\. ", "", l) for l in chunk]))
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
        self.size, self.lead = ("9.8", "12.9") if two else ("10.8", "14.2")

    def cue_block(self, text, cues):
        width = float(self.cue.removesuffix("mm"))
        tall = sum(width / aspect(graphic(c, self.two)) for c in cues) + 3
        pics = "\\\\[3pt]".join(r"\includegraphics[width=\linewidth]{%s}" % graphic(c, self.two) for c in cues)
        return (r"\par\needspace{%dmm}\noindent\begin{minipage}[t]{%s}\vspace{0pt}%s\end{minipage}\hfill"
                r"\begin{minipage}[t]{\dimexpr\linewidth-%s-3.5mm\relax}\vspace{1pt}%s\end{minipage}\par"
                r"\addvspace{6pt}" % (round(tall), self.cue, pics, self.cue, text))

    def figure(self, src, alt, follower=None):
        path = graphic(src, self.two)
        ratio = aspect(path)
        wide = ratio > 2.2 or path.suffix == ".pdf"
        if self.two or wide or follower is None:
            if self.two:
                width = r"\linewidth" if wide else r"0.7\linewidth"
                limit = "56mm" if wide else "48mm"
            else:
                width = r"\linewidth" if ratio > 3.5 else r"0.78\linewidth" if wide else r"0.5\linewidth"
                limit = "70mm"
            pic = (r"\par\needspace{%s}\begin{center}\includegraphics[width=%s,height=%s,keepaspectratio]{%s}"
                   r"\end{center}\par" % (limit, width, limit, path))
            return pic + ("\n" + follower if follower else "")
        share = 0.40 if ratio > 1.5 else 0.31
        return (r"\par\needspace{48mm}\noindent\begin{minipage}[c]{%.2f\linewidth}\includegraphics[width=\linewidth,"
                r"height=60mm,keepaspectratio]{%s}\end{minipage}\hfill\begin{minipage}[c]{%.2f\linewidth}%s"
                r"\end{minipage}\par\addvspace{6pt}" % (share, path, 0.96 - share, follower))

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

    def table(self, rows):
        cols = len(rows[0])
        spec = "@{}" + "l" * cols + "@{}"
        head = " & ".join(r"\textbf{\color{navy}%s}" % inline(c) for c in rows[0])
        body = r"\\ ".join(" & ".join(inline(c) for c in r) for r in rows[1:])
        return (r"\par\begin{center}\renewcommand{\arraystretch}{1.25}\begin{tabular}{%s}\toprule %s\\ \midrule %s\\"
                r" \bottomrule\end{tabular}\end{center}\par" % (spec, head, body))

    def render(self, items, exam=False):
        out, i = [], 0
        while i < len(items):
            kind, data = items[i]
            nxt = items[i + 1] if i + 1 < len(items) else (None, None)
            if kind == "topic":
                rest = self.render(items[i + 1:i + 2 + (items[i + 2][0] == "image" and is_cue(items[i + 2][1][1])
                                                         if i + 2 < len(items) else 0)])
                consumed = 1 + (i + 2 < len(items) and items[i + 2][0] == "image" and is_cue(items[i + 2][1][1]))
                if items[i + 1][0] == "image" and not is_cue(items[i + 1][1][1]) and i + 2 < len(items) \
                        and items[i + 2][0] == "para":
                    rest = self.render(items[i + 1:i + 3])
                    consumed = 2
                out.append(r"\par\noindent\begin{minipage}{\linewidth}\topic{%s}%s\end{minipage}\par" % (
                    inline(data), rest))
                i += 1 + consumed
                continue
            elif kind == "para":
                cues = []
                j = i + 1
                while j < len(items) and items[j][0] == "image" and is_cue(items[j][1][1]):
                    cues.append(items[j][1][1])
                    j += 1
                text = inline(data, exam)
                if cues and not exam:
                    out.append(self.cue_block(text, cues))
                    i = j
                    continue
                out.append(r"\par " + text + r"\par")
            elif kind == "image":
                alt, src = data
                if exam:
                    width = r"0.62\linewidth" if self.two else r"0.74\linewidth"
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
                out.append(r"\[%s\]" % data)
            elif kind == "ulist":
                out.append(self.options(data) if exam else r"\begin{itemize}[itemsep=2pt]" +
                           "".join(r"\item " + inline(x) for x in data) + r"\end{itemize}")
            elif kind == "olist":
                out.append(r"\begin{enumerate}[label=\textbf{\color{indigo}\arabic*.},leftmargin=16pt,"
                           r"itemsep=2pt,topsep=3pt]" + "".join(r"\item " + inline(x) for x in data) +
                           r"\end{enumerate}")
            elif kind == "table":
                out.append(self.table(data))
            elif kind == "code":
                lang, code = data
                style = "style=py" if lang.startswith("py") else r"basicstyle=\ttfamily\small"
                out.append(r"\begin{lstlisting}[%s]" % style + "\n" + code + "\n" + r"\end{lstlisting}")
            i += 1
        return "\n".join(out)

    def practice(self, items):
        (_, problems), = [b for b in items if b[0] == "olist"]
        if len(problems) != 4:
            raise ValueError("Each reading needs exactly four practice problems")
        return (r"\begin{practicebox}\begin{enumerate}[label=\textbf{\color{saffron!80!black}\arabic*},"
                r"leftmargin=14pt,itemsep=4pt,topsep=0pt]" + "".join(r"\item " + inline(p) for p in problems) +
                r"\end{enumerate}\end{practicebox}")

    def chapter(self, slug, discipline, question, first):
        source = (DAY / f"{slug}.md").read_text()
        title, body = source.removeprefix("# ").split("\n## Previous-year question\n", 1)
        exam, body = body.split("\n## Reading\n", 1)
        reading, practice = body.split("\n## Practice\n", 1)
        title = title.strip()
        lines = [r"\par\needspace{0.42\textheight}\bigskip"]
        lines.append(r"\pdfbookmark[1]{%s}{%s}" % (title, slug))
        kicker = r"{\sffamily\bfseries\footnotesize\color{brick}\MakeUppercase{%s}}\par\smallskip" % tex_text(discipline)
        if self.two:
            lines.append(kicker + r"\noindent\colorbox{navy}{\parbox{\dimexpr\linewidth-2\fboxsep}{\vspace{3pt}"
                         r"{\fontsize{21}{25}\selectfont\bfseries\color{white}%s}\vspace{3pt}}}\par\medskip" % tex_text(title))
        else:
            lines.append(kicker + r"{\fontsize{24}{29}\selectfont\bfseries\color{navy}%s}\par\medskip" % tex_text(title))
        lines.append(r"\begin{exambox}{%s}" % question + self.render(blocks(exam), exam=True) + r"\end{exambox}")
        if self.two:
            lines.append(r"\begin{multicols}{2}")
        lines.append(r"\readinghead")
        lines.append(self.render(blocks(reading)))
        lines.append(r"\par\needspace{30mm}\medskip")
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
\vspace*{2mm}\hspace*{4mm}\begin{minipage}{150mm}
{\sffamily\bfseries\small\color{navy}GATE DATA SCIENCE \& AI \quad/\quad %s}\par\vspace{5mm}
{\color{saffron}\rule{34mm}{2pt}}\par\vspace{9mm}
{\fontsize{40}{46}\selectfont\bfseries\color{navy}%s\par}\vspace{6mm}
{\sffamily\large\color{teal}%s\par}\vspace{4mm}
{\sffamily\small\color{navy}%s\par}
\end{minipage}
\clearpage
""" % (art, RUNNING.replace("  ", " "), TITLE, SUBTITLE,
       "Single-column edition" if not self.two else "Two-column edition"))

    def document(self):
        margin = "15mm" if self.two else "17mm"
        head = PREAMBLE % {"margin": margin, "size": self.size, "lead": self.lead, "running": RUNNING,
                           "title": TITLE, "examsize": "normalsize"}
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
    for two, name in ((False, "day2_textbook"), (True, "day2_textbook_adapt")):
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
