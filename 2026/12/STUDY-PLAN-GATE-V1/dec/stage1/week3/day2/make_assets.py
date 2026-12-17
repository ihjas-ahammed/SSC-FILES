"""Crop the GPT Image sheets and draw the exact diagrams for Week 3, Day 1.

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
SANS = PUB / "montserrat" / "Montserrat-SemiBold.otf"
INDIGO, CORAL, TEAL, SAFFRON, INK = "#3B2F7A", "#D9472F", "#23806F", "#B7831A", "#22212B"

# printed label of each cue (slug -> term); a slug that is missing here is printed with spaces for hyphens
LABELS = {
    "e-r-diagram": "E-R diagram", "table-relation": "table (relation)", "atomic-value": "atomic value",
    "first-normal-form": "first normal form", "third-normal-form": "third normal form (3NF)",
    "one-to-one": "one to one", "one-to-many": "one to many", "many-to-many": "many to many",
    "union-compatible": "union compatible", "limit-at-infinity": "limit as n → ∞",
    "linearly-independent": "linearly independent", "linearly-dependent": "linearly dependent",
}

# teaching panels: sheet, quadrant (row, col) and the caption printed under the crop
TEACH = {
    "teach-left-over": ("teach-A", (0, 0), "nothing left over: A ⊆ B", CORAL),
    "teach-two-hooks": ("teach-A", (0, 1), "every coat on a hook: A ⊆ B ∪ C", TEAL),
    "teach-staircase": ("teach-A", (1, 0), "many small steps, tiny total rise", INDIGO),
    "teach-squeeze": ("teach-A", (1, 1), "trapped between two walls", CORAL),
    "teach-split-table": ("teach-B", (0, 0), "one value per cell: a new table", INDIGO),
    "teach-spotlight": ("teach-B", (0, 1), "the dot product lights one direction", TEAL),
    "teach-box-corner": ("teach-B", (1, 0), "no fourth right angle in 3-D", CORAL),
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
    face = str(SANS) if not any(ch in text for ch in "→∞⊆∪") else "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"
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
