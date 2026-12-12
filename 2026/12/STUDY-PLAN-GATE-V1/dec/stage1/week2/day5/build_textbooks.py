"""Rebuild both editions from the four readings. Run with Python 3.10+, Pillow, PyMuPDF and XeLaTeX."""
from pathlib import Path
import re
import subprocess
from PIL import Image

DAY = Path(__file__).resolve().parent
LESSONS = (
    ("pruning", "Artificial Intelligence", "2024 · Q.25"),
    ("first-merge", "Machine Learning · Clustering", "2026 · Q.36"),
    ("bayes-error", "Machine Learning · Classification", "2025 · Q.35"),
    ("runs", "Programming, Data Structures & Algorithms", "2024 · Q.39"),
)
TITLE = "Compare and choose"
RUNNING = "WEEK 2  /  DAY 5"

PREAMBLE = r"""
\documentclass[a4paper]{article}
\usepackage[a4paper,top=21mm,bottom=19mm,left=%(margin)s,right=%(margin)s,headsep=6mm,footskip=9mm]{geometry}
\usepackage{fontspec}
\usepackage{amsmath,amssymb}
\setmainfont{Constantia}
\setsansfont{Segoe UI}
\setmonofont{Consolas}
\usepackage{xcolor,graphicx,tikz,multicol,needspace,array,enumitem,fancyhdr,listings,ragged2e,tabularx}
\raggedcolumns
\usepackage[skins,breakable]{tcolorbox}
\usepackage[hidelinks,bookmarksnumbered=false]{hyperref}
\definecolor{cobalt}{HTML}{004D42}\definecolor{magenta}{HTML}{126681}\definecolor{vermil}{HTML}{AE380F}
\definecolor{ochre}{HTML}{F26A25}\definecolor{slate}{HTML}{5E6B7D}\definecolor{ink}{HTML}{24262C}
\definecolor{exambg}{HTML}{E3F5ED}\definecolor{practice}{HTML}{FFF4DC}\definecolor{rulegrey}{HTML}{BAC3D2}
\definecolor{codebg}{HTML}{F3F5FB}\definecolor{numcol}{HTML}{2353A1}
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
\newtcolorbox{exambox}[2][]{enhanced,breakable,colback=exambg,colframe=cobalt,boxrule=0pt,leftrule=3.2pt,
  arc=0pt,left=9pt,right=9pt,top=7pt,bottom=7pt,fontupper=\fontsize{%(size)s}{%(lead)s}\selectfont,
  title={\sffamily\bfseries\footnotesize\color{vermil}PREVIOUS-YEAR QUESTION \ \textcolor{ochre}{\textbullet}\ \color{cobalt}#2},
  coltitle=cobalt,colbacktitle=exambg,attach title to upper,after title={\par\smallskip},#1}
\newtcolorbox{practicepart}[1][]{enhanced,colback=practice,frame hidden,boxrule=0pt,sharp corners,
  left=9pt,right=9pt,top=3pt,bottom=3pt,before skip=0pt,after skip=0pt,#1}
\newtcolorbox{checkbox}[4]{enhanced,colback=white,colframe=vermil!70,boxrule=0.5pt,leftrule=2.4pt,
  arc=1.5pt,left=6pt,right=6pt,top=3pt,bottom=3pt,before skip=4pt,after skip=5pt,
  fontupper=\fontsize{%(small)s}\selectfont,
  title={\sffamily\bfseries\scriptsize\color{vermil}CHECK #1 / #2\quad\textcolor{slate}{DAY #3 / #4}\ \ 
  \begin{tikzpicture}[baseline=0pt]\fill[rulegrey!53] (0,0) rectangle (16mm,1.5mm);
  \fill[ochre] (0,0) rectangle ({16*#3/#4*1mm},1.5mm);\end{tikzpicture}},coltitle=vermil,colbacktitle=white,
  attach title to upper,after title={%(aftercheck)s}}
\newtcolorbox{lookbox}[1]{enhanced,colback=yellow!11,colframe=ochre,boxrule=0pt,leftrule=2.4pt,arc=0pt,
  left=7pt,right=7pt,top=4pt,bottom=4pt,before skip=5pt,after skip=6pt,
  title={\sffamily\bfseries\scriptsize\color{ochre!55!black}JUST LOOK\ \ \textcolor{cobalt}{\textbullet}\ \ \normalfont\sffamily\color{cobalt}#1},
  coltitle=cobalt,colbacktitle=yellow!11,attach title to upper,after title={\par\vspace{3pt}}}
\newtcolorbox{exprbox}{enhanced,colback=white,colframe=cobalt!45,boxrule=0.5pt,arc=1.5pt,left=6pt,right=6pt,
  top=2pt,bottom=2pt,before skip=5pt,after skip=5pt,halign=center}
\newtcolorbox{answersbox}[1]{enhanced,colback=magenta!6,colframe=magenta,boxrule=0pt,leftrule=3pt,arc=0pt,
  left=8pt,right=8pt,top=5pt,bottom=5pt,fontupper=\fontsize{%(small)s}\selectfont,
  title={\sffamily\bfseries\normalsize\color{magenta}Check answers\quad\textcolor{cobalt}{#1}},coltitle=magenta,colbacktitle=magenta!6,
  attach title to upper,after title={\par\smallskip}}
\newcommand{\topic}[1]{\par\penalty-50\medskip\leavevmode{\sffamily\large\bfseries\color{cobalt}#1}\par\nobreak
  \vspace{1pt}}
\clubpenalty=10000 \widowpenalty=10000
\setlength{\headheight}{15pt}
\setlength{\emergencystretch}{1.5em}
\relpenalty=10000 \binoppenalty=10000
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



def picture(src):
    path = Path(src)
    if not (DAY / path).exists():
        raise FileNotFoundError(src)
    vector = path.with_suffix(".pdf")
    return vector.as_posix() if (DAY / vector).exists() else src


def program(code):
    def token(m):
        color = {"length": "violet", "computeS": "magenta", "←": "vermil", "≤": "vermil",
                 "−": "vermil"}.get(m[0], "numcol" if m[0].isdigit() else "cobalt")
        return r"\textbf{\textcolor{%s}{%s}}" % (color, m[0])
    lines = []
    for line in code.splitlines():
        body = re.sub(r"\b(?:for|to|if|return|end|length|computeS|\d+)\b|[←≤−]",token,line.strip())
        lines.append(r"\hspace*{%dem}" % ((len(line)-len(line.lstrip()))//2)+body)
    return (r"\begin{tcolorbox}[colback=codebg,boxrule=0pt,leftrule=2pt,colframe=ochre,sharp corners]"
            r"\ttfamily\fontsize{10}{12}\selectfont " + r"\\".join(lines) + r"\end{tcolorbox}")


def exam(text,two):
    lines=[]
    for b in text.strip().split("\n\n"):
        if b.startswith("~~~"):
            lines.append(program("\n".join(b.splitlines()[1:-1])))
        elif b.startswith("$$"):
            lines.append(r"\begin{exprbox}$\displaystyle %s$\end{exprbox}" % b[2:-2])
        elif b.startswith("- "):
            opts = [inline(o[2:],True) for o in b.splitlines()]
            assert len(opts)==4
            if two and "highest" in b:
                lines.append(r"\\[2pt]".join(opts))
                continue
            lines.append(r"\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}ll@{}}"
                         +r"\\[3pt]".join(opts[i]+" & "+opts[i+1] for i in (0,2))+r"\end{tabular*}")
        else:
            lines.append(inline(b,True))
    return "\n\\par\n".join(lines)


def cue(body, src, check, total, two, offset, day_total):
    n, question = check
    drill = r"\begin{checkbox}{%s}{%d}{%d}{%d}\RaggedRight %s\end{checkbox}" % (n,total,offset+int(n),day_total,inline(question))
    width = 33 if two else 42
    image = r"\includegraphics[width=%dmm]{%s}" % (width,picture(src))
    if two:
        with Image.open(DAY/src) as im:
            rows = int(width*im.height/im.width*2.845/13+.95)
        # Anchor the figure at the first baseline, while reserving its full depth.
        content = (r"\sbox0{%s}\begin{minipage}[t]{\linewidth}\RaggedRight"
                   r"\hangindent=36mm\hangafter=-%d\noindent"
                   r"\makebox[0pt][r]{\raisebox{\dimexpr\ht\strutbox-\ht0}[0pt][0pt]{\usebox0}\hspace{3mm}}"
                   r"%s\par\end{minipage}" % (image,rows,inline(body)))+drill
    else:
        content = (r"\begin{minipage}[c]{42mm}%s\end{minipage}\hfill"
                   r"\begin{minipage}[c]{\dimexpr\linewidth-47mm}%s\par%s\end{minipage}" % (image,inline(body),drill))
    return r"\noindent\begin{minipage}{\linewidth}\raggedright "+content+r"\end{minipage}\par\smallskip"


def look(b,two):
    title,*body=b.splitlines()
    pic, lines = "", []
    for l in body:
        t=l[2:]
        if t.startswith("!["):
            pic = picture(t.split("](")[1][:-1])
        elif t.startswith("$$"):
            math=t[2:-2]
            if two and max(len(row.split("&&")[0].replace(r"\begin{aligned}", "")) for row in math.split(r"\\"))>15:
                math=re.sub(r"&&(.+?)(?=\\\\|\\end\{aligned\})",
                            lambda m:r"\\[-1pt]&{\color{slate}"+m[1]+"}",math)
            lines.append(r"\["+math+r"\]")
        else:
            lines.append(inline(t))
    content = r"\par ".join(lines)
    if pic:
        visual=r"\includegraphics[width=33mm]{%s}"%pic
        if pic=="assets/prune.png":
            visual=(r"\begin{tikzpicture}\node[inner sep=0,anchor=south west] (tree) at (0,0) {"+visual+
                    r"};\begin{scope}[x={(tree.south east)},y={(tree.north west)}]"
                    r"\node[white] at (.223,.52) {$a$};\node[white] at (.550,.105) {$b$};"
                    r"\node[white] at (.825,.105) {$u$};\end{scope}\end{tikzpicture}")
        if two:
            content=r"{\centering "+visual+r"\par}"+content
        else:
            content=(r"\begin{minipage}{36mm}"+visual+r"\end{minipage}\hfill"
                     r"\begin{minipage}{\dimexpr\linewidth-39mm}"+content+r"\end{minipage}")
    return r"\begin{lookbox}{%s}\small\raggedright %s\end{lookbox}"%(inline(title[9:]),content)


def trace_table(block):
    rows=[[cell.strip() for cell in line.strip().strip("|").split("|")]
          for line in block.splitlines() if "---" not in line]
    return (r"\par\medskip{\small\renewcommand{\arraystretch}{1.32}"
            r"\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}cccc@{}}\hline "
            + "".join(" & ".join(inline(cell) for cell in row)+r"\\\hline " for row in rows)
            + r"\end{tabular*}}\par")


def practice(b, table=""):
    num,lead,*parts=re.match(r"(\d)\. (.+)\n   a\) (.+)\n   b\) (.+)$",b).groups()
    hdr=r"{\sffamily\large\bfseries\color{cobalt}Practice}\par\medskip " if num=="1" else ""
    lines = [r"\textbf{\color{vermil}%s.} "%num+inline(lead)]
    for letter,part in zip("ab",parts):
        lines.append(r"\par\vspace{1pt}\hangindent=14pt\makebox[14pt][l]{\method{%s)}}%s"%(letter,inline(part)))
    return (r"\begin{practicepart}[top=4pt,bottom=4pt]\raggedright "+hdr+"".join(lines)+table
            +r"\end{practicepart}\par\smallskip")


def chapter(slug,discipline,paper,two,offset,day_total):
    text=(DAY/(slug+".md")).read_text(encoding="utf8").strip()
    title,body=text[2:].split("\n## Previous-year question\n")
    stem,reading=body.split("\n## Reading\n")
    reading=reading.replace("  \n","\n")
    reading=re.sub(r"\n(?=[2-4]\. ==)", "\n\n",reading)
    blocks=reading.strip().split("\n\n")
    total=reading.count("> [check ")
    font=r"\fontsize{17}{21}" if two else r"\fontsize{23}{27}"
    out=[r"\par\bigskip\noindent\begin{minipage}{\linewidth}\setlength{\parskip}{4pt}",
         r"\pdfbookmark[1]{%s}{%s}"%(title,slug),
         r"{\sffamily\bfseries\footnotesize\color{vermil}\MakeUppercase{%s}}\par"%tex_text(discipline),
         r"{\sffamily%s\selectfont\bfseries\color{cobalt}%s\par}"%(font,title),
         r"\begin{exambox}[breakable=false]{GATE DA %s}\RaggedRight %s\end{exambox}"%(paper,exam(stem,two)),
         r"\end{minipage}\par"]
    topics, nums, answered, problems=[],{},[],[]
    count=i=0
    while i<len(blocks):
        b=blocks[i]
        i+=1
        if b.startswith("### "):
            topics.append(b[4:])
            nums[topics[-1]]=[]
            prefix=r"{\scriptsize\color{vermil}READING}\quad " if len(topics)==1 else ""
            out.append(r"\topic{%s%s}"%(prefix,inline(topics[-1])))
        elif b.startswith("#### "):
            name=b.removeprefix("#### Check answers · ")
            assert name==topics[-1 if problems else -2] and name not in answered
            answered.append(name)
            pairs=re.findall(r"^(\d+)\. (.+)$", blocks[i],re.M)
            i+=1
            assert [int(k) for k,_ in pairs]==nums[name]
            out.append(r"\begin{answersbox}{%s}\raggedright "%inline(name)
                       +r"\par\smallskip ".join(r"\hangindent=14pt\makebox[14pt][l]{\method{%s.}}%s"%(k,inline(v)) for k,v in pairs)
                       +r"\end{answersbox}")
        elif b.startswith("> [look]"):
            out.append(look(b,two))
        elif b=="## Practice":
            assert answered==topics[:-1]
            if not two and slug=="runs":
                out.append(r"\par\noindent\begin{minipage}{\linewidth}")
        elif re.match(r"\d+\. ",b):
            problems.append(int(b[0]))
            table=""
            if i<len(blocks) and blocks[i].lstrip().startswith("|"):
                table=trace_table(blocks[i])
                i+=1
            out.append(practice(b,table))
        elif i<len(blocks) and blocks[i].startswith("!["):
            src=re.fullmatch(r"!\[.+\]\((.+)\)",blocks[i])[1]
            check=re.fullmatch(r"> \[check (\d+)\] (.+)",blocks[i+1]).groups()
            i+=2
            count+=1
            assert count==int(check[0])
            nums[topics[-1]].append(count)
            out.append(cue(b,src,check,total,two,offset,day_total))
        else:
            assert not b.startswith((">", "!", "#"))
            out.append(inline(b)+r"\par")
    if not two and slug=="runs":
        out.append(r"\end{minipage}\par")
    assert count==total and topics==answered and problems==[1,2,3,4]

    return "\n".join(out)


def build(two):
    name="day5_textbook"+("_adapt" if two else "")
    pre=PREAMBLE%dict(margin="15mm" if two else "17mm",size="9.8" if two else "10.8",
                      lead="13" if two else "14.4",small="9}{11.8" if two else "10}{13",
                      title=TITLE,running=RUNNING,aftercheck=r"\par\smallskip" if two else r"\quad",parskip="4pt" if two else "5pt")
    cover=r"""\thispagestyle{empty}
\begin{tikzpicture}[remember picture,overlay]
\node[inner sep=0] at (current page.center) {\includegraphics[width=\paperwidth,height=\paperheight]{textbook-designs/cover.jpg}};
\end{tikzpicture}"""
    counts=[(DAY/(slug+".md")).read_text(encoding="utf8").count("> [check ") for slug,_,_ in LESSONS]
    body="\n".join(chapter(*lesson,two,sum(counts[:i]),sum(counts)) for i,lesson in enumerate(LESSONS))

    if two:
        body=r"\begin{multicols*}{2}\RaggedRight "+body+r"\end{multicols*}"
    source="\n".join([pre,cover,r"\clearpage",body,r"\end{document}"])
    (DAY/(name+".tex")).write_text(source,encoding="utf8")
    for _ in range(2):
        proc=subprocess.run(["xelatex","-interaction=nonstopmode","-halt-on-error",name+".tex"],
                            cwd=DAY,capture_output=True)
        if proc.returncode:
            raise RuntimeError(proc.stdout.decode(errors="replace")[-1800:])
    log=(DAY/(name+".log")).read_text(encoding="utf8",errors="replace")
    issues=re.findall(r"^(?:Overfull|Missing character).*",log,re.M)
    print(name,(DAY/(name+".pdf")).stat().st_size,issues)
    if not issues:
        for ext in (".aux",".out",".log"):
            (DAY/(name+ext)).unlink(missing_ok=True)
    return issues


if __name__=="__main__":
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as pool:
        if any(list(pool.map(build,[False,True]))):
            raise SystemExit("Check the layout warnings above.")
