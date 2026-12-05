"""Typeset the Day 5 Markdown with Python-Markdown, KaTeX and Chromium.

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
    ("Probability & Statistics", "2024 Q.12", "mathematical_statistics_and_data_analysis_ch1_2024_q12.md"),
    ("Machine Learning", "2024 Q.65", "pattern_recognition_and_machine_learning_ch1_2024_q65.md"),
    ("Database Management & Warehousing", "2025 Q.10", "data_mining_concepts_and_techniques_ch2_2025_q10.md"),
    ("General Aptitude", "2024 Q.54", "discrete_mathematics_and_its_applications_ch1_2024_q54.md"),
]
CSS = """
@page {
  size: A4;
  margin: 15mm 15mm 12mm;
  @top-left {
    content: "GATE DATA SCIENCE  /  WEEK 1";
    font: 700 8pt Arial, sans-serif;
    letter-spacing: .10em;
    color: #132c52;
    border-bottom: .4mm solid #a94431;
    vertical-align: bottom;
    padding-bottom: 2.5mm;
    margin-bottom: 3mm;
  }
  @top-right {
    content: "DAY 05";
    font: 700 8pt Arial, sans-serif;
    letter-spacing: .10em;
    color: #132c52;
    border-bottom: .4mm solid #a94431;
    vertical-align: bottom;
    padding-bottom: 2.5mm;
    margin-bottom: 3mm;
  }
  @bottom-left {
    content: 'WEEK 1  /  DAY 5';
    color: #132c52;
    font: 8pt Arial, sans-serif;
  }
  @bottom-right {
    content: counter(page);
    color: #132c52;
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
body { margin: 0; color: #1a2436; font: 10.4pt/1.33 Georgia, "DejaVu Serif", serif }
.cover {
  page: cover;
  width: 210mm;
  height: 296.8mm;
  padding: 19mm 17mm;
  background: #101f32 url("textbook-designs/cover.jpg") center center / cover no-repeat;
  color: #fff4e5;
  font-family: Arial, sans-serif;
}
.cover .line { width: 36mm; height: .65mm; background: #e06849; margin: 6mm 0 }
.cover .series { font-weight: 700; font-size: 10pt; letter-spacing: .18em; color: #ffd0b6 }
.cover h1 { color: inherit; font: 700 33pt/1.07 Georgia, "DejaVu Serif", serif; letter-spacing: -.045em; margin: 0 }
 .cover h1 { white-space: pre-line }
.cover .subtitle { font-size: 14pt; margin: 4mm 0; color: #e5edf5 }
.chapter { break-before: page }
.chapter-head { break-after: avoid; margin: .8mm 0 3mm }
.eyebrow {
  color: #172e54; font: 700 8.5pt/1.2 Arial, sans-serif;
  letter-spacing: .085em; text-transform: uppercase;
}
.eyebrow span {
  display: inline-block; margin-right: 2mm; background: #ead9b9;
  padding: 1.1mm 1.7mm; border-radius: 1.1mm
}
h1, h2, h3 { font-family: Georgia, "DejaVu Serif", serif; color: #132a50 }
.chapter h1 {
  margin: 1.5mm 0 0; font-size: 26pt; line-height: 1.06; letter-spacing: -.035em;
  border-bottom: .45mm solid #a94431; padding-bottom: 2.8mm;
}
h2 { margin: 2.6mm 0 1.3mm; font-size: 12pt; line-height: 1.15 }
h3 { margin: 2.2mm 0 .85mm; font-size: 10.8pt; line-height: 1.2 }
h2, h3 { break-after: avoid; break-inside: avoid }
p { margin: 0 0 1.6mm; orphans: 2; widows: 2 }
ul { margin: 0 0 1.5mm; padding-left: 5mm }
li { margin: 0 0 1mm; break-inside: avoid }
li::marker { color: #a34433 }
.term-definition {
  display: grid; grid-template-columns: minmax(0, 1fr) auto;
  gap: 2mm; align-items: center; break-inside: avoid;
}
.term-cue-images { display: grid; gap: .6mm }
.term-cue-images img { display: block; width: 26mm; height: auto }
.two .term-cue-images img { width: 21mm }
.term-cue-images:has(img + img) { grid-template-columns: repeat(2, auto) }
.term-cue-images:has(img + img) img { width: 20mm }
.two .term-cue-images:has(img + img) img { width: 16mm }
.question {
  background: #e7eef8; padding: 2.6mm 3.3mm 2mm; margin: 0 0 2.5mm;
  border-radius: 1mm; border-left: .8mm solid #4d6c9a; break-inside: avoid;
  box-decoration-break: clone;
}
.question h2 { margin-top: 0 }
.single { font-size: 11.2pt; line-height: 1.42 }
.single .single-break { break-before: page }
.single figure img { max-height: 36mm }
.practice h2 { break-after: avoid }
.options { list-style: none; padding: 0; margin: 1.25mm 0 0 }
.options li { margin: .8mm 0 }
.options.short { display: flex; flex-wrap: wrap; gap: 0 8mm }
.practice { background: #fbf7ee; padding: 0 2.2mm 1.5mm; border-top: .45mm solid #a94431; margin-top: 2.6mm }
.practice h2 { display: inline-block; padding: 1mm 2mm; background: #ead9b9; border-radius: 1mm }
table { width: 100%; border-collapse: collapse; margin: 1.25mm 0 0; font: 9pt/1.18 Arial, sans-serif; break-inside: avoid }
th, td { padding: .55mm 1.4mm; border-bottom: .17mm solid #d2d9e5 }
th { background: #e5d9c6; text-align: left; color: #132a50 }
tr:nth-child(even) { background: #faf6f0 }
figure { margin: 2mm auto 3mm; text-align: center; break-inside: avoid }
figure img { width: auto; max-width: 80%; max-height: 25mm; display: block; margin: auto }
.math-display { margin: 0; break-inside: avoid }
.katex { font-size: 1.07em !important }
.katex-display { margin: 1.2mm 0 2mm !important }
.two { font-size: 10.1pt; line-height: 1.26 }
.two p { margin-bottom: 1.2mm }
.two h3 { margin-top: 1.7mm }
.two .practice li { margin-bottom: .7mm }
.two .chapter-body {
  column-count: 2; column-gap: 7mm; column-rule: .23mm solid #c0cce1;
  column-fill: balance;
}
.two .question { padding-inline: 3mm }
figure img[src*="q10-chart"] { max-height: 56mm; max-width: 100% }
.two .question-chart {
  display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1.05fr); gap: 0 5mm;
  grid-template-rows: auto auto; align-items: center;
}
.two .question-chart figure { grid-area: 1 / 2 / 3 / 3; margin: 0; min-width: 0 }
.two .question-chart figure img { width: auto; height: auto; max-height: 39mm }
.two .question-chart .options { grid-area: 2 / 1 / 3 / 2 }
.two .question-logic .math-display { grid-area: 1 / 2 / 3 / 3; }
.two .chapter:has(.question-logic) { zoom: .95 }
.two .chapter:has(.question-logic) h1 { font-size: 20pt }
.two .chapter:has(.question-logic) .chapter-body { font-size: 9.7pt; line-height: 1.23 }
.two .chapter:has(.question-logic) .chapter-body h3 { font-size: 10.5pt }
.two .chapter:has(.question-logic) .reading p { margin-bottom: .9mm }
.two .chapter:has(.question-logic) .term-cue-images img { width: 18mm }
.two .chapter:has(.question-logic) .term-cue-images:has(img + img) img { width: 15mm }
.two .chapter > .practice ul { display: grid; grid-template-columns: 1fr 1fr; gap: 0 7mm }

.two .wide .options { display: flex; gap: 0 4mm }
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
    html = markdown.markdown(source, extensions=["tables"])
    html = re.sub(
        r'<(div|span) data-math-placeholder="(\d+)"></\1>',
        lambda m: formulae[int(m[2])], html,
    )
    html = re.sub(
        r'<(p|li)>((?:<img [^>]*src="assets/term-cues/[^"]+"[^>]*> ?)+)(.+?)</\1>',
        lambda m: (
            f'<{m[1]}><span class="term-definition"><span>{m[3]}</span>'
            f'<span class="term-cue-images">{m[2]}</span></span></{m[1]}>'
        ),
        html,
        flags=re.DOTALL,
    )
    return re.sub(r"<p>(<img [^>]+ />)</p>", r"<figure>\1</figure>", html)


def chapter_html(number, discipline, exam, filename, two_columns):
    source = (DAY / filename).read_text()
    title, exam_and_reading = source.removeprefix("# ").split("\n## Previous-year question\n", 1)
    question, study = exam_and_reading.split("\n## Reading\n", 1)
    reading, practice = study.split("\n## Practice\n", 1)
    break_titles = [
        "Recognise disjoint events",
        "Subtract the product of the means",
        "",
        "Translate “if” and “only if”",
    ]
    split = break_titles[number - 1]
    reading_html = format_markdown(reading).replace(
        f"<h3>{split}</h3>",
        f'<h3 class="single-break">{split}</h3>',
    )
    if number == 3:
        reading_html = reading_html.replace(
            "<p><strong>Worked example.</strong> The ages",
            '<p class="single-break"><strong>Worked example.</strong> The ages',
            1,
        )
    question_html = format_markdown(question).replace("<ul>", '<ul class="options short">', 1)
    wide = two_columns and number in (3, 4)
    if two_columns and number == 3:
        stem, rest = question_html.split("<figure>", 1)
        chart, options = rest.split("</figure>", 1)
        question_html = (
            f'<div class="question-chart"><div>{stem}</div>'
            f'<figure>{chart}</figure>{options}</div>'
        )
    if two_columns and number == 4:
        stem, formula_and_tail = question_html.split('<div class="math-display"', 1)
        formula, tail = formula_and_tail.split("</div>", 1)
        question_html = (
            f'<div class="question-chart question-logic"><div>{stem}</div>'
            f'<div class="math-display"{formula}</div><div>{tail}</div></div>'
        )
    practice_box = f'<div class="practice"><h2>Practice</h2>{format_markdown(practice)}</div>'
    practice_below_columns = two_columns and number == 4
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
        {"" if practice_below_columns else practice_box}
      </div>
      {practice_box if practice_below_columns else ""}
    </article>"""


def document(two_columns, katex):
    content = "\n".join(chapter_html(i, *c, two_columns) for i, c in enumerate(CHAPTERS, 1))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>GATE Data Science and AI | Week 1, Day 5</title>
<base href="{DAY.as_uri()}/">
<link rel="stylesheet" href="{(katex / 'katex.min.css').as_uri()}">
<script src="{(katex / 'katex.min.js').as_uri()}"></script>
<style>{CSS}</style>
</head>
<body class="{'two' if two_columns else 'single'}">
  <div class="cover">
    <div class="series">GATE DATA SCIENCE &amp; AI &nbsp; / &nbsp; WEEK 1</div>
    <div class="line"></div>
    <h1>Day 5
Events, conditions,
and weighted summaries</h1>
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
    with tempfile.TemporaryDirectory(prefix="gate-day5-") as directory:
        scratch = Path(directory)
        for suffix in ("", "_adapt"):
            html = scratch / f"day5{suffix}.html"
            html.write_text(document(bool(suffix), args.katex.resolve()))
            output = DAY / f"day5_textbook{suffix}.pdf"
            subprocess.run(
                ["node", "-e", RENDER, str(args.playwright.resolve()), args.chrome,
                 html.as_uri(), str(output)],
                check=True,
            )


if __name__ == "__main__":
    main()
