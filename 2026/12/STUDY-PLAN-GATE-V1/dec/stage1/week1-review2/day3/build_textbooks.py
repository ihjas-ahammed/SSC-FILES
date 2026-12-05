"""Typeset the Day 3 Markdown with Python-Markdown, KaTeX and Chromium.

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
    ("Probability & Statistics", "2024 Q.7", "a_first_course_in_probability_ch1_2024_q7.md"),
    ("Linear Algebra", "2025 Q.55", "introduction_to_linear_algebra_ch1_2025_q55.md"),
    ("Database Management & Warehousing", "2024 Q.63", "data_mining_concepts_and_techniques_ch2_2024_q63.md"),
    ("Machine Learning", "2024 Q.62", "pattern_recognition_and_machine_learning_ch1_2024_q62.md"),
]
CSS = """
@page {
  size: A4;
  margin: 15mm 15mm 12mm;
  @top-left {
    content: "GATE DATA SCIENCE  /  WEEK 1";
    font: 700 8pt Arial, sans-serif;
    letter-spacing: .10em;
    color: #571b4d;
    border-bottom: .4mm solid #efaf79;
    vertical-align: bottom;
    padding-bottom: 2.5mm;
    margin-bottom: 3mm;
  }
  @top-right {
    content: "DAY 03";
    font: 700 8pt Arial, sans-serif;
    letter-spacing: .10em;
    color: #571b4d;
    border-bottom: .4mm solid #efaf79;
    vertical-align: bottom;
    padding-bottom: 2.5mm;
    margin-bottom: 3mm;
  }
  @bottom-left {
    content: 'WEEK 1  /  DAY 3';
    color: #571b4d;
    font: 8pt Arial, sans-serif;
  }
  @bottom-right {
    content: counter(page);
    color: #571b4d;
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
body { margin: 0; color: #241c25; font: 10.4pt/1.33 Georgia, "DejaVu Serif", serif }
.cover {
  page: cover;
  width: 210mm;
  height: 296.8mm;
  padding: 19mm 17mm;
  background: #2f102e url("textbook-designs/cover.jpg") center center / cover no-repeat;
  color: #fff0e0;
  font-family: Arial, sans-serif;
}
.cover .line { width: 28mm; height: .65mm; background: #ffb27f; margin: 6mm 0 }
.cover .series { font-weight: 700; font-size: 10pt; letter-spacing: .18em; color: #ffc691 }
.cover h1 { color: inherit; font: 700 38pt/.97 Arial, sans-serif; letter-spacing: -.055em; margin: 0 }
 .cover h1 { white-space: pre-line }
.cover .subtitle { font-size: 14pt; margin: 4mm 0; color: #f3d9f6 }
.chapter { break-before: page }
.chapter-head { break-after: avoid; margin: .8mm 0 3mm }
.eyebrow {
  color: #64204e; font: 700 8.5pt/1.2 Arial, sans-serif;
  letter-spacing: .085em; text-transform: uppercase;
}
.eyebrow span {
  display: inline-block; margin-right: 2mm; background: #fde0c8;
  padding: 1.1mm 1.7mm; border-radius: 1.1mm
}
h1, h2, h3 { font-family: Arial, sans-serif; color: #4e1642 }
.chapter h1 {
  margin: 1.5mm 0 0; font-size: 26pt; line-height: 1.06; letter-spacing: -.035em;
  border-bottom: .45mm solid #efaf79; padding-bottom: 2.8mm;
}
h2 { margin: 2.6mm 0 1.3mm; font-size: 12pt; line-height: 1.15 }
h3 { margin: 2.2mm 0 .85mm; font-size: 10.8pt; line-height: 1.2 }
h2, h3 { break-after: avoid; break-inside: avoid }
p { margin: 0 0 1.6mm; orphans: 2; widows: 2 }
ul { margin: 0 0 1.5mm; padding-left: 5mm }
li { margin: 0 0 1mm; break-inside: avoid }
li::marker { color: #742360 }
.question {
  background: #f4e9f7; padding: 2.6mm 3.3mm 2mm; margin: 0 0 2.5mm;
  border-radius: 2mm; border-top: .65mm solid #8d4983; break-inside: avoid;
  box-decoration-break: clone;
}
.question h2 { margin-top: 0 }
.single { font-size: 11.3pt; line-height: 1.43 }
.single .single-break { break-before: page }
.single figure img { max-height: 36mm }
.single figure img[src*="gate-2024"] { max-height: 53mm }
.single figure img[src*="neighbour-rings"] { max-height: 38mm }
.single figure img[src*="entropy-split"] { max-height: 29mm }
.continuation { break-before: page }
.practice h2 { break-after: avoid }
.two .wide-exam .question-grid { display: grid; grid-template-columns: 1fr .85fr; gap: 6mm }
.two .wide-exam table { margin: .7mm 0 0 }
.two .wide-exam .table-block > p { margin-bottom: .75mm }
.options { list-style: none; padding: 0; margin: 1.25mm 0 0 }
.options li { margin: .8mm 0 }
.options.short { display: flex; flex-wrap: wrap; gap: 0 8mm }
.practice { border-top: .45mm solid #efaf79; margin-top: 2.6mm }
.practice h2 { display: inline-block; padding: 1mm 2mm; background: #fde0c8; border-radius: 1mm }
table { width: 100%; border-collapse: collapse; margin: 1.25mm 0 0; font: 9pt/1.18 Arial, sans-serif; break-inside: avoid }
th, td { padding: .55mm 1.4mm; border-bottom: .17mm solid #d9c4df }
th { background: #e9d8ee; text-align: left; color: #4e1642 }
tr:nth-child(even) { background: #fbf5fc }
figure { margin: 2mm auto 3mm; text-align: center; break-inside: avoid }
figure img { width: auto; max-width: 80%; max-height: 25mm; display: block; margin: auto }
figure img[src*="neighbour-rings"] { max-height: 28mm }
figure img[src*="gate-2024"] { max-height: 34mm }
figure img[src*="entropy-split"] { max-height: 25mm }
.math-display { margin: 0; break-inside: avoid }
.katex { font-size: 1.07em !important }
.katex-display { margin: 1.2mm 0 2mm !important }
.two { font-size: 10.1pt; line-height: 1.32 }
.two .chapter-body {
  column-count: 2; column-gap: 7mm; column-rule: .23mm solid #ddbbe0;
  column-fill: balance;
}
.two .question { padding-inline: 3mm }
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
    return re.sub(r"<p>(<img [^>]+ />)</p>", r"<figure>\1</figure>", html)


def chapter_html(number, discipline, exam, filename, two_columns):
    source = (DAY / filename).read_text()
    title, exam_and_reading = source.removeprefix("# ").split("\n## Previous-year question\n", 1)
    question, study = exam_and_reading.split("\n## Reading\n", 1)
    reading, practice = study.split("\n## Practice\n", 1)
    break_titles = {
        1: "Choosing positions",
        2: "Expanding a squared norm",
        3: "How a neighbour vote works",
        4: "Entropy measures uncertainty",
    }
    reading_html = format_markdown(reading)
    if number in break_titles:
        title_to_split = break_titles[number]
        reading_html = reading_html.replace(
            f"<h3>{title_to_split}</h3>",
            f'<h3 class="single-break">{title_to_split}</h3>',
        )

    wide_exam = two_columns and number == 4
    question_html = format_markdown(question)
    option_class = "options short" if number == 1 else "options"
    question_html = question_html.replace("<ul>", f'<ul class="{option_class}">', 1)
    if wide_exam:
        stem, table = question.split("**Table C**", 1)
        question_html = (
            f'<div class="question-grid"><div>{format_markdown(stem)}</div>'
            f'<div class="table-block">{format_markdown("**Table C**" + table)}</div></div>'
        )
    question_box = (
        '<div class="question">'
        f'<h2>Previous-year question · GATE DA <span style="white-space: nowrap">{exam}</span></h2>'
        f'{question_html}</div>'
    )
    second_reading = ""
    if wide_exam:
        split = "<h3>Weight the groups after a split</h3>"
        reading_html, continuation = reading_html.split(split, 1)
        second_reading = split + continuation
    practice_box = f'<div class="practice"><h2>Practice</h2>{format_markdown(practice)}</div>'
    return f"""
    <article class="chapter{' wide-exam' if wide_exam else ''}">
      <header class="chapter-head">
        <div class="eyebrow"><span>{number:02d}</span>{escape(discipline)}</div>
        <h1>{escape(title.strip())}</h1>
      </header>
      {question_box if wide_exam else ''}
      <div class="chapter-body">
        {'' if wide_exam else question_box}
        <div class="reading"><h2>Reading</h2>{reading_html}</div>
        {'' if wide_exam else practice_box}
      </div>
      {f'<div class="chapter-body continuation">{second_reading}{practice_box}</div>' if wide_exam else ''}
    </article>"""


def document(two_columns, katex):
    content = "\n".join(chapter_html(i, *c, two_columns) for i, c in enumerate(CHAPTERS, 1))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>GATE Data Science and AI | Week 1, Day 3</title>
<base href="{DAY.as_uri()}/">
<link rel="stylesheet" href="{(katex / 'katex.min.css').as_uri()}">
<script src="{(katex / 'katex.min.js').as_uri()}"></script>
<style>{CSS}</style>
</head>
<body class="{'two' if two_columns else 'single'}">
  <div class="cover">
    <div class="series">GATE DATA SCIENCE &amp; AI &nbsp; / &nbsp; WEEK 1</div>
    <div class="line"></div>
    <h1>Day 3
Distance and
label counts</h1>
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
    with tempfile.TemporaryDirectory(prefix="gate-day3-") as directory:
        scratch = Path(directory)
        for suffix in ("", "_adapt"):
            html = scratch / f"day3{suffix}.html"
            html.write_text(document(bool(suffix), args.katex.resolve()))
            output = DAY / f"day3_textbook{suffix}.pdf"
            subprocess.run(
                ["node", "-e", RENDER, str(args.playwright.resolve()), args.chrome,
                 html.as_uri(), str(output)],
                check=True,
            )


if __name__ == "__main__":
    main()
