"""Crop the GPT Image sheets and draw the exact diagrams for Week 4, Day 1.

Run: python3 make_assets.py
Sheets come from textbook-designs/ (Codex GPT Image, prompts in p_*.txt; cue cell order in cue_plan.json).
Exact figures are written by make_tikz.py as assets/*.tikz.tex and compiled here with XeLaTeX.
Outputs go to assets/ and assets/term-cues/; a contact sheet of every crop goes to
textbook-designs/crop-check.jpg so each crop can be looked at in one view.

Cropping (task_createday.md, Codex step 4): the gutters are found on each sheet, not assumed at fixed
fractions. A column (row) of the sheet is empty when almost none of its pixels differ from the gutter colour;
the cut between two cells is the middle of the empty run nearest the expected boundary. Each cell is then
trimmed to its drawing (twice: first to a drawn cell box if the sheet has one, then to the drawing inside it).
"""
from pathlib import Path
import json
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFont

DAY = Path(__file__).resolve().parent
DESIGNS = DAY / "textbook-designs"
ASSETS = DAY / "assets"
CUES = ASSETS / "term-cues"
SANS = Path("/usr/share/texmf-dist/fonts/opentype/public/inter/Inter-SemiBold.otf")
INK, OXBLOOD, VERDIGRIS, GOLD = "#23262B", "#7A1F2B", "#2E7D6F", "#8A6A1F"

LABELS = {
    "tuple-relational-calculus": "tuple relational calculus", "tuple-variable": "tuple variable t",
    "attribute-value": "attribute value t[A]", "membership": "membership t ∈ r", "formula": "formula P(t)",
    "existential-quantifier": "there exists ∃", "witness": "witness", "free-variable": "free variable",
    "bound-variable": "bound variable", "universal-quantifier": "for every ∀", "negation": "not ¬",
    "sorting": "sorting", "in-place": "in place", "swap": "swap", "pass": "pass",
    "bubble-sort": "bubble sort", "insertion-sort": "insertion sort", "selection-sort": "selection sort",
    "loop-invariant": "loop invariant", "sorted-prefix": "sorted prefix", "final-position": "final position",
    "power-rule": "power rule", "local-maximum": "local maximum", "local-minimum": "local minimum",
    "critical-point": "critical point", "polynomial-root": "root", "sign-chart": "sign chart of f′",
    "first-derivative-test": "first derivative test", "second-derivative-test": "second derivative test",
    "concave-up": "concave up", "concave-down": "concave down", "absolute-minimum": "absolute minimum",
    "ones-vector": "ones vector 1", "outer-product": "outer product uvᵀ", "mean": "mean",
    "centering": "centering", "transpose": "transpose Aᵀ", "symmetric-matrix": "symmetric matrix",
    "identity-matrix": "identity matrix I", "idempotent": "idempotent P² = P",
    "projection-matrix": "projection matrix", "trace": "trace", "involution": "involution A² = I",
}

# teaching panels: name -> (sheet, rows, cols, (row, col), caption, colour)
TEACH = {
    "teach-lantern": ("teach-A", 2, 2, (0, 0), "keep a row only when it has a witness", VERDIGRIS),
    "teach-mirror": ("teach-A", 2, 2, (0, 1), "every row is its own witness", GOLD),
    "teach-trough": ("teach-A", 2, 2, (1, 0), "bubble sort: the largest rolls to the end", OXBLOOD),
    "teach-cards": ("teach-A", 2, 2, (1, 1), "insertion sort: slide the next card into the hand", VERDIGRIS),
    "teach-tongs": ("teach-B", 2, 2, (0, 0), "selection sort: the smallest goes to the front", OXBLOOD),
    "teach-hills": ("teach-B", 2, 2, (0, 1), "min, max, min: test each flat point", VERDIGRIS),
    "teach-lamp": ("teach-B", 2, 2, (1, 0), "a projection: the shadow of a shadow is itself", GOLD),
}


def corner_color(img):
    """Median colour of the four corner patches (the gutter or paper colour)."""
    w, h = img.size
    k = max(4, h // 60)
    vals = []
    for box in ((0, 0, k, k), (w - k, 0, w, k), (0, h - k, k, h), (w - k, h - k, w, h)):
        vals += list(img.crop(box).get_flattened_data())
    return tuple(sorted(v[c] for v in vals)[len(vals) // 2] for c in range(3))


def ink_mask(img, bg, tol=40):
    """L image: 255 where a pixel differs from bg by more than tol (sum over channels, approximately)."""
    diff = ImageChops.difference(img, Image.new("RGB", img.size, bg))
    r, g, b = diff.split()
    total = ImageChops.add(ImageChops.add(r, g), b)    # clipped at 255, fine for a threshold
    return total.point(lambda v: 255 if v > tol else 0)


def profile(mask, axis):
    """Fraction of ink pixels per column (axis=0) or per row (axis=1)."""
    w, h = mask.size
    line = mask.resize((w, 1) if axis == 0 else (1, h), Image.BOX)
    return [v / 255 for v in line.get_flattened_data()]


def cuts(prof, n, frac=0.004):
    """Cut positions for n bands from an ink profile (fraction of ink pixels per line)."""
    size = len(prof)
    runs, start = [], None
    for i, v in enumerate(list(prof) + [1.0]):
        e = v <= frac
        if e and start is None:
            start = i
        elif not e and start is not None:
            runs.append((start, i))
            start = None
    out = [0]
    for k in range(1, n):
        want = k * size / n
        near = [r for r in runs if abs((r[0] + r[1]) / 2 - want) < 0.14 * size and r[1] - r[0] >= 6]
        if near:
            r = min(near, key=lambda r: abs((r[0] + r[1]) / 2 - want))
            out.append((r[0] + r[1]) // 2)
        else:
            out.append(int(want))
            print("  no gutter found near %.2f: fixed cut" % (k / n))
    out.append(size)
    return out


def grid(sheet, rows, cols):
    m = ink_mask(sheet, corner_color(sheet))
    return cuts(profile(m, 0), cols), cuts(profile(m, 1), rows)


def trim(img, pad=0.05):
    """Crop to the drawing: lines with ink (pixels unlike the corner colour), with padding."""
    m = ink_mask(img, corner_color(img))
    cols_ok = [i for i, v in enumerate(profile(m, 0)) if v > 0.003]
    rows_ok = [i for i, v in enumerate(profile(m, 1)) if v > 0.003]
    if not rows_ok or not cols_ok:
        return img
    x0, x1, y0, y1 = cols_ok[0], cols_ok[-1] + 1, rows_ok[0], rows_ok[-1] + 1
    p = int(pad * max(x1 - x0, y1 - y0))
    w, h = img.size
    return img.crop((max(0, x0 - p), max(0, y0 - p), min(w, x1 + p), min(h, y1 + p)))


def cell_art(sheet, xs, ys, r, c):
    box = sheet.crop((xs[c], ys[r], xs[c + 1], ys[r + 1]))
    first = trim(box, pad=0.0)
    if first.size != box.size and min(first.size) > 0.6 * min(box.size):
        # a drawn cell box: trim again inside it, against the box colour
        inner = first.crop((6, 6, first.width - 6, first.height - 6))
        return trim(inner, pad=0.05)
    return trim(box, pad=0.05)


def font_for(text, size):
    face = str(SANS) if all(ord(ch) < 0x100 for ch in text) else "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(face, size)


def labelled(art, text, color, width=600, bottom=74, max_h=440):
    scale = min((width - 24) / art.width, max_h / art.height)
    art = art.resize((round(art.width * scale), round(art.height * scale)), Image.LANCZOS)
    bg = corner_color(art)
    canvas = Image.new("RGB", (width, art.height + bottom + 14), bg)
    canvas.paste(art, ((width - art.width) // 2, 8))
    draw = ImageDraw.Draw(canvas)
    size = 44
    font = font_for(text, size)
    while draw.textlength(text, font=font) > width - 30:
        size -= 2
        font = font_for(text, size)
    draw.text((width / 2, canvas.height - 24), text, font=font, fill=color, anchor="ms")
    return canvas


def make_cues(shots):
    plan = json.loads((DESIGNS / "cue_plan.json").read_text())
    for name, slugs in plan:
        sheet = Image.open(DESIGNS / f"{name}.png").convert("RGB")
        xs, ys = grid(sheet, 3, 3)
        print(name, "cuts x", xs, "y", ys)
        for i, slug in enumerate(slugs):
            art = cell_art(sheet, xs, ys, i // 3, i % 3)
            out = labelled(art, LABELS.get(slug, slug.replace("-", " ")), INK)
            out.save(CUES / f"{slug}.jpg", quality=86, optimize=True)
            shots.append(out)


def make_teaching(shots):
    grids = {}
    for name, (sheet_name, rows, cols, (r, c), text, color) in TEACH.items():
        sheet = Image.open(DESIGNS / f"{sheet_name}.png").convert("RGB")
        if sheet_name not in grids:
            grids[sheet_name] = grid(sheet, rows, cols)
            print(sheet_name, "cuts", grids[sheet_name])
        xs, ys = grids[sheet_name]
        out = labelled(cell_art(sheet, xs, ys, r, c), text, color, width=800, bottom=86, max_h=560)
        out.save(ASSETS / f"{name}.jpg", quality=86, optimize=True)
        shots.append(out)


def contact(shots):
    """One sheet of every crop, to look at before the build."""
    th = [s.copy() for s in shots]
    for t in th:
        t.thumbnail((240, 240))
    cols = 8
    rows = (len(th) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 250, rows * 250), "white")
    for i, t in enumerate(th):
        sheet.paste(t, ((i % cols) * 250 + 5, (i // cols) * 250 + 5))
    sheet.save(DESIGNS / "crop-check.jpg", quality=80)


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
    shots = []
    make_cues(shots)
    make_teaching(shots)
    contact(shots)
    subprocess.run(["python3", str(DAY / "make_tikz.py")], check=True)
    tikz_figures()


if __name__ == "__main__":
    main()
