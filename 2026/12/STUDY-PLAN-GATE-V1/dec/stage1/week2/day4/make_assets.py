"""Crop the GPT Image sheets and draw the exact diagrams for Week 2, Day 4.

Run from any folder: python make_assets.py
Sheets come from textbook-designs/ (made with Codex GPT Image, prompts in p_*.txt).
Exact figures (setup, look and answer diagrams) are written by make_tikz.py as assets/*.tikz.tex.
Outputs go to assets/ and assets/term-cues/.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DAY = Path(__file__).resolve().parent
DESIGNS = DAY / "textbook-designs"
ASSETS = DAY / "assets"
CUES = ASSETS / "term-cues"
PUB = Path("/usr/share/texmf-dist/fonts/opentype/public")
SANS_BOLD = PUB / "cooperhewitt" / "CooperHewitt-Semibold.otf"
SERIF = PUB / "erewhon" / "Erewhon-Regular.otf"
SERIF_ITALIC = PUB / "erewhon" / "Erewhon-Italic.otf"
MONO = PUB / "inconsolata" / "Inconsolatazi4-Bold.otf"
COBALT, MAGENTA, VERMIL, OCHRE, SLATE, INK = "#1f3f9a", "#b0185e", "#d9481f", "#a87400", "#5e6b7d", "#24262c"

# sheet -> cue file names / printed labels in reading order (None = unused cell)
CUE_CELLS = {
    "cues-1": ["limit", "limit at infinity", "limit laws", "rational function",
               ("0/0 form", "zero-over-zero"), ("∞/∞ form", "infinity-over-infinity"),
               ("∞ − ∞ form", "infinity-minus-infinity"), "conjugate", "rationalize"],
    "cues-2": ["horizontal asymptote", "absolute value", "matrix", "dot product", "all-ones vector", "row sum",
               "weighted average", "matrix power", "identity matrix"],
    "cues-3": ["matrix polynomial", "homogeneous equation", "zero solution", "nullspace", "invertible", "singular",
               ("exactly one solution", "one-solution"), ("infinitely many solutions", "infinitely-many-solutions"),
               "no solution"],
    "cues-4": ["proposition", "truth value", "negation", "conjunction", "disjunction", "compound proposition",
               "truth table", ("the one false row", "conditional-false-row"),
               ("false hypothesis", "conditional-false-hypothesis")],
    "cues-5": ["converse", "contrapositive", "inverse", "logical equivalence", "tautology",
               ("not (p and q)", "de-morgan-not-and"), ("not (p or q)", "de-morgan-not-or"), "sample space", "event"],
    "cues-6": ["probability", "random variable", "joint probability", "conditional probability", "product rule",
               "probability tree", "partition", ("total probability", "total-probability"), ("Bayes' theorem", "bayes-theorem")],
    "cues-7": ["prior", "likelihood", "posterior", "normalization", None, None, None, None, None],
}
CUE_COPIES = {}

# teaching panels: sheet, quadrant (row, col) and labels at fractions of the crop ('§' = sans, '`' = code)
TEACH = {
    "teach-towers": ("teach-A", (0, 0), [(0.5, 1.07, "§(t + 5) − t = 5 for every t", VERMIL)]),
    "teach-paint": ("teach-A", (0, 1), [(0.5, 1.07, "§weights add to 1: same colour out", COBALT)]),
    "teach-promise": ("teach-A", (1, 0), [(0.5, 1.07, "§p true, q false: the one false row", VERMIL)]),
    "teach-machines": ("teach-A", (1, 1), [(0.5, 1.07, "§same lamp in every row: equivalent", MAGENTA)]),
    "teach-trace-back": ("teach-B", (0, 0), [(0.5, 1.07, "§seen: the ball. Asked: which box?", COBALT)]),
    "teach-spotlight": ("teach-B", (0, 1), [(0.5, 1.07, "§given “win”: keep only the lit column", MAGENTA)]),
    "teach-approach": ("teach-B", (1, 0), [(0.5, 1.07, "§nearer and nearer, never on the fence", COBALT)]),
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
            face = "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf" if "∞" in term else str(SANS_BOLD)
            font = ImageFont.truetype(face, size)
            while draw.textlength(term, font=font) > 530:
                size -= 2
                font = ImageFont.truetype(face, size)
            draw.text((280, canvas.height - 18), term, font=font, fill=MAGENTA, anchor="ms")
            font = ImageFont.truetype(str(SANS_BOLD), 46)
            slug = slug or term.replace("'", '').replace(' ', '-').lower()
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
        if art.height > art.width:  # widen a tall, narrow crop on its own paper colour
            wide = Image.new("RGB", (round(art.height * 1.15), art.height), art.getpixel((2, 2)))
            wide.paste(art, ((wide.width - art.width) // 2, 0))
            art = wide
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


def tikz_figures():
    """Compile the exact diagrams (assets/*.tikz.tex, standalone TikZ) to PDF and a PNG preview."""
    import subprocess
    import pymupdf as fitz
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
    import make_tikz  # noqa: F401  (writes assets/*.tikz.tex)
    tikz_figures()


if __name__ == "__main__":
    main()
