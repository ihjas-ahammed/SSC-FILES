"""Crop the GPT Image sheets and draw the exact diagrams for Week 2, Day 2.

Run from any folder: python make_assets.py
Sheets come from textbook-designs/ (made with Codex GPT Image, prompts in p_*.txt).
Outputs go to assets/ and assets/term-cues/.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DAY = Path(__file__).resolve().parent
DESIGNS = DAY / "textbook-designs"
ASSETS = DAY / "assets"
CUES = ASSETS / "term-cues"
GYRE = Path("/usr/share/texmf-dist/fonts/opentype/public/tex-gyre")
SANS_BOLD = GYRE / "texgyreheros-bold.otf"
SERIF = GYRE / "texgyrepagella-regular.otf"
SERIF_ITALIC = GYRE / "texgyrepagella-italic.otf"
NAVY, TEAL, SAFFRON, BRICK, INK = "#1d2a4d", "#0b6e70", "#d99300", "#b23a2b", "#1f2430"

# sheet, row, column  ->  cue file name and printed label (reading order)
CUE_CELLS = {
    "cues-1": ["hyperplane", "normal vector", "halfspace", "linearly separable",
               "convex combination", "convex set", "convex hull", "separating hyperplane", None],
    "cues-2": ["basis", "dimension", "orthogonal", "projection", "projection matrix",
               None, "nullspace", "orthogonal complement", "rank"],
    "cues-3": ["random variable", "expectation", "variance", "standard deviation", "covariance",
               "Gaussian", "standard normal", "affine transformation", None],
    "cues-4": ["mean", "median", "mode", "multimodal", "multiset", None, None, None, None],
    "cues-5": [None, "feature", "class", None, None, None, None, None, None],
    "cues-6": [None, None, None, None, "idempotent", None, None, None, None],
}

# extra labelled copies of a cell: file label -> (sheet, cell index)
CUE_COPIES = {"unimodal": ("cues-4", 2)}

# teaching panels: sheet, quadrant (row, col) and typeset labels at fractions of the crop
TEACH = {
    "teach-halfspace": ("teach-A2", (0, 0), [(0.33, 0.15, "a", BRICK), (0.15, 0.64, "§score > 0", TEAL),
                                             (0.66, 0.89, "§score < 0", "#9a6500")]),
    "teach-crossing": ("teach-A2", (0, 1), []),
    "teach-room": ("teach-A2", (1, 0), [(0.76, 0.33, "b", SAFFRON), (0.40, 0.16, "p_1", TEAL),
                                        (0.56, 0.90, "p_2", TEAL), (0.77, 0.62, "e", NAVY)]),
    "teach-line": ("teach-A2", (1, 1), [(0.31, 0.40, "b", SAFFRON), (0.71, 0.30, "e", NAVY),
                                        (0.46, 0.83, "p", TEAL), (0.90, 0.36, "a", NAVY)]),
    "teach-sign-up": ("teach-B", (0, 0), []),
    "teach-sign-down": ("teach-B", (0, 1), []),
    "teach-bell": ("teach-B", (1, 0), [(0.35, 1.06, "§−1", NAVY), (0.504, 1.06, "§0", NAVY),
                                       (0.656, 1.06, "§+1", NAVY)]),
    "teach-slots": ("teach-B", (1, 1), []),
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
            art = trim(cell(sheet, 3, 3, i // 3, i % 3))
            canvas = fit(art, 560, bottom=66)
            draw = ImageDraw.Draw(canvas)
            size = 46
            while draw.textlength(term, font=font) > 530:
                size -= 2
                font = ImageFont.truetype(str(SANS_BOLD), size)
            draw.text((280, canvas.height - 18), term, font=font, fill=TEAL, anchor="ms")
            font = ImageFont.truetype(str(SANS_BOLD), 46)
            canvas.save(CUES / f"{term.replace(' ', '-').lower()}.jpg", quality=88, optimize=True)


def label(draw, x, y, text, size, color=INK):
    """Draw a label. '§' marks sans-serif text; otherwise italic math with '_' starting a subscript."""
    if text.startswith("§"):
        draw.text((x, y), text[1:], font=ImageFont.truetype(str(SANS_BOLD), int(size * .8)), fill=color,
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


def join_sign():
    """Put the rising and falling panels side by side with typeset headings."""
    up = Image.open(ASSETS / "teach-sign-up.jpg")
    down = Image.open(ASSETS / "teach-sign-down.jpg")
    h = max(up.height, down.height)
    top = 70
    canvas = Image.new("RGB", (up.width + down.width + 40, h + top), "white")
    canvas.paste(up, (0, top))
    canvas.paste(down, (up.width + 40, top))
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(str(SERIF_ITALIC), 44)
    draw.text((up.width / 2, 40), "X = 3Z + 2", font=font, fill=TEAL, anchor="mm")
    draw.text((up.width + 40 + down.width / 2, 40), "X = −3Z + 2", font=font, fill=BRICK, anchor="mm")
    canvas.save(ASSETS / "teach-sign.jpg", quality=88, optimize=True)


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
    if (ASSETS / "teach-sign-up.jpg").exists():
        join_sign()
    tikz_figures()


if __name__ == "__main__":
    main()
