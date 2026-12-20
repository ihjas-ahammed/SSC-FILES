"""Render every figure of the Thermodynamics Module 1 book for the web reader.

Uses the book builder's own code (../build_textbooks.py): the same panel crops from the GPT Image
sheets, the same typeset LaTeX labels (figlabels.py) and the same exact TikZ/pgfplots drawings
(plots.py). Each figure becomes one file in assets/fig/:
  <name>.png  a picture panel with its labels (3D clay crops, cue pictures)
  <name>.pdf  an exact line drawing (p-V diagrams, plots), kept as vector until the page build
Run: python make_figures.py   (needs XeLaTeX, PyMuPDF, Pillow, bs4, mistune)
"""
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
sys.path.insert(0, str(BOOK))

import fitz  # noqa: E402
import build_textbooks as BT  # noqa: E402
from plots import SCHEMATICS  # noqa: E402

OUT = HERE / "assets" / "fig"

HEAD = r"""\documentclass[border=2pt,multi=page,11pt]{standalone}
\usepackage[no-math]{fontspec}
\setmainfont{Erewhon}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,ItalicFont=*-Italic,BoldItalicFont=*-BoldItalic,Scale=0.95]
\setsansfont{Chivo}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-SemiBold,ItalicFont=*-Italic,BoldItalicFont=*-SemiBoldItalic,Scale=0.9]
\usepackage{amsmath,graphicx,xcolor,tikz,pgfplots,adjustbox}\pgfplotsset{compat=1.18}\usepgfplotslibrary{fillbetween}\usetikzlibrary{calc}
\newif\ifnolabels
\definecolor{accent}{HTML}{8E2433}\definecolor{warm}{HTML}{C08A1E}\definecolor{warmdeep}{HTML}{4F6B25}
\definecolor{ink}{HTML}{26221F}\definecolor{muted}{HTML}{5A544E}
\definecolor{cr}{HTML}{8E2433}\definecolor{mu}{HTML}{C08A1E}\definecolor{ol}{HTML}{55702A}
"""


def kinds(readings):
    """name -> 'cue' | 'example' | 'wide' (the largest use wins)."""
    import re
    rank = {"cue": 0, "example": 1, "wide": 2}
    out = {}
    for r in readings:
        for kind, name in re.findall(r"^@ (cue|example|wide) ([\w-]+)", r.notes, re.M):
            if name not in out or rank[kind] > rank[out[name]]:
                out[name] = kind
    return out


def main():
    readings = BT.read_readings()
    use = kinds(readings)
    OUT.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="thermo-web-fig-") as d:
        build = Path(d)
        pages = BT.prepare_art(build, readings)   # crops <name>.jpg and schematics.pdf, as for the PDFs
        macros = BT.picture_macros(readings, pages)
        names = sorted(use)
        body = []
        for name in names:
            if name in SCHEMATICS:
                body.append(r"\begin{page}\csname pic@%s\endcsname{115mm}{0}\end{page}" % name)
            else:
                width, size = {"cue": ("52mm", "8.6"), "example": ("58mm", "9"), "wide": ("78mm", "9.8")}[use[name]]
                body.append(r"\begin{page}\csname pic@%s\endcsname{%s}{%s}\end{page}" % (name, width, size))
        src = HEAD + macros + "\n\\begin{document}\n" + "\n".join(body) + "\n\\end{document}\n"
        (build / "webfigs.tex").write_text(src, encoding="utf-8")
        run = subprocess.run(["xelatex", "--interaction=nonstopmode", "--halt-on-error", "webfigs.tex"],
                             cwd=build, capture_output=True, text=True, errors="replace")
        if run.returncode:
            sys.exit(run.stdout[-4000:])
        with fitz.open(build / "webfigs.pdf") as doc:
            if len(doc) != len(names):
                sys.exit("expected %d pages, got %d" % (len(names), len(doc)))
            for name, page in zip(names, doc):
                if name in SCHEMATICS:
                    one = fitz.open()
                    one.insert_pdf(doc, from_page=page.number, to_page=page.number)
                    one.save(OUT / f"{name}.pdf", garbage=4, deflate=True)
                    one.close()
                else:
                    page.get_pixmap(dpi=400).save(OUT / f"{name}.png")
        shutil.copyfile(BT.DESIGNS / "cover-art.png", HERE / "assets" / "cover-art.png")
    print("figures:", len(names), "(%d drawings)" % sum(n in SCHEMATICS for n in names))


if __name__ == "__main__":
    main()
