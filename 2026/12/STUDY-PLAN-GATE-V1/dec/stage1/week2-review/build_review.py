"""Build the Week 2 review book: week2_review.pdf (one column) and week2_review_adapt.pdf (two columns).

Sources: review_sources/*.md, in the order of ORDER. Markdown dialect:
  # Part title {tab=DAY 1}           part opener (new page); paragraphs before the first ## are its intro
  ## Section title {disc=.. | q=..}  section (one reading or one repair topic)
  ### Heading                        topic heading
  :::kind args ... :::               boxes, nestable: exam, try, theorem, look, solution, example,
                                     warn, check, cue, prob, sol, new, ans
  ![alt](path){side} / {w=0.6}      side figure (left of the block text) / centred figure
  ```python / ```c / ```text        code
  $$ ... $$                          display maths
:::ans blocks are removed from the flow and printed in the Answers part, grouped by section.
A missing image prints a placeholder box with its alt text, so the book builds before the art exists.

Run: python3 build_review.py            (both editions)
     python3 build_review.py single     (one edition: single | adapt)
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "review_sources"
BUILD = HERE / "build"
ORDER = ["front", "w2d1", "w2d2", "w2d3", "w2d4", "w1-repair", "spaced"]
TITLE = "Week 2 Review"
SUBTITLE = "Days 1–4 worked through · Week 1 test repair · Spaced practice"

EDITIONS = {
    "single": dict(out="week2_review", cols=1, body=(10.8, 14.2), small=(9.6, 12.4), code=9.2,
                   ans=(8.9, 11.2), margins="top=22mm,bottom=20mm,left=20mm,right=20mm",
                   cue="42mm", side="0.34", gap="5mm"),
    "adapt": dict(out="week2_review_adapt", cols=2, body=(9.8, 12.6), small=(8.8, 11.2), code=8.3,
                  ans=(8.6, 10.8), margins="top=20mm,bottom=18mm,left=14mm,right=14mm",
                  cue="33mm", side="0.42", gap="3.5mm"),
}

PREAMBLE = r"""
\documentclass[a4paper]{article}
\usepackage[a4paper,%(margins)s,headsep=6mm,footskip=9mm]{geometry}
\usepackage{amsmath}
\usepackage{fontspec}
\usepackage{unicode-math}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,ItalicFont=*-Italic,BoldItalicFont=*-BoldItalic]
\setsansfont{FiraSans}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-SemiBold,ItalicFont=*-Italic,BoldItalicFont=*-SemiBoldItalic]
\newfontfamily\headfont{FiraSans}[Extension=.otf,UprightFont=*-Bold,BoldFont=*-ExtraBold]
\setmonofont{FiraMono}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,Scale=0.9]
\setmathfont{LibertinusMath-Regular.otf}
\usepackage{xcolor,graphicx,tikz,multicol,needspace,array,booktabs,enumitem,fancyhdr,listings,tabularx,colortbl,adjustbox,calc,ragged2e}
\usepackage[most]{tcolorbox}
\usepackage[hidelinks,bookmarksnumbered=false,bookmarksopen=true]{hyperref}
\definecolor{navy}{HTML}{1F2A44}\definecolor{saffron}{HTML}{E0A526}\definecolor{sage}{HTML}{7FA37A}
\definecolor{brick}{HTML}{B5452F}\definecolor{cream}{HTML}{F6F1E4}\definecolor{ink}{HTML}{26272B}
\definecolor{slate}{HTML}{5D6675}\definecolor{exambg}{HTML}{EAEDF3}\definecolor{solbg}{HTML}{EEF3EC}
\definecolor{trybg}{HTML}{FBF3DC}\definecolor{codebg}{HTML}{F4F2EC}\definecolor{rulegrey}{HTML}{C9CDD4}
\definecolor{sagedark}{HTML}{4E7A4A}\definecolor{saffdark}{HTML}{9A6E0C}
\color{ink}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4.5pt plus 1pt}
\setlength{\columnsep}{6mm}
\setlength{\columnseprule}{0.4pt}
\renewcommand{\columnseprulecolor}{\color{rulegrey}}
\raggedcolumns
\fontsize{%(bs)s}{%(bl)s}\selectfont
\AtBeginDocument{\fontsize{%(bs)s}{%(bl)s}\selectfont}
\newcommand{\term}[1]{\textbf{\color{brick}#1}}
\newcommand{\lab}[1]{\textbf{\color{navy}#1}}
\newcommand{\method}[1]{\textbf{\color{navy}#1}}
\newcommand{\tick}{\textcolor{sagedark}{\ensuremath{\checkmark}}}
\newcommand{\cross}{\textcolor{brick}{\ensuremath{\times}}}
\DeclareRobustCommand{\circmark}{\tikz[baseline=-0.6ex]\fill[navy] (0,0) circle (0.75ex);}
\DeclareRobustCommand{\sqmark}{\tikz[baseline=-0.6ex]\fill[brick] (-0.7ex,-0.7ex) rectangle (0.7ex,0.7ex);}
\DeclareRobustCommand{\stepnum}[1]{\tikz[baseline=(n.base)]\node[circle,fill=saffron,text=navy,inner sep=0pt,minimum size=4.6mm,font=\sffamily\bfseries\scriptsize](n){#1};}
\newcommand{\dmath}[1]{\par\vspace{1pt}{\centering\adjustbox{max width=\linewidth}{$\displaystyle #1$}\par}\vspace{2pt}}
\DeclareRobustCommand{\progress}[2]{\tikz[baseline=-0.5ex]{\fill[rulegrey!60] (0,-0.55ex) rectangle (20mm,0.55ex);
  \fill[brick] (0,-0.55ex) rectangle ({20mm*#1/#2},0.55ex);}\ {\sffamily\scriptsize\color{slate}#1\,/\,#2}}
\newcommand{\daytab}{}
\newcommand{\runtitle}{}
\pagestyle{fancy}\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyhead[L]{\sffamily\bfseries\scriptsize\color{navy}GATE DA \textcolor{saffron}{\textbullet} WEEK 2 REVIEW}
\fancyhead[R]{\tikz[baseline=(t.base)]\node[fill=navy,text=white,rounded corners=1.5pt,inner xsep=5pt,inner ysep=2.5pt,font=\sffamily\bfseries\scriptsize](t){\daytab};}
\fancyfoot[L]{\sffamily\scriptsize\color{slate}\runtitle}
\fancyfoot[R]{\sffamily\bfseries\footnotesize\color{navy}\thepage}
\fancyhead[C]{\begin{tikzpicture}[remember picture,overlay]\draw[saffron,line width=0.8pt]
  ([xshift=%(ml)s,yshift=-%(hl)s]current page.north west) -- ([xshift=-%(ml)s,yshift=-%(hl)s]current page.north east);\end{tikzpicture}}
\fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}\fancyfoot[R]{\sffamily\bfseries\footnotesize\color{navy}\thepage}}
\lstdefinestyle{code}{basicstyle=\ttfamily\fontsize{%(cs)s}{%(cl)s}\selectfont,backgroundcolor=\color{codebg},
  keywordstyle=\color{navy}\bfseries,stringstyle=\color{brick},commentstyle=\color{sagedark}\itshape,
  showstringspaces=false,frame=leftline,rulecolor=\color{saffron},framerule=1.6pt,xleftmargin=6pt,framexleftmargin=3pt,
  aboveskip=4pt,belowskip=4pt,columns=fullflexible,keepspaces=true,breaklines=true,
  emphstyle=\color{saffdark}\bfseries,
  literate={0}{{\textcolor{sagedark}{0}}}1 {1}{{\textcolor{sagedark}{1}}}1 {2}{{\textcolor{sagedark}{2}}}1
    {3}{{\textcolor{sagedark}{3}}}1 {4}{{\textcolor{sagedark}{4}}}1 {5}{{\textcolor{sagedark}{5}}}1
    {6}{{\textcolor{sagedark}{6}}}1 {7}{{\textcolor{sagedark}{7}}}1 {8}{{\textcolor{sagedark}{8}}}1
    {9}{{\textcolor{sagedark}{9}}}1}
\lstdefinestyle{python}{style=code,language=Python,emph={print,len,range,list,dict,set,iter,next,sorted,enumerate,None,True,False,append,insert,reverse,sort,pop}}
\lstdefinestyle{c}{style=code,language=C,emph={printf,static}}
\lstdefinestyle{text}{style=code}
\tcbset{boxsep=0pt,arc=0pt,outer arc=0pt,before skip=5pt,after skip=6pt}
\newtcolorbox{exambox}[1]{enhanced,breakable,colback=exambg,colframe=navy,boxrule=0pt,leftrule=3.4pt,
  left=8pt,right=8pt,top=6pt,bottom=6pt,
  title={\sffamily\bfseries\scriptsize\color{brick}PREVIOUS-YEAR QUESTION\ \textcolor{saffron}{\textbullet}\ \color{navy}#1},
  coltitle=navy,colbacktitle=exambg,attach title to upper,after title={\par\smallskip}}
\newtcolorbox{trybox}[1]{enhanced,breakable,colback=white,colframe=navy,boxrule=0.6pt,leftrule=3.4pt,
  left=8pt,right=8pt,top=6pt,bottom=6pt,
  title={\sffamily\bfseries\scriptsize\color{sagedark}SIMILAR GATE QUESTION \textcolor{saffron}{\textbullet}\ \color{navy}#1\hfill\color{slate}\mdseries answer at the back},
  coltitle=navy,colbacktitle=white,attach title to upper,after title={\par\smallskip}}
\newtcolorbox{theorembox}[1]{enhanced,breakable,colback=cream,colframe=saffron,boxrule=0pt,leftrule=3pt,
  left=8pt,right=8pt,top=5pt,bottom=5pt,
  title={\headfont\small\color{navy}#1},coltitle=navy,colbacktitle=cream,attach title to upper,after title={\par\vspace{1pt}}}
\newtcolorbox{lookbox}[1]{enhanced,colback=saffron!10,colframe=saffron,boxrule=0pt,leftrule=2.4pt,
  left=7pt,right=7pt,top=4pt,bottom=4pt,before skip=4pt,after skip=5pt,
  title={\sffamily\bfseries\scriptsize\color{saffdark}JUST LOOK\ \ \textcolor{navy}{\textbullet}\ \ \mdseries\color{navy}#1},
  coltitle=navy,colbacktitle=saffron!10,attach title to upper,after title={\par\vspace{-1pt}}}
\newtcolorbox{solutionbox}[1]{enhanced,breakable,colback=solbg,colframe=sage,boxrule=0pt,leftrule=3.4pt,
  left=8pt,right=8pt,top=6pt,bottom=6pt,
  title={\headfont\normalsize\color{navy}WORKED SOLUTION\ \textcolor{saffron}{\textbullet}\ {\sffamily\mdseries\small #1}},
  coltitle=navy,colbacktitle=solbg,attach title to upper,after title={\par\smallskip}}
\newtcolorbox{examplebox}[1]{enhanced,breakable,colback=white,colframe=sage,boxrule=0.7pt,leftrule=3pt,
  left=8pt,right=8pt,top=5pt,bottom=5pt,
  title={\headfont\small\color{sagedark}#1},coltitle=navy,colbacktitle=white,attach title to upper,after title={\par\vspace{1pt}}}
\newtcolorbox{warnbox}[1]{enhanced,breakable,colback=brick!5,colframe=brick,boxrule=0pt,leftrule=2.6pt,
  left=7pt,right=7pt,top=4pt,bottom=4pt,
  title={\sffamily\bfseries\scriptsize\color{brick}\MakeUppercase{#1}},coltitle=brick,colbacktitle=brick!5,attach title to upper,after title={\par\vspace{1pt}}}
\newtcolorbox{qcheckbox}[3]{enhanced,colback=white,colframe=brick!70,boxrule=0.5pt,leftrule=2.6pt,
  left=6pt,right=6pt,top=3pt,bottom=3pt,before skip=3pt,after skip=5pt,
  fontupper=\fontsize{%(ss)s}{%(sl)s}\selectfont,
  title={\sffamily\bfseries\scriptsize\color{brick}CHECK #1\hfill\mdseries\progress{#2}{#3}},
  coltitle=brick,colbacktitle=white,attach title to upper,after title={\par\vspace{1pt}}}
\newtcolorbox{probbox}[2]{enhanced,breakable,colback=white,colframe=navy!35,boxrule=0.5pt,leftrule=2.6pt,
  left=7pt,right=7pt,top=4pt,bottom=4pt,before skip=7pt,after skip=0pt,
  title={\sffamily\bfseries\scriptsize\color{navy}ORIGINAL PRACTICE #1#2},coltitle=navy,colbacktitle=white,
  attach title to upper,after title={\par\vspace{1pt}}}
\newtcolorbox{solbox}{enhanced,breakable,colback=solbg,colframe=sage,boxrule=0pt,leftrule=2.6pt,
  left=7pt,right=7pt,top=4pt,bottom=4pt,before skip=0pt,after skip=3pt,
  fontupper=\fontsize{%(ss)s}{%(sl)s}\selectfont,
  title={\sffamily\bfseries\scriptsize\color{sagedark}SOLUTION},coltitle=sagedark,colbacktitle=solbg,attach title to upper,after title={\ \ }}
\newtcolorbox{trynewbox}[1]{enhanced,breakable,colback=trybg,colframe=saffron,boxrule=0pt,leftrule=2.6pt,
  left=7pt,right=7pt,top=4pt,bottom=4pt,before skip=3pt,after skip=6pt,
  title={\sffamily\bfseries\scriptsize\color{saffdark}TRY IT\ \textcolor{navy}{#1}},coltitle=saffdark,colbacktitle=trybg,
  attach title to upper,after title={\ \ }}
\DeclareRobustCommand{\flagbadge}{\ \tikz[baseline=(b.base)]\node[fill=brick,text=white,inner xsep=3pt,inner ysep=1.2pt,rounded corners=1pt,font=\sffamily\bfseries\tiny](b){FLAGGED};}
\newcommand{\topic}[1]{\par\penalty-80\vspace{5pt}\needspace{7\baselineskip}{\headfont\large\color{navy}#1}\par\nobreak
  \vspace{-1pt}{\color{saffron}\rule{14mm}{1.3pt}}\par\nobreak\vspace{1pt}}
\newcommand{\placeholder}[2]{\tcbox[enhanced,colback=cream,colframe=saffron,boxrule=0.6pt,arc=2pt,width=#1,
  left=4pt,right=4pt,top=4pt,bottom=4pt,valign=center]{\parbox{\dimexpr#1-10pt}{\centering\sffamily\tiny\color{saffdark}IMAGE PENDING\\[2pt]\color{slate}#2}}}
\clubpenalty=10000 \widowpenalty=10000
\setlist{topsep=2pt,itemsep=2pt,parsep=1pt}
"""

UNI = {"✓": r"\tick{}", "✔": r"\tick{}", "✗": r"\cross{}", "○": r"\circmark{}", "□": r"\sqmark{}",
       "→": r"\ensuremath{\to}", "≤": r"\ensuremath{\le}", "≥": r"\ensuremath{\ge}", "≠": r"\ensuremath{\ne}",
       "∅": r"\ensuremath{\varnothing}", "ᶜ": r"\textsuperscript{c}", "⟂": r"\ensuremath{\perp}"}


# ---------------------------------------------------------------- inline
def tex_escape(s):
    s = s.replace("\\_", "\x01")
    out = []
    for ch in s:
        if ch == "\\":
            out.append(r"\textbackslash{}")
        elif ch in "&%#_{}$":
            out.append("\\" + ch)
        elif ch == "~":
            out.append(r"\textasciitilde{}")
        elif ch == "^":
            out.append(r"\textasciicircum{}")
        elif ch in UNI:
            out.append(UNI[ch])
        else:
            out.append(ch)
    return "".join(out).replace("\x01", r"\_")


def code_inline(s):
    out = []
    for ch in s:
        if ch == "\\":
            out.append(r"\textbackslash{}")
        elif ch in "&%#_{}$":
            out.append("\\" + ch)
        elif ch == "~":
            out.append(r"\textasciitilde{}")
        elif ch == "^":
            out.append(r"\textasciicircum{}")
        elif ch == "'":
            out.append(r"\textquotesingle{}")
        elif ch == "-":
            out.append("-{}")
        else:
            out.append(ch)
    return r"\texttt{\color{navy!85!black}%s}" % "".join(out)


def inline(text, plain_bold=False):
    keep = []

    def stash(v):
        keep.append(v)
        return "\x02%d\x02" % (len(keep) - 1)

    text = re.sub(r"`([^`]+)`", lambda m: stash(code_inline(m[1])), text)
    text = re.sub(r"(?<!\\)\$([^$]+)\$", lambda m: stash("$%s$" % m[1]), text)
    text = tex_escape(text)

    def bold(m):
        body = m[1]
        if plain_bold:
            return r"\textbf{%s}" % body
        b = body.strip()
        if b.endswith((".", ":", ")")) or b.startswith(("(", "Step", "Round", "Run", "Line", "Call")) or "\x02" in b and len(b) < 8:
            return r"\lab{%s}" % body
        return r"\term{%s}" % body

    text = re.sub(r"\*\*(.+?)\*\*", bold, text)
    text = re.sub(r"==(.+?)==", lambda m: r"\method{%s}" % m[1], text)
    text = re.sub(r"(?<![\w*\\])\*(?!\s)(.+?)(?<!\s)\*", lambda m: r"\emph{%s}" % m[1], text)
    for _ in range(3):
        text = re.sub(r"\x02(\d+)\x02", lambda m: keep[int(m[1])], text)
    return text


# ---------------------------------------------------------------- block parser
def split_row(line):
    cells, cur, in_m, in_c = [], "", False, False
    s = line.strip().strip("|")
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == "$" and not in_c:
            in_m = not in_m
        elif ch == "`" and not in_m:
            in_c = not in_c
        if ch == "|" and not in_m and not in_c:
            cells.append(cur.strip())
            cur = ""
        else:
            cur += ch
        i += 1
    cells.append(cur.strip())
    return cells


def parse_blocks(lines):
    """Return a list of (kind, data) items; boxes contain nested item lists."""
    items, i = [], 0
    while i < len(lines):
        line = lines[i]
        st = line.strip()
        if not st:
            i += 1
            continue
        m = re.match(r"^:::(\w+)\s*(.*)$", st)
        if m:
            depth, j, body = 1, i + 1, []
            while j < len(lines):
                s2 = lines[j].strip()
                if re.match(r"^:::\w+", s2):
                    depth += 1
                elif s2 == ":::":
                    depth -= 1
                    if depth == 0:
                        break
                body.append(lines[j])
                j += 1
            items.append(("box", (m[1], m[2].strip(), parse_blocks(body))))
            i = j + 1
            continue
        if st.startswith("```"):
            lang = st[3:].strip() or "text"
            j, body = i + 1, []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                body.append(lines[j].rstrip("\n"))
                j += 1
            items.append(("code", (lang, "\n".join(body))))
            i = j + 1
            continue
        if st.startswith("$$"):
            if st.endswith("$$") and len(st) > 4:
                items.append(("math", st[2:-2]))
                i += 1
                continue
            j, body = i + 1, [st[2:]]
            while j < len(lines) and not lines[j].strip().endswith("$$"):
                body.append(lines[j])
                j += 1
            body.append(lines[j].strip()[:-2])
            items.append(("math", "\n".join(body)))
            i = j + 1
            continue
        if st.startswith("### "):
            items.append(("h3", st[4:]))
            i += 1
            continue
        mi = re.match(r"^!\[(.*?)\]\((.*?)\)(\{(.*?)\})?$", st)
        if mi:
            items.append(("image", (mi[1], mi[2], mi[4] or "")))
            i += 1
            continue
        if st.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            rows = [r for r in rows if not all(re.fullmatch(r":?-{3,}:?", c) for c in r)]
            items.append(("table", rows))
            continue
        if re.match(r"^\d+\.\s", st):
            its = []
            while i < len(lines) and lines[i].strip() and re.match(r"^\d+\.\s", lines[i].strip()):
                its.append(re.sub(r"^\d+\.\s", "", lines[i].strip()))
                i += 1
                while i < len(lines) and lines[i].startswith("   ") and lines[i].strip():
                    its[-1] += " " + lines[i].strip()
                    i += 1
            items.append(("olist", its))
            continue
        if st.startswith("- "):
            its = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                its.append(lines[i].strip()[2:])
                i += 1
            items.append(("ulist", its))
            continue
        para = [st]
        i += 1
        while i < len(lines):
            s2 = lines[i].strip()
            if (not s2 or s2.startswith((":::", "```", "$$", "### ", "|", "- ", "![")) or re.match(r"^\d+\.\s", s2)):
                break
            para.append(s2)
            i += 1
        items.append(("para", para))
    return items


# ---------------------------------------------------------------- document model
def parse_source(name):
    text = (SRC / f"{name}.md").read_text()
    lines = text.split("\n")
    part = None
    for k, line in enumerate(lines):
        if line.startswith("# "):
            m = re.match(r"^# (.*?)\s*\{tab=(.*?)\}\s*$", line)
            part = {"title": m[1], "tab": m[2], "intro": [], "sections": []}
            rest = lines[k + 1:]
            break
    cur, buf = None, []
    for line in rest:
        if line.startswith("## "):
            if cur is None:
                part["intro"] = parse_blocks(buf)
            else:
                cur["items"] = parse_blocks(buf)
            m = re.match(r"^## (.*?)\s*(\{(.*)\})?\s*$", line)
            meta = {}
            if m[3]:
                for kv in m[3].split("|"):
                    if "=" in kv:
                        a, b = kv.split("=", 1)
                        meta[a.strip()] = b.strip()
            cur = {"title": m[1], "meta": meta, "items": []}
            part["sections"].append(cur)
            buf = []
        else:
            buf.append(line)
    if cur is None:
        part["intro"] = parse_blocks(buf)
    else:
        cur["items"] = parse_blocks(buf)
    return part


def count_checks(items):
    n = 0
    for kind, data in items:
        if kind == "box":
            if data[0] == "check":
                n += 1
            n += count_checks(data[2])
    return n


# ---------------------------------------------------------------- renderer
class Renderer:
    def __init__(self, ed, parts):
        self.ed, self.two = ed, ed["cols"] == 2
        self.parts = parts
        self.total_checks = sum(count_checks(p["intro"]) + sum(count_checks(s["items"]) for s in p["sections"]) for p in parts)
        self.global_check = 0
        self.answers = []          # (section title, [(label, tex)])
        self.missing = set()
        self.sec_no = 0

    # images
    def img_path(self, path):
        p = HERE / path
        if p.exists():
            return str(p)
        self.missing.add(path)
        return None

    def graphic(self, path, width, alt):
        p = self.img_path(path)
        if p is None:
            return r"\placeholder{%s}{%s\\[2pt]\texttt{%s}}" % (width, inline(alt[:140]), tex_escape(path))
        return r"\includegraphics[width=%s]{%s}" % (width, p)

    def figure(self, alt, path, opts):
        m = re.search(r"w=([\d.]+)", opts)
        w = float(m[1]) if m else 0.7
        if self.two:
            w = min(1.0, w * 1.45)
        return (r"\par\vspace{2pt}{\centering %s\par}\vspace{3pt}" %
                self.graphic(path, r"%.2f\linewidth" % w, alt))

    # blocks
    def table(self, rows, small=True):
        ncol = max(len(r) for r in rows)
        rows = [r + [""] * (ncol - len(r)) for r in rows]
        lens = [max(len(re.sub(r"\$.*?\$", "xx", r[c])) for r in rows) for c in range(ncol)]
        total = sum(lens)
        size = r"\fontsize{%s}{%s}\selectfont" % self.ed["small"]
        head = " & ".join(r"\sffamily\bfseries\color{navy}%s" % inline(c, True) for c in rows[0]) + r"\\"
        body = "\n".join(" & ".join(inline(c) for c in r) + r"\\" for r in rows[1:])
        limit = 62 if not self.two else 40
        if total <= limit or ncol >= 6:
            spec = "".join("l" if l > 3 else "c" for l in lens)
            return (r"\par\vspace{2pt}{%s\centering\adjustbox{max width=\linewidth}{\begin{tabular}{%s}\toprule"
                    r"\rowcolor{exambg}%s\midrule %s\bottomrule\end{tabular}}\par}\vspace{3pt}" % (size, spec, head, body))
        spec = "".join(r">{\RaggedRight\arraybackslash}X" if l > 14 else "l" for l in lens)
        if "X" not in spec:
            spec = spec[:-1] + r">{\RaggedRight\arraybackslash}X"
        return (r"\par\vspace{2pt}{%s\begin{tabularx}{\linewidth}{%s}\toprule\rowcolor{exambg}%s\midrule %s\bottomrule\end{tabularx}}\par\vspace{3pt}"
                % (size, spec, head, body))

    def code(self, lang, body):
        style = {"python": "python", "c": "c"}.get(lang, "text")
        return "\\begin{lstlisting}[style=%s]\n%s\n\\end{lstlisting}\n" % (style, body)

    def options(self, its):
        opts = []
        for t in its:
            m = re.match(r"^\(([A-D])\)\s*(.*)$", t)
            opts.append((m[1], m[2]) if m else ("", t))
        short = all(len(re.sub(r"\$.*?\$", "xxxx", b)) < (34 if not self.two else 20) and "bmatrix" not in b and "dfrac" not in b
                    for _, b in opts)
        cells = [r"\textbf{\color{navy}(%s)}\ %s" % (a, inline(b, True)) for a, b in opts]
        if short and len(opts) == 4:
            return (r"\par\vspace{1pt}\begin{tabularx}{\linewidth}{@{}XX@{}}%s & %s\\[2pt] %s & %s\end{tabularx}\par"
                    % tuple(cells))
        out = [r"\par\vspace{1pt}"]
        for c, (a, b) in zip(cells, opts):
            if "bmatrix" in b:
                out.append(r"\noindent\adjustbox{max width=\linewidth}{%s}\par\vspace{2pt}" % c)
            else:
                out.append(r"\noindent\hangindent=6mm\hangafter=1 %s\par\vspace{1pt}" % c)
        return "\n".join(out)

    def para(self, lines, plain=False):
        """Join a paragraph; a line that starts with (a) becomes its own line of spaced options."""
        chunks, cur = [], []
        for ln in lines:
            if re.match(r"^\([a-e]\)\s", ln) and cur:
                chunks.append(" ".join(cur))
                cur = []
                opts = re.split(r"\s+(?=\([b-e]\)\s)", ln)
                chunks.append(r"\hspace*{2mm}" + r"\quad ".join(
                    re.sub(r"^\(([a-e])\)", r"\\textbf{\\color{navy}(\1)}", inline(o, plain)) for o in opts))
                continue
            cur.append(ln)
        if cur:
            chunks.append(" ".join(cur))
        first = [inline(chunks[0], plain)] if not chunks[0].startswith(r"\hspace*") else [chunks[0]]
        return r"\\ ".join(first + chunks[1:]) + r"\par"

    def render(self, items, ctx="", plain=False):
        out = []
        for idx, (kind, data) in enumerate(items):
            if kind == "para":
                out.append(self.para(data, plain))
            elif kind == "h3":
                out.append(r"\topic{%s}" % inline(data))
            elif kind == "math":
                out.append(r"\dmath{%s}" % data.strip())
            elif kind == "code":
                out.append(self.code(*data))
            elif kind == "table":
                out.append(self.table(data))
            elif kind == "image":
                out.append(self.figure(*data))
            elif kind == "ulist":
                if all(re.match(r"^\([A-D]\)", t) for t in data):
                    out.append(self.options(data))
                else:
                    out.append(r"\begin{itemize}[leftmargin=5mm,label={\color{saffron}\textbullet}]" +
                               "".join(r"\item %s" % inline(t, plain) for t in data) + r"\end{itemize}")
            elif kind == "olist":
                if ctx == "solution":
                    out.append(r"\begin{enumerate}[label=\stepnum{\arabic*},leftmargin=7.5mm,labelsep=2mm,itemsep=3pt]" +
                               "".join(r"\item %s" % inline(t) for t in data) + r"\end{enumerate}")
                else:
                    out.append(r"\begin{enumerate}[label={\sffamily\bfseries\color{navy}\arabic*.},leftmargin=6mm]" +
                               "".join(r"\item %s" % inline(t, plain) for t in data) + r"\end{enumerate}")
            elif kind == "box":
                out.append(self.box(*data))
        return "\n".join(out)

    def side_split(self, items):
        """Pull the first {side} image out of a block's items."""
        for k, (kind, data) in enumerate(items):
            if kind == "image" and "side" in data[2]:
                return data, items[:k] + items[k + 1:]
        return None, items

    def with_side(self, items, ctx=""):
        img, rest = self.side_split(items)
        if img is None:
            return self.render(items, ctx)
        alt, path, _ = img
        if self.two:
            return (r"{\centering %s\par}\vspace{3pt}" % self.graphic(path, r"0.72\linewidth", alt)) + self.render(rest, ctx)
        w = self.ed["side"]
        return (r"\par\noindent\begin{minipage}[t]{%s\linewidth}\vspace{0pt}%s\end{minipage}\hfill"
                r"\begin{minipage}[t]{\dimexpr%.2f\linewidth-%s\relax}\vspace{0pt}%s\end{minipage}\par"
                % (w, self.graphic(path, r"\linewidth", alt), 1 - float(w), self.ed["gap"], self.render(rest, ctx)))

    def box(self, kind, args, items):
        if kind == "ans":
            label = args or "Answer"
            if label == "Check":
                label = "Check %d" % self.sec_check
            self.answers[-1][1].append((label, self.render(items)))
            return ""
        if kind == "exam":
            return r"\begin{exambox}{%s}%s\end{exambox}" % (inline(args, True), self.render(items, plain=True))
        if kind == "try":
            return r"\needspace{6\baselineskip}\begin{trybox}{%s}%s\end{trybox}" % (inline(args, True), self.render(items, plain=True))
        if kind == "theorem":
            return r"\needspace{4\baselineskip}\begin{theorembox}{%s}%s\end{theorembox}" % (inline(args), self.render(items))
        if kind == "look":
            return r"\begin{lookbox}{%s}%s\end{lookbox}" % (inline(args), self.render(items))
        if kind == "solution":
            return r"\needspace{6\baselineskip}\begin{solutionbox}{%s}%s\end{solutionbox}" % (inline(args), self.render(items, "solution"))
        if kind == "example":
            return r"\needspace{7\baselineskip}\begin{examplebox}{%s}%s\end{examplebox}" % (inline(args), self.with_side(items, "solution"))
        if kind == "warn":
            return r"\begin{warnbox}{%s}%s\end{warnbox}" % (inline(args), self.render(items))
        if kind == "check":
            self.sec_check += 1
            self.global_check += 1
            return (r"\nopagebreak\begin{qcheckbox}{%d\,/\,%d}{%d}{%d}%s\end{qcheckbox}"
                    % (self.sec_check, self.sec_checks, self.global_check, self.total_checks, self.render(items)))
        if kind == "cue":
            cid, _, alt = args.partition("|")
            path = "cues/%s.jpg" % cid.strip()
            w = self.ed["cue"]
            return (r"\par\needspace{%s}\noindent\begin{minipage}[t]{%s}\vspace{0pt}%s\end{minipage}\hfill"
                    r"\begin{minipage}[t]{\dimexpr\linewidth-%s-%s\relax}\vspace{0pt}%s\end{minipage}\par\nopagebreak\vspace{2pt}"
                    % ("46mm" if not self.two else "38mm", w, self.graphic(path, w, alt.strip()), w,
                       self.ed["gap"], self.render(items)))
        if kind == "prob":
            label, flagged = args, ""
            if "flagged" in args:
                label = args.split("·")[0].strip()
                flagged = r"\flagbadge"
            return r"\needspace{6\baselineskip}\begin{probbox}{%s}{%s}%s\end{probbox}" % (inline(label, True), flagged, self.render(items))
        if kind == "sol":
            return r"\begin{solbox}%s\end{solbox}" % self.with_side(items)
        if kind == "new":
            return r"\begin{trynewbox}{%s}%s\end{trynewbox}" % (inline(args, True), self.render(items))
        return self.render(items)

    # structure
    def section(self, sec, part):
        self.sec_no += 1
        self.sec_check = 0
        self.sec_checks = count_checks(sec["items"])
        title = sec["title"]
        self.answers.append((title, []))
        disc = sec["meta"].get("disc", "")
        q = sec["meta"].get("q", "")
        plain_title = re.sub(r"\$(.*?)\$", r"\1", title).replace("\\", "")
        out = [r"\par\needspace{0.28\textheight}\vspace{16pt}" if not self.two else r"\par\needspace{14\baselineskip}\vspace{8pt}",
               r"\renewcommand{\runtitle}{%s}" % inline(title),
               r"\phantomsection\label{sec:%d}\pdfbookmark[1]{%s}{sec%d}" % (self.sec_no, tex_escape(plain_title), self.sec_no),
               r"{\sffamily\bfseries\scriptsize\color{brick}\MakeUppercase{%s}}\par\vspace{1pt}" % tex_escape(disc) if disc else "",
               r"{\headfont\fontsize{%s}{%s}\selectfont\color{navy}%s\par}" % ((("19", "22") if not self.two else ("15.5", "18")) + (inline(title),)),
               r"\vspace{1pt}{\color{saffron}\rule{\linewidth}{1pt}}\par" if not self.two else r"\vspace{1pt}{\color{saffron}\rule{\linewidth}{0.9pt}}\par",
               r"{\sffamily\small\color{slate}%s}\par\vspace{4pt}" % inline(q) if q else "",
               self.render(sec["items"])]
        return "\n".join(out)

    def part(self, part, k):
        title = part["title"]
        plain = re.sub(r"\$(.*?)\$", r"\1", title)
        self.answers_part_marker = None
        start_cols = r"\begin{multicols*}{2}" if self.two else ""
        end_cols = r"\end{multicols*}" if self.two else ""
        out = [r"\clearpage\renewcommand{\daytab}{%s}\renewcommand{\runtitle}{%s}" % (tex_escape(part["tab"]), inline(title)),
               r"\phantomsection\label{part:%d}\pdfbookmark[0]{%s}{part%d}" % (k, tex_escape(plain), k),
               r"\begin{tcolorbox}[enhanced,colback=navy,colframe=navy,left=10pt,right=10pt,top=9pt,bottom=9pt,before skip=0pt,after skip=8pt]"
               r"{\sffamily\bfseries\scriptsize\color{saffron}%s}\par\vspace{2pt}{\headfont\fontsize{23}{27}\selectfont\color{white}%s}\end{tcolorbox}"
               % (tex_escape(part["tab"]), inline(title)),
               self.render(part["intro"]),
               start_cols]
        first = True
        for sec in part["sections"]:
            s = self.section(sec, part)
            if first:
                s = s.replace(r"\par\needspace{14\baselineskip}\vspace{8pt}", r"\par\vspace{4pt}", 1)
            first = False
            out.append(s)
        out.append(end_cols)
        return "\n".join(out)

    def contents(self):
        rows = []
        sec = 0
        for k, p in enumerate(self.parts):
            rows.append(r"\par\vspace{3.5pt}{\headfont\small\color{navy}%s\hfill\pageref{part:%d}}\par" % (inline(p["title"]), k))
            for s in p["sections"]:
                sec += 1
                rows.append(r"\hspace*{4mm}{\footnotesize %s\ \dotfill\ \pageref{sec:%d}}\par" % (inline(s["title"]), sec))
        rows.append(r"\par\vspace{3.5pt}{\headfont\small\color{navy}Answers\hfill\pageref{answers}}\par")
        return (r"\clearpage\renewcommand{\daytab}{CONTENTS}\renewcommand{\runtitle}{Contents}\pdfbookmark[0]{Contents}{toc}"
                r"{\headfont\fontsize{22}{26}\selectfont\color{navy}Contents\par}\vspace{2pt}{\color{saffron}\rule{\linewidth}{1pt}}\par"
                + ("\n".join(rows)))

    def answers_part(self):
        out = [r"\clearpage\renewcommand{\daytab}{ANSWERS}\renewcommand{\runtitle}{Answers}",
               r"\phantomsection\label{answers}\pdfbookmark[0]{Answers}{answers}",
               r"\begin{tcolorbox}[enhanced,colback=navy,colframe=navy,left=10pt,right=10pt,top=9pt,bottom=9pt,before skip=0pt,after skip=6pt]"
               r"{\headfont\fontsize{23}{27}\selectfont\color{white}Answers}\end{tcolorbox}",
               r"{\fontsize{%s}{%s}\selectfont" % self.ed["ans"],
               r"\begin{multicols}{%d}" % (2 if not self.two else 3)]
        for title, ans in self.answers:
            if not ans:
                continue
            out.append(r"\par\needspace{3\baselineskip}\vspace{4pt}{\sffamily\bfseries\color{navy}%s}\par\nobreak\vspace{-1pt}{\color{saffron}\rule{\linewidth}{0.6pt}}\par\nobreak" % inline(title))
            for label, tex in ans:
                tex = re.sub(r"\\par\s*$", "", tex.strip())
                out.append(r"\noindent{\sffamily\bfseries\color{brick}%s}\ \ %s\par\vspace{1.5pt}" % (tex_escape(label), tex))
        out.append(r"\end{multicols}}")
        return "\n".join(out)

    def cover(self):
        img = HERE / "build" / "cover.jpg"
        pic = (r"\node[anchor=north,inner sep=0pt] at (current page.north) {\includegraphics[width=\paperwidth]{%s}};" % img
               if img.exists() else r"\fill[cream] (current page.south west) rectangle (current page.north east);")
        return (r"\thispagestyle{empty}\begin{tikzpicture}[remember picture,overlay]%s"
                r"\node[anchor=north west,text width=150mm,align=left] at ([xshift=24mm,yshift=-30mm]current page.north west)"
                r"{{\sffamily\bfseries\footnotesize\color{brick}GATE DATA SCIENCE \& AI \textcolor{saffron}{\textbullet} STAGE 1 \textcolor{saffron}{\textbullet} DECEMBER 2026}\\[8mm]"
                r"{\headfont\fontsize{48}{52}\selectfont\color{navy}%s}\\[5mm]"
                r"{\color{saffron}\rule{60mm}{2pt}}\\[5mm]"
                r"{\sffamily\large\color{navy}%s}\\[3mm]"
                r"{\sffamily\small\color{slate}%s}};\end{tikzpicture}\null\clearpage"
                % (pic, TITLE.replace(" ", r"\hspace{0.3em}"), SUBTITLE, "Single-column edition" if not self.two else "Two-column edition"))

    def document(self):
        body = [self.cover(), self.contents()]
        for k, p in enumerate(self.parts):
            body.append(self.part(p, k))
        body.append(self.answers_part())
        ed = self.ed
        pre = PREAMBLE % dict(margins=ed["margins"], bs=ed["body"][0], bl=ed["body"][1], ss=ed["small"][0], sl=ed["small"][1],
                              cs=ed["code"], cl=round(ed["code"] * 1.25, 1), ml=re.search(r"left=(\w+)", ed["margins"])[1],
                              hl="15mm" if not self.two else "13.5mm")
        if self.two:
            # \needspace measures the page, not the column, inside multicols: use a soft break instead
            pre += r"\renewcommand{\needspace}[1]{\par\vskip 0pt plus #1\relax\penalty-150\vskip 0pt plus -#1\relax}" + "\n"
        return pre + "\\begin{document}\n" + "\n\n".join(body) + "\n\\end{document}\n"


def prepare_cover():
    src = HERE / "textbook-designs" / "cover.png"
    dst = HERE / "build" / "cover.jpg"
    if src.exists() and (not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime):
        from PIL import Image
        Image.open(src).convert("RGB").save(dst, quality=84, optimize=True)


def build(name):
    ed = EDITIONS[name]
    parts = [parse_source(n) for n in ORDER]
    r = Renderer(ed, parts)
    tex = r.document()
    BUILD.mkdir(exist_ok=True)
    texfile = BUILD / f"{ed['out']}.tex"
    texfile.write_text(tex)
    for _ in range(2):
        run = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", texfile.name],
                             cwd=BUILD, capture_output=True, text=True)
        if run.returncode:
            log = run.stdout.splitlines()
            bad = [k for k, l in enumerate(log) if l.startswith("!")]
            k = bad[0] if bad else len(log) - 30
            print("\n".join(log[max(0, k - 3):k + 14]))
            raise SystemExit(f"xelatex failed for {name}")
    shutil.copy(BUILD / f"{ed['out']}.pdf", HERE / f"{ed['out']}.pdf")
    shutil.copy(texfile, HERE / f"{ed['out']}.tex")
    print(f"{name}: {ed['out']}.pdf  checks={r.total_checks}  missing images={len(r.missing)}")
    for m in sorted(r.missing):
        print("   pending:", m)


def main():
    (HERE / "build").mkdir(exist_ok=True)
    prepare_cover()
    names = sys.argv[1:] or list(EDITIONS)
    for n in names:
        build(n)


if __name__ == "__main__":
    main()
