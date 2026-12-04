"""Typeset the Day 4 Markdown with Python-Markdown, KaTeX and Chromium.

Run with --katex pointing at KaTeX's dist directory and --playwright pointing
at the playwright-core module. Both editions are built from the same notes.
"""
import argparse
from html import escape
from pathlib import Path
import re
import subprocess
import tempfile

import markdown

DAY = Path(__file__).resolve().parent
CHAPTERS = [
    ("Calculus & Optimization", "2024 Q.4", "thomas_calculus_ch2_2024_q4.md"),
    ("General Aptitude", "2024 Q.29", "discrete_mathematics_and_its_applications_ch1_2024_q29.md"),
    ("Programming, Data Structures & Algorithms", "2025 Q.47", "data_structures_and_algorithms_in_python_ch1_2025_q47.md"),
    ("Artificial Intelligence", "2024 Q.44", "artificial_intelligence_a_modern_approach_ch3_2024_q44.md"),
]
CSS = """
@page {
  size: A4;
  margin: 15mm 15mm 12mm;
  @top-left {
    content: "GATE DATA SCIENCE  /  WEEK 1";
    font: 700 8pt Arial, sans-serif;
    letter-spacing: .10em;
    color: #13442e;
    border-bottom: .4mm solid #2b51ac;
    vertical-align: bottom;
    padding-bottom: 2.5mm;
    margin-bottom: 3mm;
  }
  @top-right {
    content: "DAY 04";
    font: 700 8pt Arial, sans-serif;
    letter-spacing: .10em;
    color: #13442e;
    border-bottom: .4mm solid #2b51ac;
    vertical-align: bottom;
    padding-bottom: 2.5mm;
    margin-bottom: 3mm;
  }
  @bottom-left {
    content: 'WEEK 1  /  DAY 4';
    color: #13442e;
    font: 8pt Arial, sans-serif;
  }
  @bottom-right {
    content: counter(page);
    color: #13442e;
    font: 700 8pt Arial, sans-serif;
  }
}
@page cover {
  margin: 0;
  @top-left { content: none }
  @top-right { content: none }
  @bottom-left { content: none }
  @bottom-right { content: none }
}
* { box-sizing: border-box }
html { print-color-adjust: exact; -webkit-print-color-adjust: exact }
body { margin: 0; color: #182c24; font: 10.4pt/1.33 Georgia, "DejaVu Serif", serif }
.cover {
  page: cover;
  width: 210mm;
  height: 296.8mm;
  padding: 19mm 17mm;
  background: #dbe5ba url("textbook-designs/cover.jpg") center center / cover no-repeat;
  color: #123a25;
  font-family: Arial, sans-serif;
}
.cover .line { width: 36mm; height: .65mm; background: #274eab; margin: 6mm 0 }
.cover .series { font-weight: 700; font-size: 10pt; letter-spacing: .18em; color: #1e427f }
.cover h1 { color: inherit; font: 700 39pt/1.03 Georgia, "DejaVu Serif", serif; letter-spacing: -.045em; margin: 0 }
 .cover h1 { white-space: pre-line }
.cover .subtitle { font-size: 14pt; margin: 4mm 0; color: #254d3a }
.chapter { break-before: page }
.chapter-head { break-after: avoid; margin: .8mm 0 3mm }
.eyebrow {
  color: #153d29; font: 700 8.5pt/1.2 Arial, sans-serif;
  letter-spacing: .085em; text-transform: uppercase;
}
.eyebrow span {
  display: inline-block; margin-right: 2mm; background: #e8ed9b;
  padding: 1.1mm 1.7mm; border-radius: 1.1mm
}
h1, h2, h3 { font-family: Georgia, "DejaVu Serif", serif; color: #103d25 }
.chapter h1 {
  margin: 1.5mm 0 0; font-size: 26pt; line-height: 1.06; letter-spacing: -.035em;
  border-bottom: .45mm solid #2b51ac; padding-bottom: 2.8mm;
}
h2 { margin: 2.6mm 0 1.3mm; font-size: 12pt; line-height: 1.15 }
h3 { margin: 2.2mm 0 .85mm; font-size: 10.8pt; line-height: 1.2 }
h2, h3 { break-after: avoid; break-inside: avoid }
p { margin: 0 0 1.6mm; orphans: 2; widows: 2 }
ul { margin: 0 0 1.5mm; padding-left: 5mm }
li { margin: 0 0 1mm; break-inside: avoid }
li::marker { color: #245032 }
.question {
  background: #e4f3f4; padding: 2.6mm 3.3mm 2mm; margin: 0 0 2.5mm;
  border-radius: 1mm; border-left: .8mm solid #407ba8; break-inside: avoid;
  box-decoration-break: clone;
}
.question h2 { margin-top: 0 }
.single { font-size: 11.3pt; line-height: 1.43 }
.single .single-break { break-before: page }
.single figure img { max-height: 36mm }
pre {
  padding: 2mm 2.3mm; margin: 1.5mm 0 2.1mm; background: #f3f7ea;
  border-left: .75mm solid #537c54; white-space: pre-wrap; break-inside: avoid;
  font: 9pt/1.38 "DejaVu Sans Mono", monospace;
}
code { font-family: "DejaVu Sans Mono", monospace; font-size: .86em }
pre code { font-size: inherit }
.two pre { font-size: 8pt }
.practice h2 { break-after: avoid }
.options { list-style: none; padding: 0; margin: 1.25mm 0 0 }
.options li { margin: .8mm 0 }
.options.short { display: flex; flex-wrap: wrap; gap: 0 8mm }
.practice { border-top: .45mm solid #2b51ac; margin-top: 2.6mm }
.practice h2 { display: inline-block; padding: 1mm 2mm; background: #e8ed9b; border-radius: 1mm }
table { width: 100%; border-collapse: collapse; margin: 1.25mm 0 0; font: 9pt/1.18 Arial, sans-serif; break-inside: avoid }
th, td { padding: .55mm 1.4mm; border-bottom: .17mm solid #c3dace }
th { background: #dcebb2; text-align: left; color: #103d25 }
tr:nth-child(even) { background: #f0f7ef }
figure { margin: 2mm auto 3mm; text-align: center; break-inside: avoid }
figure img { width: auto; max-width: 80%; max-height: 25mm; display: block; margin: auto }
.math-display { margin: 0; break-inside: avoid }
.katex { font-size: 1.07em !important }
.katex-display { margin: 1.2mm 0 2mm !important }
.two { font-size: 10.1pt; line-height: 1.32 }
.two .chapter-body {
  column-count: 2; column-gap: 7mm; column-rule: .23mm solid #b0ccc0;
  column-fill: balance;
}
.two .question { padding-inline: 3mm }
.two .continuation { break-before: page }
.two .continuation p { break-inside: avoid }
.two .wide .options { display: grid; grid-template-columns: 1fr 1fr; gap: 0 3mm }
.two .reading p:has(+ .math-display) { break-after: avoid }
.two figure img { max-width: 97% }
.two .question table { font-size: 8.2pt }
.two .options.short { gap: 0 3mm }
.two .katex { font-size: 1em !important }
"""
RENDER = """
const { chromium } = require(process.argv[1]);
(async () => {
  const browser = await chromium.launch({
    executablePath: process.argv[2], headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage'],
  });
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.goto(process.argv[3]);
    await page.evaluate(async () => {
      for (const element of document.querySelectorAll('[data-tex]')) {
        katex.render(element.dataset.tex, element, {
          displayMode: element.classList.contains('math-display'),
          throwOnError: true, output: 'html',
        });
      }
      await document.fonts.ready;
      for (const image of document.images) await image.decode();
    });
    if (errors.length) throw new Error(errors.join('\\n'));
    console.log(await page.locator('[data-tex]').count(), 'typeset expressions');
    await page.pdf({
      path: process.argv[4], printBackground: true, preferCSSPageSize: true,
      outline: true, tagged: true,
    });
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
"""


def format_markdown(source):
    formulae = []

    def protect(match):
        block, inline = match.groups()
        number = len(formulae)
        tex = escape((block or inline).strip(), quote=True)
        tag = "div" if block is not None else "span"
        css_class = "math-display" if block is not None else "math-inline"
        formulae.append(f'<{tag} class="{css_class}" data-tex="{tex}"></{tag}>')
        return f'<{tag} data-math-placeholder="{number}"></{tag}>'

    source = re.sub(r"\$\$([\s\S]+?)\$\$|\$([^$\n]+)\$", protect, source)
    html = markdown.markdown(source, extensions=["tables", "fenced_code"])
    html = re.sub(
        r'<(div|span) data-math-placeholder="(\d+)"></\1>',
        lambda m: formulae[int(m[2])], html,
    )
    return re.sub(r"<p>(<img [^>]+ />)</p>", r"<figure>\1</figure>", html)


def chapter_html(number, discipline, exam, filename, two_columns):
    source = (DAY / filename).read_text()
    title, exam_and_reading = source.removeprefix("# ").split("\n## Previous-year question\n", 1)
    question, study = exam_and_reading.split("\n## Reading\n", 1)
    reading, practice = study.split("\n## Practice\n", 1)
    break_titles = [
        "From a partial sum to a limit",
        "Test every assignment or search for a counterexample",
        "Multiple assignment and independent checks",
        "What BFS and DFS select",
    ]
    split = break_titles[number - 1]
    reading_html = format_markdown(reading).replace(
        f"<h3>{split}</h3>",
        f'<h3 class="single-break">{split}</h3>',
    )
    option_class = "options short" if number in (1, 3) else "options"
    question_html = format_markdown(question).replace("<ul>", f'<ul class="{option_class}">', 1)
    wide = two_columns and number == 4
    continuation = ""
    if wide:
        heading = "<h3>Pick a goal-test convention before counting expansions</h3>"
        reading_html, tail = reading_html.split(heading, 1)
        continuation = heading + tail
    practice_box = f'<div class="practice"><h2>Practice</h2>{format_markdown(practice)}</div>'
    question_box = f"""
        <div class="question">
          <h2>Previous-year question · GATE DA <span style="white-space: nowrap">{exam}</span></h2>
          {question_html}
        </div>"""
    return f"""
    <article class="chapter{' wide' if wide else ''}">
      <header class="chapter-head">
        <div class="eyebrow"><span>{number:02d}</span>{escape(discipline)}</div>
        <h1>{escape(title.strip())}</h1>
      </header>
      {question_box if wide else ''}
      <div class="chapter-body">
        {'' if wide else question_box}
        <div class="reading"><h2>Reading</h2>{reading_html}</div>
        {'' if wide else practice_box}
      </div>
      {f'<div class="chapter-body continuation">{continuation}{practice_box}</div>' if wide else ''}
    </article>"""


def document(two_columns, katex):
    content = "\n".join(chapter_html(i, *c, two_columns) for i, c in enumerate(CHAPTERS, 1))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>GATE Data Science and AI | Week 1, Day 4</title>
<base href="{DAY.as_uri()}/">
<link rel="stylesheet" href="{(katex / 'katex.min.css').as_uri()}">
<script src="{(katex / 'katex.min.js').as_uri()}"></script>
<style>{CSS}</style>
</head>
<body class="{'two' if two_columns else 'single'}">
  <div class="cover">
    <div class="series">GATE DATA SCIENCE &amp; AI &nbsp; / &nbsp; WEEK 1</div>
    <div class="line"></div>
    <h1>Day 4
Tracing rules
and patterns</h1>
    <p class="subtitle">Readings and practice</p>
  </div>
  {content}
</body>
</html>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--katex", type=Path, required=True)
    parser.add_argument("--playwright", type=Path, required=True)
    parser.add_argument("--chrome", default="/usr/bin/google-chrome-stable")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="gate-day4-") as directory:
        scratch = Path(directory)
        for suffix in ("", "_adapt"):
            html = scratch / f"day4{suffix}.html"
            html.write_text(document(bool(suffix), args.katex.resolve()))
            output = DAY / f"day4_textbook{suffix}.pdf"
            subprocess.run(
                ["node", "-e", RENDER, str(args.playwright.resolve()), args.chrome,
                 html.as_uri(), str(output)],
                check=True,
            )


if __name__ == "__main__":
    main()
