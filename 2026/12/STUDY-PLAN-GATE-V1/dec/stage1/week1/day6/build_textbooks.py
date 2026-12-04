"""Build the two Day 6 editions from Markdown, KaTeX, and Chromium."""

import argparse
from html import escape
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

import markdown

DAY = Path(__file__).resolve().parent
LESSONS = (
    ("astar", "Artificial intelligence", "2025 Q.44"),
    ("subspaces", "Calculus & optimization", "2024 Q.47"),
    ("systems", "Linear algebra", "2024 Q.48"),
    ("python-defaults", "Programming", "2026 Q.16"),
)

STYLE = """
@page {
  size: A4; margin: 14mm 15mm 13mm;
  @top-left { content: "GATE DA  /  WEEK 1"; }
  @top-right { content: "DAY 06"; }
  @bottom-left { content: "TRACING STRUCTURE"; }
  @bottom-right { content: counter(page); }
}
@page {
  @top-left { border-bottom: .35mm solid #b87500; }
  @top-right { border-bottom: .35mm solid #b87500; }
  @top-left { font: bold 8pt Arial; color: #45223e; }
  @top-right { font: bold 8pt Arial; color: #45223e; }
  @bottom-left { font: 8pt Arial; color: #45223e; }
  @bottom-right { font: bold 8pt Arial; color: #45223e; }
}
@page cover {
  margin: 0;
  @top-left { content: none; } @top-right { content: none; }
  @bottom-left { content: none; } @bottom-right { content: none; }
}
* { box-sizing: border-box; }
html { print-color-adjust: exact; }
body { margin: 0; color: #251b26; font: 11pt/1.34 "DejaVu Serif", serif; }
.cover {
  page: cover; width: 210mm; height: 296.8mm; padding: 23mm 18mm;
  background: #310b2c url(textbook-designs/cover.jpg) center / cover;
  color: #fff8e5;
}
.cover strong { letter-spacing: .15em; color: #ffe695; font: bold 11pt Arial; }
.cover h1 { font-size: 38pt; line-height: 1.07; margin: 7mm 0 3mm; color: inherit; }
.cover p { font: 13pt Arial; }
.lesson { break-before: page; padding-top: 3mm; }
.lesson-header { break-inside: avoid; break-after: avoid; }
.kicker { font: bold 8.5pt Arial; letter-spacing: .11em; text-transform: uppercase; color: #60375a; }
h1, h2, h3 { color: #462042; break-after: avoid; }
.lesson h1 { font-size: 23pt; line-height: 1.05; margin: 1.7mm 0 3mm; padding-bottom: 2mm; border-bottom: .5mm solid #c78817; }
h2 { font-size: 12pt; margin: 2mm 0 1mm; }
h3 { font-size: 11pt; margin: 2mm 0 .8mm; }
p { margin: 0 0 1.5mm; orphans: 2; widows: 2; }
ol, ul { margin: 0; padding-left: 5mm; }
li { margin-bottom: .8mm; break-inside: avoid; }
.exam, .practice { padding: 2mm 3mm; border-radius: 1.5mm; break-inside: avoid; }
.exam { background: #f0e6f3; margin-bottom: 2mm; }
.practice { background: #fff4d9; margin-top: 2mm; }
.exam h2, .practice h2 { margin-top: 0; }
.options { list-style: none; padding: 0; }
.single { font-size: 10.65pt; line-height: 1.27; }
.single .lesson { padding-top: 2mm; }
.single .exam { font-size: 10.2pt; }
.single h3 { margin-top: 1.5mm; }
.single p { margin-bottom: 1.2mm; }
.single li { margin-bottom: .55mm; }
.single .practice { padding-block: 1.5mm; }
.single .subspaces .options { display: grid; grid-template-columns: 1fr 1fr; gap: .4mm 4mm; }
.single .astar .exam figure { float: right; width: 52%; margin: 0 0 0 4mm; }
.single .astar .exam { display: flow-root; }
.single .astar .options { display: grid; grid-template-columns: 1fr 1fr; gap: 0 1mm; font-size: 9.4pt; }
.single .astar .practice { font-size: 10.2pt; line-height: 1.24; }
.single .astar .trace { display: grid; grid-template-columns: 41% 1fr; gap: 4mm; align-items: center; }
.single .python-defaults .exam pre { float: left; width: 53%; margin-right: 4mm; }
.single .python-defaults .exam table { width: 43%; }
.single .python-defaults .exam { display: flow-root; }
.single .python-defaults .snapshot { display: grid; grid-template-columns: 40% 1fr; gap: 4mm; align-items: center; }
.single .paired { display: grid; gap: 4mm; align-items: center; grid-template-columns: 41% 1fr; }
pre { margin: 1mm 0 1.25mm; padding: 1.5mm 2mm; background: #f7eff8; border-left: .5mm solid #bf9fc7;
      font: 9.2pt/1.22 "DejaVu Sans Mono", monospace; white-space: pre-wrap; break-inside: avoid; }
:not(pre) > code { font: .87em "DejaVu Sans Mono", monospace; }
pre code { font: inherit; }
figure { margin: 1.1mm auto 1.8mm; text-align: center; break-inside: avoid; }
figure img { display: block; margin: auto; max-width: 100%; max-height: 42mm; }
.single .reading figure img { max-height: 39mm; }
table { width: 100%; border-collapse: collapse; font: 9.2pt/1.2 Arial, sans-serif; margin: 1mm 0; break-inside: avoid; }
th, td { padding: .65mm 1.2mm; text-align: left; border-bottom: .15mm solid #e2d3e3; }
th { background: #e6d7eb; }
.katex { font-size: 1.05em !important; }
.two { font-size: 10.6pt; line-height: 1.34; }
.two .lesson-body { column-count: 2; column-gap: 7mm; column-rule: .2mm solid #d1b0ca; }
.two .exam table { font-size: 8.5pt; }
.two .subspaces .options { font-size: 9.45pt; }
.two .astar { font-size: 10.15pt; line-height: 1.28; }
.two .astar .practice li { margin-bottom: .6mm; }
.two .astar .worked-start { break-before: column; }
.two .subspaces .reading, .two .subspaces .practice { font-size: 11pt; }
"""

BROWSER_SCRIPT = """
const { chromium } = require(process.argv[1]);
(async () => {
  const browser = await chromium.launch({
    executablePath: process.argv[2], args: ['--no-sandbox', '--disable-dev-shm-usage'],
  });
  try {
    const page = await browser.newPage();
    await page.goto(process.argv[3]);
    await page.evaluate(async () => {
      for (const item of document.querySelectorAll('[data-math]')) {
        katex.render(item.dataset.math, item, { throwOnError: true, output: 'html' });
      }
      await Promise.all([...document.images].map(img => img.decode()));
      await document.fonts.ready;
    });
    await page.pdf({
      path: process.argv[4], printBackground: true, preferCSSPageSize: true,
      outline: true, tagged: true,
    });
  } finally {
    await browser.close();
  }
})().catch(err => { console.error(err); process.exitCode = 1; });
"""


def markup(source):
    formulas = []

    def isolate(match):
        formulas.append(escape(match[1], quote=True))
        return f'<span data-isolated="{len(formulas) - 1}"></span>'

    source = re.sub(r"\$([^$\n]+)\$", isolate, source)
    html = markdown.markdown(source, extensions=["tables", "fenced_code"])
    html = re.sub(r'data-isolated="(\d+)"', lambda m: f'data-math="{formulas[int(m[1])]}"', html)
    return re.sub(r"<p>(<img [^>]+ />)</p>", r"<figure>\1</figure>", html)


def lesson_html(slug, discipline, question_id):
    source = (DAY / f"{slug}.md").read_text()
    title, sections = source.removeprefix("# ").split("\n## Previous-year question\n", 1)
    question, sections = sections.split("\n## Reading\n", 1)
    reading, practice = sections.split("\n## Practice\n", 1)
    prompt_html = markup(question).replace("<ul>", '<ul class="options">')
    reading_html = markup(reading)
    if slug == "astar":
        reading_html = reading_html.replace("<h3>Watch a cheaper", '<h3 class="worked-start">Watch a cheaper')
        reading_html = re.sub(r"(<figure>.*?</figure>)\s*(<table>.*?</table>)",
                              r'<div class="trace">\1\2</div>', reading_html, flags=re.S)
    if slug == "python-defaults":
        reading_html = re.sub(r"(<pre>.*?</pre>)\s*(<figure>.*?</figure>)",
                              r'<div class="snapshot">\1\2</div>', reading_html, count=1, flags=re.S)
    if slug in {"subspaces", "systems"}:
        reading_html = re.sub(r"(<figure>.*?</figure>)\s*(<p>.*?</p>)",
                              r'<div class="paired">\1\2</div>', reading_html, count=1, flags=re.S)
    return f"""
<article class="lesson {slug}">
  <header class="lesson-header">
    <div class="kicker">{escape(discipline)}</div>
    <h1>{escape(title.strip())}</h1>
  </header>
  <div class="lesson-body">
    <section class="exam"><h2>Previous-year question · {question_id}</h2>{prompt_html}</section>
    <section class="reading"><h2>Reading</h2>{reading_html}</section>
    <section class="practice"><h2>Practice</h2>{markup(practice)}</section>
  </div>
</article>"""


def document(katex, layout):
    lessons = "".join(lesson_html(*lesson) for lesson in LESSONS)
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><title>Day 6 · Tracing structure</title><base href="{DAY.as_uri()}/">
<link rel="stylesheet" href="{(katex / 'katex.min.css').as_uri()}">
<script src="{(katex / 'katex.min.js').as_uri()}"></script><style>{STYLE}</style>
</head><body class="{layout}">
  <header class="cover">
    <strong>GATE DATA SCIENCE &amp; AI / WEEK 1</strong>
    <h1>Day 6<br>Tracing structure</h1>
    <p>Search paths, linear systems and Python objects</p>
  </header>
  {lessons}
</body></html>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--katex", required=True, type=Path)
    parser.add_argument("--playwright", required=True, type=Path)
    parser.add_argument("--chrome", default="/usr/bin/google-chrome-stable")
    parser.add_argument("--output-dir", type=Path, default=DAY)
    args = parser.parse_args()
    with TemporaryDirectory(prefix="gate-day6-html-") as directory:
        for layout, filename in (("single", "day6_textbook.pdf"), ("two", "day6_textbook_adapt.pdf")):
            html = Path(directory) / f"{layout}.html"
            html.write_text(document(args.katex.resolve(), layout))
            subprocess.run(["node", "-e", BROWSER_SCRIPT, str(args.playwright.resolve()), args.chrome,
                            html.as_uri(), str((args.output_dir / filename).resolve())], check=True)


if __name__ == "__main__":
    main()
