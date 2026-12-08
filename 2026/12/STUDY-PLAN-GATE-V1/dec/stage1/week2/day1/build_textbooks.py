"""Build Week 2, Day 1 with Python-Markdown, ReportLab, and local KaTeX."""

import argparse
from html import escape
from itertools import accumulate
import json
import os
from pathlib import Path
import re
import subprocess
from xml.etree import ElementTree as ET

import markdown
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Image, Paragraph, Preformatted, Spacer, Table, TableStyle

DAY = Path(__file__).resolve().parent
LESSONS = (
    ("astar", "Artificial Intelligence", "2025 Q.44"),
    ("subspaces", "Calculus & Optimization", "2024 Q.47"),
    ("systems", "Linear Algebra", "2024 Q.48"),
    ("python-defaults", "Programming, Data Structures & Algorithms", "2026 Q.16"),
)
WIDTH, HEIGHT = A4
MARGIN = 42
CONTENT = WIDTH - 2 * MARGIN
GUTTER = 19
BOTTOM = 39
GREEN = "#204533"
RUST = "#8a3b23"
INK = "#252923"
MOSS = "#edf1e7"
PEACH = "#fcf0e6"
RULE = "#a7b4a4"
WHITE = "#fcfaf3"
SYSTEM_FONTS = (
    Path("/usr/share/fonts/truetype/dejavu"),
    Path("/usr/share/fonts/TTF"),
)
FONT_DIR = Path(os.environ["GATE_FONT_DIR"]) if "GATE_FONT_DIR" in os.environ else next(
    (path for path in SYSTEM_FONTS if (path / "DejaVuSerif.ttf").is_file()), SYSTEM_FONTS[0]
)
MATH_NS = "{http://www.w3.org/1998/Math/MathML}"


def register_fonts():
    for key, filename in (
        ("Serif", "DejaVuSerif"), ("SerifBold", "DejaVuSerif-Bold"),
        ("SerifItalic", "DejaVuSerif-Italic"), ("SerifBoldItalic", "DejaVuSerif-BoldItalic"),
        ("Sans", "DejaVuSans"), ("SansBold", "DejaVuSans-Bold"),
        ("Mono", "DejaVuSansMono"),
    ):
        pdfmetrics.registerFont(TTFont(key, FONT_DIR / f"{filename}.ttf"))
    pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="SerifBold",
                                 italic="SerifItalic", boldItalic="SerifBoldItalic")


def math_markup(node):
    tag = node.tag.removeprefix(MATH_NS)
    children = [math_markup(child) for child in node]
    if tag == "mrow" and len(node) == 3 and node[1].tag == MATH_NS + "mtable":
        return children[1]
    if tag in {"mrow", "mstyle", "mtd"}:
        return "".join(children)
    if tag == "mtable":
        return f'<column>{"".join(children)}</column>'
    if tag == "mtr":
        return f'<entry>{"".join(children)}</entry>'
    if tag in {"msup", "msub"}:
        script = "sup" if tag == "msup" else "sub"
        return f"{children[0]}<{script}>{children[1]}</{script}>"
    if tag == "mspace":
        return " "
    value = escape(node.text or "")
    if tag == "mi":
        variant = node.get("mathvariant")
        if variant == "double-struck" and value == "R":
            return "ℝ"
        if variant == "bold":
            return f"<b><i>{value}</i></b>"
        return f"<i>{value}</i>"
    if tag == "mtext":
        return " " if value.isspace() else value
    if tag in {"mn", "mo"}:
        if node.get("fence") == "true" and value in {"{", "}"}:
            return f"<fence>{value}</fence>"
        if value in {"=", "≤", "∈", "+", "→"}:
            return f" {value} "
        return value
    raise ValueError(f"Unsupported KaTeX MathML element {tag}")


def render_formulas(sources, katex):
    formulas = sorted({item for source in sources for item in re.findall(r"\$([^$\n]+)\$", source)})
    script = """
const fs = require('node:fs');
const katex = require(process.argv[1]);
const formulas = JSON.parse(fs.readFileSync(0, 'utf8'));
const result = formulas.map(formula => katex.renderToString(formula, {output: 'mathml'}));
process.stdout.write(JSON.stringify(result));
"""
    response = subprocess.run(["node", "-e", script, str(katex.resolve())],
                              input=json.dumps(formulas), text=True, capture_output=True, check=True)
    out = {}
    for formula, html in zip(formulas, json.loads(response.stdout), strict=True):
        semantics = ET.fromstring(html).find(f".//{MATH_NS}semantics")
        out[formula] = math_markup(semantics[0])
    return out


def parse_markdown(source, formulas):
    formula_keys = []

    def protect(found):
        formula_keys.append(found[1])
        return f'<span data-formula="{len(formula_keys) - 1}"></span>'

    source = re.sub(r"\$([^$\n]+)\$", protect, source)
    source = markdown.markdown(source, extensions=["tables", "fenced_code"])
    source = re.sub(r'<span data-formula="(\d+)"></span>',
                    lambda m: formulas[formula_keys[int(m[1])]], source)
    return list(ET.fromstring(f"<root>{source}</root>"))


def contents(node):
    html = escape(node.text or "")
    for child in node:
        if child.tag == "code":
            html += f'<font name="Mono" size="8.7">{contents(child)}</font>'
        else:
            tag = {"strong": "b", "em": "i"}.get(child.tag, child.tag)
            html += f"<{tag}>{contents(child)}</{tag}>"
        html += escape(child.tail or "")
    return html


def ink_style(size, leading=None, font="Serif", color=INK, **kwargs):
    return ParagraphStyle("text", fontName=font, fontSize=size, leading=leading or size * 1.27,
                          textColor=colors.HexColor(color), **kwargs)


def inline_equation(node, size, width):
    cells, widths = [], []
    for part in re.split(r"(<column>.*?</column>|<fence>.*?</fence>)", contents(node)):
        if not part:
            continue
        if part.startswith("<column>"):
            rows = [[None, Paragraph(entry, ink_style(size, size + 1, alignment=1)), None]
                    for entry in re.findall(r"<entry>(.*?)</entry>", part)]
            bracket = [(command, start, end, .55, colors.HexColor(INK))
                       for command, start, end in (
                           ("LINEBEFORE", (0, 0), (0, -1)), ("LINEAFTER", (2, 0), (2, -1)),
                           ("LINEABOVE", (0, 0), (0, 0)), ("LINEABOVE", (2, 0), (2, 0)),
                           ("LINEBELOW", (0, -1), (0, -1)), ("LINEBELOW", (2, -1), (2, -1)),
                       )]
            cells.append(box(rows, [2, size + 2, 2], bracket))
            widths.append(size + 6)
            continue
        if part.startswith("<fence>"):
            cells.append(Paragraph(part[7:-8], ink_style(size * 2.65, size * 3 + 3)))
            widths.append(size * 1.55)
            continue
        paragraph = Paragraph(part, ink_style(size))
        paragraph.wrap(1000, HEIGHT)
        line = paragraph.blPara.lines[0]
        room = line[0] if isinstance(line, tuple) else line.extraSpace
        cells.append(paragraph)
        widths.append(1000 - room + 2)
    slack = width - sum(widths)
    if slack < 0:
        raise ValueError(f"Exam equation exceeds the frame by {-slack:.1f} pt")
    return box([cells + [None]], widths + [slack])


def box(rows, widths, commands=()):
    base = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]
    return Table(rows, colWidths=widths, style=TableStyle(base + list(commands)), hAlign="LEFT")


def picture(filename, width, max_height):
    path = DAY / filename
    with PILImage.open(path) as image:
        w, h = image.size
    scale = min(width / w, max_height / h)
    return Image(str(path), width=w * scale, height=h * scale, hAlign="CENTER")


def table_flow(node, width, size):
    rows = [list(row) for section in node for row in section]
    fractions = [0.22, 0.78] if len(rows[0]) == 2 else [0.19, 0.24, 0.27, 0.30]
    cells = [[Paragraph(contents(cell), ink_style(size, font="SansBold" if i == 0 else "Sans"))
              for cell in row] for i, row in enumerate(rows)]
    return box(cells, [width * part for part in fractions], [
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e1eadb")),
        ("LINEBELOW", (0, 0), (-1, -1), .35, colors.HexColor("#d6dfd3")),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ])


def code_flow(node, width, size):
    text = node[0].text.rstrip()
    if any(pdfmetrics.stringWidth(line, "Mono", size) > width - 10 for line in text.splitlines()):
        raise ValueError(f"Code exceeds its {width:.1f} pt frame")
    code = Preformatted(text, ink_style(size, size * 1.22, "Mono"))
    return box([[code]], [width], [
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f3f5ee")),
        ("LINEBEFORE", (0, 0), (0, 0), 1.1, colors.HexColor(RULE)),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ])


def diagram_cues(node):
    if node is None or node.tag != "p" or not len(node):
        return []
    return [child.get("src") for child in node
            if child.tag == "img" and child.get("src", "").startswith("assets/term-cues/")]


def definition(node, cues, width, size, two):
    text = Paragraph(contents(node), ink_style(size))
    if not cues:
        return text
    stacked = (two or width < 375) and len(cues) > 1
    cue_width = 60 if two else 71
    images = [picture(cue, cue_width - 3, 31) for cue in cues]
    image_rows = [[image] for image in images] if stacked else [images]
    cue_columns = len(image_rows[0])
    cue_table = box(image_rows, [cue_width] * cue_columns)
    image_width = cue_width * cue_columns
    return box([[cue_table, text]], [image_width, width - image_width], [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (1, 0), (1, 0), 7),
        ("RIGHTPADDING", (1, 0), (1, 0), 2),
    ])


def block_groups(nodes, width, size, two, *, exam=False):
    groups = []
    heading = []
    detail_size = 9 if two else 9.5
    i = 0
    while i < len(nodes):
        node = nodes[i]
        following = nodes[i + 1:i + 2]
        if node.tag == "h3":
            heading = [Paragraph(contents(node), ink_style(size + .8, font="SerifBold", color=GREEN)),
                       Spacer(1, 2)]
            i += 1
            continue
        if node.tag == "p" and node[0:1] and node[0].tag == "img":
            figure = node[0].get("src")
            if not exam and following and following[0].tag == "table":
                left = width * .45
                if two:
                    item = box([[picture(figure, width, 72)],
                                [table_flow(following[0], width, detail_size)]], [width], [
                        ("BOTTOMPADDING", (0, 0), (0, 0), 4),
                    ])
                else:
                    item = box([[picture(figure, left - 9, 76),
                                 table_flow(following[0], width - left, detail_size)]], [left, width - left])
                i += 1
            elif (not exam and following and following[0].tag == "p"
                  and not diagram_cues(node)):
                cue_node = nodes[i + 2] if i + 2 < len(nodes) else None
                cues = diagram_cues(cue_node)
                if two:
                    figure_height = 94 if figure.endswith("shifted-lines.jpg") else 73
                    visual = [picture(figure, width, figure_height)]
                    words = [definition(following[0], cues, width, size, two)]
                    rows = [visual, words] if figure.endswith("elimination.jpg") else [words, visual]
                    item = box(rows, [width], [
                        ("BOTTOMPADDING", (0, 0), (0, 0), 4),
                    ])
                else:
                    left = width * .39
                    item = box([[picture(figure, left - 10, 88),
                                 definition(following[0], cues, width - left, size, two)]],
                               [left, width - left])
                i += 2 if cues else 1
            else:
                height = 98 if exam else 75
                item = picture(figure, width, height)
        elif node.tag == "p":
            cues = diagram_cues(following[0]) if following else []
            item = definition(node, cues, width, size, two)
            i += bool(cues)
        elif node.tag in {"ul", "ol"}:
            options = node.tag == "ul"
            rows = [[inline_equation(li, size, width) if li.find("column") is not None else
                     Paragraph(contents(li), ink_style(size))] if options else
                    [Paragraph(f"{number}.", ink_style(size, font="SansBold", color=RUST)),
                     Paragraph(contents(li), ink_style(size))]
                    for number, li in enumerate(node, 1)]
            item = box(rows, [width] if options else [16, width - 16], [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
            ])
        elif node.tag == "pre":
            next_is_picture = (following and following[0].tag == "p" and len(following[0]) == 1
                               and following[0][0].tag == "img")
            if next_is_picture:
                filename = following[0][0].get("src")
                if two:
                    item = box([[code_flow(node, width, detail_size)],
                                [picture(filename, width, 83)]], [width], [
                        ("BOTTOMPADDING", (0, 0), (0, 0), 4),
                    ])
                else:
                    left = width * .45
                    item = box([[picture(filename, left - 10, 86),
                                 code_flow(node, width - left, detail_size)]], [left, width - left])
                i += 1
            else:
                item = code_flow(node, width, detail_size)
        elif node.tag == "table":
            item = table_flow(node, width, detail_size)
        else:
            raise ValueError(f"Unsupported Markdown block {node.tag}")
        groups.append(heading + [item, Spacer(1, 4.4 if not two else 4.0)])
        heading = []
        i += 1
    return groups


def exam_panel(slug, question, nodes, width, size, narrow):
    padding = 8
    inside = width - 2 * padding
    label = Paragraph(f"PREVIOUS-YEAR QUESTION  ·  {question}", ink_style(8.4, font="SansBold", color=GREEN))
    if not narrow and slug == "astar":
        left = inside * .53
        text_nodes = [node for node in nodes if not len(node) or node[0].tag != "img"]
        words = flatten(block_groups(text_nodes[:-1], left - 9, size, narrow, exam=True))
        options = [Paragraph(contents(li), ink_style(size - .3)) for li in text_nodes[-1]]
        words.append(box([options[:2], options[2:]], [(left - 9) / 2] * 2))
        figure = next(node[0] for node in nodes if len(node) and node[0].tag == "img")
        layout = box([[words, picture(figure.get("src"), inside - left, 98)]], [left, inside - left])
        blocks = [layout]
    elif not narrow and slug == "python-defaults":
        words = flatten(block_groups(nodes[:1], inside, size, False, exam=True))
        left = inside * .51
        code = code_flow(nodes[1], left - 8, 9.3)
        option_groups = flatten(block_groups(nodes[2:], inside - left, size, False, exam=True))
        blocks = words + [box([[code, option_groups]], [left, inside - left])]
    else:
        blocks = flatten(block_groups(nodes, inside, size, narrow, exam=True))
    panel = [label, Spacer(1, 4.5), *blocks]
    return [box([[panel]], [width], [
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(MOSS)),
        ("LINEBEFORE", (0, 0), (0, 0), 1.5, colors.HexColor(RULE)),
        ("LEFTPADDING", (0, 0), (-1, -1), padding),
        ("RIGHTPADDING", (0, 0), (-1, -1), padding),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]), Spacer(1, 7)]


def practice_panel(nodes, width, size, two):
    label = Paragraph("Practice", ink_style(size + 1, font="SerifBold", color=RUST))
    blocks = flatten(block_groups(nodes, width - 16, size, two))
    return [box([[[label, Spacer(1, 4), *blocks]]], [width], [
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(PEACH)),
        ("LINEABOVE", (0, 0), (-1, 0), .9, colors.HexColor(RUST)),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])]


def flatten(groups):
    return [flow for group in groups for flow in group]


def block_height(blocks, width):
    return sum(block.wrap(width, HEIGHT)[1] for block in blocks)


def draw_blocks(pdf, blocks, left, top, width):
    for block in blocks:
        w, h = block.wrapOn(pdf, width, HEIGHT)
        if w > width + 0.15:
            raise ValueError(f"{type(block).__name__} exceeds the frame by {w - width:.1f} pt")
        top -= h
        align = getattr(block, "hAlign", "LEFT")
        block.drawOn(pdf, left + (width - w) / 2 if align == "CENTER" else left, top)
    return top


def running_head(pdf, page):
    pdf.setFillColor(colors.HexColor(GREEN))
    pdf.setFont("SansBold", 8)
    pdf.drawString(MARGIN, HEIGHT - 31, "GATE DATA SCIENCE & AI")
    pdf.drawRightString(WIDTH - MARGIN, HEIGHT - 31, "WEEK 2  /  DAY 1")
    pdf.setStrokeColor(colors.HexColor(RULE))
    pdf.setLineWidth(.55)
    pdf.line(MARGIN, HEIGHT - 36, WIDTH - MARGIN, HEIGHT - 36)
    pdf.setFont("Sans", 8)
    pdf.drawString(MARGIN, 24, "TRACING STRUCTURE")
    pdf.drawRightString(WIDTH - MARGIN, 24, str(page))


def cover(pdf):
    cover_path = DAY / "textbook-designs/cover.jpg"
    with PILImage.open(cover_path) as img:
        ratio = max(WIDTH / img.width, HEIGHT / img.height)
        w, h = ratio * img.width, ratio * img.height
    pdf.drawImage(ImageReader(str(cover_path)), (WIDTH - w) / 2, (HEIGHT - h) / 2, w, h)
    pdf.setFillColor(colors.HexColor(GREEN))
    pdf.setFont("SansBold", 10)
    pdf.drawString(54, HEIGHT - 89, "GATE DATA SCIENCE & AI   /   WEEK 2 · DAY 1")
    pdf.setFillColor(colors.HexColor(RUST))
    pdf.rect(54, HEIGHT - 104, 86, 2, stroke=0, fill=1)
    pdf.setFillColor(colors.HexColor(GREEN))
    pdf.setFont("SerifBold", 40)
    pdf.drawString(53, HEIGHT - 158, "Tracing structure")
    pdf.setFont("Sans", 11.8)
    pdf.drawString(54, HEIGHT - 182, "A* search, subspaces, linear systems and Python objects")
    pdf.showPage()


def fit_groups(groups, width, top, two):
    heights = [0, *accumulate(block_height(group, width) for group in groups)]
    room = top - BOTTOM
    for end in range(len(groups), 0, -1):
        cuts = range(1, end) if two and end > 1 else (end,)
        cut = min(cuts, key=lambda cut: max(heights[cut], heights[end] - heights[cut]))
        if max(heights[cut], heights[end] - heights[cut]) <= room:
            return cut, end
    return 0, 0


def make_chapter(pdf, lesson, page, top, two):
    slug, discipline, question, title, exam, reading, practice = lesson
    color = WHITE if two else GREEN
    kicker = Paragraph(discipline.upper(), ink_style(8.6, font="SansBold", color=RUST))
    header = Paragraph(escape(title), ink_style(22 if two else 23, 28, "SerifBold", color))
    if two:
        header = box([[header]], [CONTENT], [
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(GREEN)),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ])
    header = [kicker, Spacer(1, 4), header, Spacer(1, 9)]
    width = (CONTENT - GUTTER) / 2 if two else CONTENT
    size = 9.85 if two else 10.65
    wide_exam = not two or slug == "subspaces"
    first = exam_panel(slug, question, exam, CONTENT if wide_exam else width, size - .2, not wide_exam)
    if wide_exam:
        header.extend(first)
    read_header = [Paragraph("Reading", ink_style(size + 1.1, font="SerifBold", color=GREEN)), Spacer(1, 3)]
    wide_tail = []
    if two and slug == "astar":
        # Give the final heuristic example and the drills enough width for their notation.
        final_heading = max(i for i, node in enumerate(reading) if node.tag == "h3")
        wide_tail = flatten(block_groups(reading[final_heading:], CONTENT, size, two))
        wide_tail.extend(practice_panel(practice, CONTENT, 9.2, two))
        reading = reading[:final_heading]
    groups = block_groups(reading, width, size, two)
    groups[0] = read_header + groups[0]
    worked_sections = {"Watch a cheaper": 3, "Change the right side": 2,
                       "Trace three calls": 3, "Give every omitted": 3}
    for prefix, blocks in worked_sections.items():
        worked = next((i for i, group in enumerate(groups) if isinstance(group[0], Paragraph)
                       and group[0].text.startswith(prefix)), None)
        if worked is not None:
            groups[worked:worked + blocks] = [flatten(groups[worked:worked + blocks])]
    if not wide_tail:
        groups.append(practice_panel(practice, width, 9.2 if two else 9.8, two))
    if not wide_exam:
        groups.insert(0, first)

    header_height = block_height(header, CONTENT)
    cut, end = fit_groups(groups, width, top - header_height, two)
    if end < (2 if wide_exam else 3):
        pdf.showPage()
        page += 1
        running_head(pdf, page)
        top = HEIGHT - 47
        cut, end = fit_groups(groups, width, top - header_height, two)
    pdf.bookmarkHorizontalAbsolute(slug, top + 10)
    pdf.addOutlineEntry(title, slug)
    top = draw_blocks(pdf, header, MARGIN, top, CONTENT)
    while groups or wide_tail:
        if groups and not cut:
            raise ValueError(f"A reading block in {slug} is taller than the available page")
        if not wide_tail and end == len(groups) - 1 and end > 2:
            # Keep some reading with Practice on the continuation page.
            end -= 1
            cut = min(cut, end - int(two))
        left = draw_blocks(pdf, flatten(groups[:cut]), MARGIN, top, width)
        right = top
        if cut < end:
            right = draw_blocks(pdf, flatten(groups[cut:end]), MARGIN + width + GUTTER, top, width)
            middle = MARGIN + width + GUTTER / 2
            pdf.setStrokeColor(colors.HexColor(RULE))
            pdf.setLineWidth(.45)
            pdf.line(middle, top, middle, min(left, right))
        if min(left, right) < BOTTOM - .1:
            raise ValueError(f"{slug} overflows page {page}")
        groups = groups[end:]
        top = min(left, right)
        if not groups and wide_tail and top - 5 - block_height(wide_tail, CONTENT) >= BOTTOM:
            top = draw_blocks(pdf, wide_tail, MARGIN, top - 5, CONTENT)
            wide_tail = []
        top -= 18
        if groups or wide_tail:
            pdf.showPage()
            page += 1
            running_head(pdf, page)
            pdf.setFont("SerifBold", 11)
            pdf.drawString(MARGIN, HEIGHT - 54, title)
            top = HEIGHT - 65
            if not groups and block_height(wide_tail, CONTENT) + 5 > top - BOTTOM:
                raise ValueError(f"The final reading blocks in {slug} are taller than a page")
            cut, end = fit_groups(groups, width, top, two)
    return page, top


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--katex", type=Path, required=True, help="Local KaTeX package directory")
    parser.add_argument("--output-dir", type=Path, default=DAY)
    args = parser.parse_args()
    sources = [(DAY / f"{slug}.md").read_text() for slug, _, _ in LESSONS]
    formulas = render_formulas(sources, args.katex)
    register_fonts()
    lessons = []
    for metadata, source in zip(LESSONS, sources, strict=True):
        title, body = source.removeprefix("# ").split("\n## Previous-year question\n", 1)
        exam, body = body.split("\n## Reading\n", 1)
        reading, practice = body.split("\n## Practice\n", 1)
        lessons.append((*metadata, title.strip(), *(parse_markdown(section, formulas)
                                                   for section in (exam, reading, practice))))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for two, filename in ((False, "day1_textbook.pdf"), (True, "day1_textbook_adapt.pdf")):
        pdf = canvas.Canvas(str(args.output_dir / filename), pagesize=A4, pageCompression=1)
        pdf.setTitle("Tracing structure | GATE DA | Week 2, Day 1")
        cover(pdf)
        page = 2
        running_head(pdf, page)
        top = HEIGHT - 47
        for lesson in lessons:
            page, top = make_chapter(pdf, lesson, page, top, two)
        pdf.save()


if __name__ == "__main__":
    main()
