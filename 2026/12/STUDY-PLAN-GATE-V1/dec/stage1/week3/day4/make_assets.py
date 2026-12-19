"""Crop the GPT Image sheets and draw the exact diagrams for Week 3, Day 4.

Run: python3 make_assets.py
Sheets come from textbook-designs/ (Codex GPT Image, prompts in p_*.txt; cue cell order in cue_plan.json).
Exact figures are written by make_tikz.py as assets/*.tikz.tex and compiled here with XeLaTeX.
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
SANS = Path("/usr/share/texmf-dist/fonts/opentype/public/inter/Inter-SemiBold.otf")
NAVY, TEAL, CORAL, MUSTARD = "#1B2A5E", "#0B7268", "#C23B2C", "#8F6A0C"

LABELS = {
    "and": "and  ∧", "or": "or  ∨", "null": "NULL", "common-attributes": "common attributes",
    "natural-join": "natural join ⋈", "empty-relation": "empty relation", "selection": "selection σ",
    "projection": "projection Π", "local-minimum": "local minimum", "local-maximum": "local maximum",
    "absolute-minimum": "absolute minimum", "critical-point": "critical point", "sign-change": "sign change of f′",
    "second-derivative": "second derivative f″", "concave-up": "concave up", "concave-down": "concave down",
    "test-fails": "f″(c) = 0: test fails", "strictly-increasing": "strictly increasing",
    "mean-value": "Mean Value Theorem", "growing-slope": "f″ > 0: f′ grows", "at-most-once": "at most once",
    "convex": "convex: chord above", "strictly-convex": "strictly convex", "tangent-below": "tangent below",
    "stationary-point": "stationary point", "no-minimum": "no minimum", "global-minimizer": "global minimizer",
    "sample-space": "sample space Ω", "event": "event", "complement": "complement Aᶜ",
    "equally-likely": "equally likely", "multiplication-principle": "multiplication principle",
    "independent": "independent", "mutually-independent": "mutually independent", "at-least-one": "at least one",
    "series-system": "series system",
}
SKIP_CUES = {"no-ones"}

# teaching panels: (sheet, rows, cols, [(row, col), ...] side by side, caption, colour)
TEACH = {
    "teach-match-tags": ("teach-A", 2, 2, [(0, 0)], "pair only where the tags match", CORAL),
    "teach-cup": ("teach-A", 2, 2, [(1, 0)], "flat and bending up: lowest nearby", TEAL),
    "teach-hill": ("teach-A", 2, 2, [(1, 1)], "flat and bending down: highest nearby", NAVY),
    "teach-one-bottom": ("teach-B", 2, 2, [(0, 0)], "one bowl, one lowest point", TEAL),
    "teach-no-bottom": ("teach-B", 2, 2, [(0, 1)], "bends up, yet no lowest point", CORAL),
    "teach-no-ones": ("cues-5", 3, 3, [(0, 2)], "every die avoids the 1", NAVY),
    "teach-shrink": ("teach-B", 2, 2, [(1, 1)], "each die multiplies by 5/6", MUSTARD),
}


def paper_color(img):
    return img.getpixel((4, 4))


def trim(img, pad=0.06, tol=34):
    """Crop to the pixels that differ from the sheet's paper colour, with padding."""
    bg = paper_color(img)
    px = img.load()
    w, h = img.size
    mask = Image.new("L", img.size, 0)
    mp = mask.load()
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            r, g, b = px[x, y]
            if abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) > tol:
                mp[x, y] = 255
    box = mask.getbbox()
    if box is None:
        return img
    x0, y0, x1, y1 = box
    p = int(pad * max(x1 - x0, y1 - y0))
    return img.crop((max(0, x0 - p), max(0, y0 - p), min(w, x1 + p), min(h, y1 + p)))


def cell(sheet, rows, cols, r, c, inset=0.03):
    w, h = sheet.width / cols, sheet.height / rows
    dx, dy = inset * w, inset * h
    return sheet.crop((int(c * w + dx), int(r * h + dy), int((c + 1) * w - dx), int((r + 1) * h - dy)))


def font_for(text, size):
    face = str(SANS) if all(ord(ch) < 0x2000 for ch in text) else "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(face, size)


def labelled(art, text, color, width=600, bottom=74, max_h=440):
    scale = min((width - 24) / art.width, max_h / art.height)
    art = art.resize((round(art.width * scale), round(art.height * scale)), Image.LANCZOS)
    canvas = Image.new("RGB", (width, art.height + bottom + 14), paper_color(art))
    canvas.paste(art, ((width - art.width) // 2, 8))
    draw = ImageDraw.Draw(canvas)
    size = 44
    font = font_for(text, size)
    while draw.textlength(text, font=font) > width - 30:
        size -= 2
        font = font_for(text, size)
    draw.text((width / 2, canvas.height - 24), text, font=font, fill=color, anchor="ms")
    return canvas


def make_cues():
    plan = json.loads((DESIGNS / "cue_plan.json").read_text())
    for name, slugs in plan:
        sheet = Image.open(DESIGNS / f"{name}.png").convert("RGB")
        for i, slug in enumerate(slugs):
            if slug in SKIP_CUES:
                continue
            art = trim(cell(sheet, 3, 3, i // 3, i % 3))
            text = LABELS.get(slug, slug.replace("-", " "))
            labelled(art, text, NAVY).save(CUES / f"{slug}.jpg", quality=86, optimize=True)


def make_teaching():
    for name, (sheet_name, rows, cols, cells, text, color) in TEACH.items():
        sheet = Image.open(DESIGNS / f"{sheet_name}.png").convert("RGB")
        arts = [trim(cell(sheet, rows, cols, r, c, inset=0.02), pad=0.05) for r, c in cells]
        if len(arts) > 1:
            h = max(a.height for a in arts)
            arts = [a.resize((round(a.width * h / a.height), h), Image.LANCZOS) for a in arts]
            gap = 40
            row = Image.new("RGB", (sum(a.width for a in arts) + gap * (len(arts) - 1), h), paper_color(arts[0]))
            x = 0
            for a in arts:
                row.paste(a, (x, 0))
                x += a.width + gap
            arts = [row]
        labelled(arts[0], text, color, width=1000 if len(cells) > 1 else 800, bottom=86, max_h=560).save(
            ASSETS / f"{name}.jpg", quality=86, optimize=True)


def tikz_figures():
    import pymupdf
    for source in sorted(ASSETS.glob("*.tikz.tex")):
        stem = source.name.removesuffix(".tikz.tex")
        run = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", f"-jobname={stem}", source.name],
                             cwd=ASSETS, capture_output=True, text=True)
        if run.returncode:
            raise SystemExit("xelatex failed for %s:\n%s" % (stem, run.stdout[-2500:]))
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
