"""Crop the GPT Image sheets and draw the exact diagrams for Week 2, Day 3.

Run from any folder: python make_assets.py
Sheets come from textbook-designs/ (made with Codex GPT Image, prompts in p_*.txt).
Exact figures (the GATE Q.4 redraw, setup and answer diagrams) are assets/*.tikz.tex.
Outputs go to assets/ and assets/term-cues/.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DAY = Path(__file__).resolve().parent
DESIGNS = DAY / "textbook-designs"
ASSETS = DAY / "assets"
CUES = ASSETS / "term-cues"
PUB = Path("/usr/share/texmf-dist/fonts/opentype/public")
SANS_BOLD = PUB / "fira" / "FiraSans-SemiBold.otf"
SERIF = PUB / "libertinus-fonts" / "LibertinusSerif-Regular.otf"
SERIF_ITALIC = PUB / "libertinus-fonts" / "LibertinusSerif-Italic.otf"
MONO = PUB / "fira" / "FiraMono-Medium.otf"
PLUM, FOREST, CORAL, MUSTARD, SLATE, INK = "#5a2453", "#2a6342", "#b9432b", "#9a6f00", "#5f7184", "#2a2230"

# sheet -> cue file names / printed labels in reading order (None = unused cell)
CUE_CELLS = {
    "cues-1": [None, "state", "search tree", "frontier", "uninformed search", "heuristic function",
               "informed search", "breadth-first search", "FIFO queue"],
    "cues-2": ["depth-first search", "stack", "depth-limited search", "A* search", "analogy", "synonym",
               "antonym", "word and intensity", "distractor"],
    "cues-3": ["sample space", "event", "union", "intersection", "complement", "empty set", "disjoint",
               "Venn diagram", "region"],
    "cues-5": ["path cost"],
    "cues-4": ["alias", "mutable", "namespace", "local scope", "name resolution", "first-class object",
               "nested function", "closure", None],
    # added in the remake after the Day 2 review: one cue per form, and new terms
    "cues-6": ["best-first search", "uniform-cost search", "greedy best-first search",
               ("limit above the goal", "depth-limit-above-goal"), ("limit reaches the goal", "depth-limit-reaches-goal"),
               "branching factor", "sound-alike distractor", "relation distractor", "subset"],
    "cues-7": ["probability", ("regions of two shapes", "two-shape-regions"),
               ("regions of three shapes", "three-shape-regions"), ("list made in each call", "own-list"),
               ("one shared list", "shared-list"), "order of growth", None, None, None],
}
CUE_COPIES = {}

# teaching panels: sheet, quadrant (row, col) and labels at fractions of the crop ('§' = sans, '`' = code)
TEACH = {
    "teach-uninformed": ("teach-A", (0, 0), []),
    "teach-informed-right": ("teach-A", (0, 1), []),
    "teach-bridge": ("teach-A", (1, 0), [(0.10, 1.08, "§abandon", PLUM), (0.31, 1.08, "§desert", PLUM),
                                        (0.60, 1.08, "§assist", PLUM), (0.82, 1.08, "§?", CORAL)]),
    "teach-strength": ("teach-A", (1, 1), [(0.24, 1.08, "§same strength", SLATE),
                                          (0.74, 1.08, "§higher degree", CORAL)]),
    "teach-inside": ("teach-B", (0, 0), []),
    "teach-factory": ("teach-B", (0, 1), [(0.24, 1.07, "`make_tally()", PLUM), (0.62, 1.07, "`a", INK),
                                         (0.88, 1.07, "`b", INK)]),
    "teach-own-basket": ("teach-B", (1, 0), [(0.27, 1.06, "`a('x')", PLUM), (0.73, 1.06, "`b: list 2 unchanged", FOREST)]),
    "teach-frontier": ("teach-B", (1, 1), []),
}


def trim(img, pad=0.06, threshold=238):
    """Crop to the non-white content of img, with padding."""
    gray = img.convert("L").point(lambda v: 255 if v < threshold else 0)
    box = gray.getbbox()
    if box is None:
        return None
    x0, y0, x1, y1 = box
    p = int(pad * max(x1 - x0, y1 - y0))
    return img.crop((max(0, x0 - p), max(0, y0 - p), min(img.width, x1 + p), min(img.height, y1 + p)))


def cell(sheet, rows, cols, r, c, inset=0.015):
    w, h = sheet.width / cols, sheet.height / rows
    dx, dy = inset * sheet.width, inset * sheet.height
    return sheet.crop((int(c * w + dx), int(r * h + dy), int((c + 1) * w - dx), int((r + 1) * h - dy)))


def fit(img, width=560, bottom=0):
    """Scale img to a fixed width on a white canvas, keeping its own height, plus room for a label."""
    scale = min((width - 20) / img.width, 420 / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    canvas = Image.new("RGB", (width, img.height + bottom + 12), "white")
    canvas.paste(img, ((width - img.width) // 2, 6))
    return canvas


def make_cues():
    font = ImageFont.truetype(str(SANS_BOLD), 46)
    for name, terms in CUE_CELLS.items():
        path = DESIGNS / f"{name}.png"
        if not path.exists():
            print("missing", path)
            continue
        sheet = Image.open(path).convert("RGB")
        jobs = list(enumerate(terms))
        jobs += [(i, term) for term, (sheet_name, i) in CUE_COPIES.items() if sheet_name == name]
        for i, term in jobs:
            if term is None:
                continue
            term, slug = term if isinstance(term, tuple) else (term, None)
            art = trim(sheet if len(terms) == 1 else cell(sheet, 3, 3, i // 3, i % 3))
            canvas = fit(art, 560, bottom=66)
            draw = ImageDraw.Draw(canvas)
            size = 46
            while draw.textlength(term, font=font) > 530:
                size -= 2
                font = ImageFont.truetype(str(SANS_BOLD), size)
            draw.text((280, canvas.height - 18), term, font=font, fill=FOREST, anchor="ms")
            font = ImageFont.truetype(str(SANS_BOLD), 46)
            slug = slug or term.replace('*', '-star').replace(' ', '-').lower()
            canvas.save(CUES / f"{slug}.jpg", quality=88, optimize=True)


def label(draw, x, y, text, size, color=INK):
    """Draw a label. '§' marks sans-serif text; otherwise italic math with '_' starting a subscript."""
    if text.startswith("§"):
        draw.text((x, y), text[1:], font=ImageFont.truetype(str(SANS_BOLD), int(size * .8)), fill=color,
                  anchor="mm")
        return
    if text.startswith("`"):
        draw.text((x, y), text[1:], font=ImageFont.truetype(str(MONO), int(size * .78)), fill=color,
                  anchor="mm")
        return
    main, _, sub = text.partition("_")
    font = ImageFont.truetype(str(SERIF_ITALIC), size)
    draw.text((x, y), main, font=font, fill=color, anchor="lm")
    if sub:
        small = ImageFont.truetype(str(SERIF), int(size * .66))
        draw.text((x + draw.textlength(main, font=font) + 2, y + size * .28), sub, font=small, fill=color,
                  anchor="lm")


def make_teaching():
    for name, (sheet_name, (r, c), labels) in TEACH.items():
        sheet = Image.open(DESIGNS / f"{sheet_name}.png").convert("RGB")
        art = trim(cell(sheet, 2, 2, r, c, inset=0.01), pad=0.05)
        if labels:
            width = 900
            art = art.resize((width, round(art.height * width / art.width)), Image.LANCZOS)
            below = max(fy for _, fy, _, _ in labels)
            if below > 1:
                grown = Image.new("RGB", (art.width, round(art.height * (below + .06))), "white")
                grown.paste(art, (0, 0))
                art, base = grown, art.height
            else:
                base = art.height
            draw = ImageDraw.Draw(art)
            for fx, fy, text, color in labels:
                fy = fy * base / art.height
                label(draw, fx * art.width, fy * art.height, text, 52, color)
        art.save(ASSETS / f"{name}.jpg", quality=88, optimize=True)


def join_informed():
    """Uninformed and informed travellers side by side, with typeset headings."""
    left = Image.open(ASSETS / "teach-uninformed.jpg")
    right = Image.open(ASSETS / "teach-informed-right.jpg")
    height = 620
    left = left.resize((round(left.width * height / left.height), height), Image.LANCZOS)
    right = right.resize((round(right.width * height / right.height), height), Image.LANCZOS)
    h = max(left.height, right.height)
    top = 76
    canvas = Image.new("RGB", (left.width + right.width + 40, h + top), "white")
    canvas.paste(left, (0, top))
    canvas.paste(right, (left.width + 40, top + (h - right.height)))
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(str(SANS_BOLD), 48)
    draw.text((left.width / 2, 40), "uninformed: no clue", font=font, fill=SLATE, anchor="mm")
    draw.text((left.width + 40 + right.width / 2, 40), "informed: uses h(n)", font=font, fill=FOREST, anchor="mm")
    canvas.save(ASSETS / "teach-informed.jpg", quality=88, optimize=True)


def legend_frontier():
    """Add a colour legend under the frontier grid."""
    art = Image.open(ASSETS / "teach-frontier.jpg")
    rows = [(PLUM, "expanded"), ("#5fae2e", "frontier"), ("#e9dcc0", "not reached")]
    canvas = Image.new("RGB", (art.width, art.height + 90), "white")
    canvas.paste(art, (0, 0))
    draw = ImageDraw.Draw(canvas)
    size = 40
    font = ImageFont.truetype(str(SANS_BOLD), size)
    while 30 + sum(92 + draw.textlength(t, font=font) for _, t in rows) > art.width:
        size -= 2
        font = ImageFont.truetype(str(SANS_BOLD), size)
    x = 30
    for colour, text in rows:
        draw.rectangle((x, art.height + 30, x + 34, art.height + 64), fill=colour, outline="#8a8a8a")
        draw.text((x + 46, art.height + 47), text, font=font, fill=INK, anchor="lm")
        x += 46 + draw.textlength(text, font=font) + 46
    canvas.save(ASSETS / "teach-frontier.jpg", quality=88, optimize=True)


def tikz_figures():
    """Compile the exact diagrams (assets/*.tikz.tex, standalone TikZ) to PDF and a PNG preview."""
    import subprocess
    import fitz
    for source in sorted(ASSETS.glob("*.tikz.tex")):
        stem = source.name.removesuffix(".tikz.tex")
        subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", f"-jobname={stem}",
                        source.name], cwd=ASSETS, check=True, capture_output=True)
        for junk in (".aux", ".log"):
            (ASSETS / f"{stem}{junk}").unlink(missing_ok=True)
        page = fitz.open(ASSETS / f"{stem}.pdf")[0]
        page.get_pixmap(dpi=220).save(ASSETS / f"{stem}.png")


def main():
    CUES.mkdir(parents=True, exist_ok=True)
    make_cues()
    make_teaching()
    join_informed()
    legend_frontier()
    tikz_figures()


if __name__ == "__main__":
    main()
