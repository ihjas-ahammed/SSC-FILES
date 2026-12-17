"""Crop the GPT Image sheets and draw the exact diagrams for Week 3, Day 2.

Run from any folder: python make_assets.py
Sheets come from textbook-designs/ (made with Codex GPT Image, prompts in p_*.txt; cell order in cue_plan.json).
Exact figures (setup, look and worked diagrams) are written by make_tikz.py as assets/*.tikz.tex.
Outputs go to assets/ and assets/term-cues/.
"""
from pathlib import Path
import json
import subprocess

from PIL import Image, ImageDraw, ImageFont

DAY = Path(__file__).resolve().parent
DESIGNS = DAY / "textbook-designs"
ASSETS = DAY / "assets"
CUES = ASSETS / "term-cues"
PUB = Path("/usr/share/texmf-dist/fonts/opentype/public")
SANS = PUB / "inter" / "Inter-SemiBold.otf"
INDIGO, CORAL, TEAL, SAFFRON, INK = "#5B1F5E", "#D2601A", "#1F5FB0", "#6E8B2A", "#1F1D26"

# printed label of each cue (slug -> term); a slug that is missing here is printed with spaces for hyphens
LABELS = {
    "numeric-attribute": "numeric attribute", "standard-deviation": "standard deviation",
    "min-max-normalization": "min-max normalization", "decimal-scaling": "decimal scaling",
    "relational-algebra": "relational algebra", "cartesian-product": "Cartesian product",
    "natural-join": "natural join", "piecewise-function": "piecewise function",
    "left-hand-limit": "left-hand limit", "right-hand-limit": "right-hand limit",
    "jump": "jump discontinuity", "right-hand-derivative": "right-hand derivative",
    "left-hand-derivative": "left-hand derivative", "sequential-search": "sequential search",
    "worst-case": "worst case", "binary-search": "binary search", "divide-and-conquer": "divide and conquer",
    "logarithm": "logarithm (lg)", "z-score": "z-score", "continuous": "continuous at a point",
}

# teaching panels: sheet, quadrant (row, col) and the caption printed under the crop
TEACH = {
    "teach-outweigh": ("teach-A", (0, 0), "big numbers outweigh small ones", CORAL),
    "teach-common-ruler": ("teach-A", (0, 1), "same count of spreads on both tapes", TEAL),
    "teach-pipeline": ("teach-A", (1, 0), "filter, join, keep columns", INDIGO),
    "teach-inside-out": ("teach-A", (1, 1), "read from the inside out", SAFFRON),
    "teach-joins": ("teach-B", (0, 0), "gap, corner, smooth join", INDIGO),
    "teach-car-corner": ("teach-B", (0, 1), "a corner has two directions", CORAL),
    "teach-halves": ("teach-B", (1, 0), "halve what is left", TEAL),
    "teach-dictionary": ("teach-B", (1, 1), "open at the middle", SAFFRON),
}


def trim(img, pad=0.06, threshold=225):
    """Crop to the content of img (darker than the cream paper), with padding."""
    gray = img.convert("L").point(lambda v: 255 if v < threshold else 0)
    box = gray.getbbox()
    if box is None:
        return None
    x0, y0, x1, y1 = box
    p = int(pad * max(x1 - x0, y1 - y0))
    return img.crop((max(0, x0 - p), max(0, y0 - p), min(img.width, x1 + p), min(img.height, y1 + p)))


def cell(sheet, rows, cols, r, c, inset=0.02):
    w, h = sheet.width / cols, sheet.height / rows
    dx, dy = inset * sheet.width, inset * sheet.height
    return sheet.crop((int(c * w + dx), int(r * h + dy), int((c + 1) * w - dx), int((r + 1) * h - dy)))


def paper(img):
    """Lay the crop on the sheet's own cream paper colour, square-ish, with room for the label."""
    return img.getpixel((3, 3))


def labelled(art, text, color, width=600, bottom=74):
    scale = min((width - 24) / art.width, 440 / art.height)
    art = art.resize((round(art.width * scale), round(art.height * scale)), Image.LANCZOS)
    canvas = Image.new("RGB", (width, art.height + bottom + 14), paper(art))
    canvas.paste(art, ((width - art.width) // 2, 8))
    draw = ImageDraw.Draw(canvas)
    size = 46
    face = str(SANS) if not any(ch in text for ch in "→∞⊆∪⌊⌋") else "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"
    font = ImageFont.truetype(face, size)
    while draw.textlength(text, font=font) > width - 30:
        size -= 2
        font = ImageFont.truetype(face, size)
    draw.text((width / 2, canvas.height - 22), text, font=font, fill=color, anchor="ms")
    return canvas


def make_cues():
    plan = json.loads((DESIGNS / "cue_plan.json").read_text())
    for name, slugs in plan:
        sheet = Image.open(DESIGNS / f"{name}.png").convert("RGB")
        for i, slug in enumerate(slugs):
            art = trim(cell(sheet, 3, 3, i // 3, i % 3))
            text = LABELS.get(slug, slug.replace("-", " "))
            labelled(art, text, INDIGO).save(CUES / f"{slug}.jpg", quality=86, optimize=True)


def make_teaching():
    for name, (sheet_name, (r, c), text, color) in TEACH.items():
        sheet = Image.open(DESIGNS / f"{sheet_name}.png").convert("RGB")
        art = trim(cell(sheet, 2, 2, r, c, inset=0.015), pad=0.05)
        labelled(art, text, color, width=900, bottom=86).save(ASSETS / f"{name}.jpg", quality=86, optimize=True)


def tikz_figures():
    """Compile the exact diagrams (assets/*.tikz.tex, standalone TikZ) to PDF and a PNG preview."""
    import pymupdf
    for source in sorted(ASSETS.glob("*.tikz.tex")):
        stem = source.name.removesuffix(".tikz.tex")
        subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", f"-jobname={stem}",
                        source.name], cwd=ASSETS, check=True, capture_output=True)
        for junk in (".aux", ".log"):
            (ASSETS / f"{stem}{junk}").unlink(missing_ok=True)
        pymupdf.open(ASSETS / f"{stem}.pdf")[0].get_pixmap(dpi=200).save(ASSETS / f"{stem}.png")


def main():
    CUES.mkdir(parents=True, exist_ok=True)
    make_cues()
    make_teaching()
    subprocess.run(["python3", str(DAY / "make_tikz.py")], check=True)
    tikz_figures()


if __name__ == "__main__":
    main()
