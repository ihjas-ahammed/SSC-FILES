"""Crop the GPT Image sheets and draw the exact diagrams for Week 4, Day 5.

Run: python3 make_assets.py
Sheets come from textbook-designs/ (Codex GPT Image, prompts in p_*.txt; cue cell order in cue_plan.json).
Exact figures are written by make_tikz.py as assets/*.tikz.tex and compiled here with XeLaTeX.
Outputs go to assets/ and assets/term-cues/; a contact sheet of every crop goes to
textbook-designs/crop-check.jpg so each crop can be looked at in one view.

Cropping (task_createday.md, Codex step 4): the gutters are found on each sheet, not assumed at fixed
fractions. A column (row) of the sheet is empty when almost none of its pixels differ from the gutter colour;
the cut between two cells is the middle of the empty run nearest the expected boundary. Each cell is then
trimmed to its drawing. Some sheets come with white gutters around lavender cells: there the white rim is
removed first, and the cell is then trimmed against its own background.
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
INK, TEAL, RASP = "#13294B", "#1746A2", "#B45309"

LABELS = {
    "aggregate-function": "many in, one out", "maximum": "the largest value", "where-clause": "only these rows stay", "count-of-rows": "how many rows", "subquery": "a query inside a query",
    "scalar-subquery": "one single value", "table-alias": "one table, two names", "strict-comparison": "equal is not enough", "null-value": "no value known",
    "half-open-interval": "left end out, right end in", "missing-end": "close, but not reached", "absolute-maximum": "the largest value taken", "tie": "the same height twice",
    "critical-point": "the slope is 0", "candidate-list": "a missing end is not here", "root": "f(x) = 0", "sign-change": "from + to −", "monotone-piece": "this piece only falls",
    "main-diagonal": "row number = column number", "upper-triangular-matrix": "zeros below the diagonal", "pivot": "the row turns on it", "multiplier": "m = 2: twice the row", "elimination-step": "a zero is made",
    "back-substitution": "from the last to the first", "operation-count": "count every operation", "triangular-sum": "1 + 2 + 3 + 4", "order-of-growth": "how fast it grows",
    "key-comparison": "which one is larger?", "swap": "change places", "needless-comparison": "already in order", "bubble-pass": "pair after pair", "shrinking-pass": "one look less each time",
    "early-stop": "no swap: stop", "insertion-by-swaps": "two swaps to the left", "stopping-comparison": "not larger: stop here", "nearly-sorted": "one wrong pair",
}
# drawn again: sheet 1 had flower ornament; single cells of the other sheets showed the wrong thing
_S1 = ("aggregate-function", "where-clause", "maximum", "count-of-rows", "subquery", "scalar-subquery", "table-alias", "strict-comparison", "null-value")
REDRAWN = {s: ("cues-5", 3, 3, divmod(k, 3)) for k, s in enumerate(_S1)}
REDRAWN.update({"half-open-interval": ("cues-6", 3, 3, (0, 0)), "missing-end": ("cues-6", 3, 3, (0, 1)), "multiplier": ("cues-6", 3, 3, (0, 2)),
                "insertion-by-swaps": ("cues-6", 3, 3, (1, 0)), "stopping-comparison": ("cues-6", 3, 3, (1, 1))})

# teaching panels: name -> (sheet, rows, cols, (row, col), caption, colour)
TEACH = {
    "teach-inner": ("cues-6", 3, 3, (2, 1), "the inner query gives the bar to beat", RASP),
    "teach-bar": ("cues-6", 3, 3, (1, 2), "two are above, one is only equal", RASP),
    "teach-ring": ("teach-A", 2, 2, (1, 0), "open ring: this end is missing", TEAL),
    "teach-broom": ("teach-B", 2, 2, (0, 0), "nothing to sweep away here", TEAL),
    "teach-rows": ("teach-B", 2, 2, (0, 1), "1 + 2 + 3 + 4 = 10", RASP),
    "teach-stop": ("cues-6", 3, 3, (2, 0), "past the tall one, then stop", RASP),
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


def panel(box):
    """A cell can be a panel with its own shade on a lighter sheet: cut the sheet away, so no edge of the panel shows.
    A line belongs to the panel when its median colour is nearer to the inside of the cell than to the gutter."""
    w, h = box.size
    med = lambda im: tuple(sorted(c)[len(c) // 2] for c in zip(*im.resize((min(im.width, 90), min(im.height, 90)), Image.NEAREST).get_flattened_data()))      # noqa: E731
    d = max(4, int(0.03 * w))
    inner = med(box.crop((int(w * .08), int(h * .08), int(w * .92), int(h * .12))))
    lines = {"x": [med(box.crop((x, int(h * .05), x + 1, int(h * .95)))) for x in (*range(d * 3), *range(w - d * 3, w))],
             "y": [med(box.crop((int(w * .05), y, int(w * .95), y + 1))) for y in (*range(d * 3), *range(h - d * 3, h))]}
    out = []
    for k, size in (("x", w), ("y", h)):
        ls, n = lines[k], d * 3
        gut = [q for q in (ls[0], ls[-1]) if sum(abs(a - b) for a, b in zip(q, inner)) > 6]
        if not gut:
            out.append((0, size))
            continue
        near = lambda c: sum(abs(a - b) for a, b in zip(c, inner)) <= min(sum(abs(a - b) for a, b in zip(c, g)) for g in gut)      # noqa: E731
        lo = max([i for i in range(n) if not near(ls[i])] or [-1]) + 1
        hi = min([size - n + i for i in range(n) if not near(ls[n + i])] or [size])
        out.append((lo + 6 if lo else 0, hi - 6 if hi < size else size))
    (x0, x1), (y0, y1) = out
    return box.crop((x0, y0, x1, y1))


def cell_art(sheet, xs, ys, r, c):
    return trim(panel(sheet.crop((xs[c], ys[r], xs[c + 1], ys[r + 1]))), pad=0.05)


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


def redrawn(slug):
    name, rows, cols, (r, c) = REDRAWN[slug]
    sheet = Image.open(DESIGNS / f"{name}.png").convert("RGB")
    xs, ys = grid(sheet, rows, cols)
    return cell_art(sheet, xs, ys, r, c)


def make_cues(shots):
    plan = json.loads((DESIGNS / "cue_plan.json").read_text())
    for name, slugs in plan:
        sheet = Image.open(DESIGNS / f"{name}.png").convert("RGB")
        xs, ys = grid(sheet, 3, 3)
        print(name, "cuts x", xs, "y", ys)
        for i, slug in enumerate(slugs):
            art = redrawn(slug) if slug in REDRAWN else cell_art(sheet, xs, ys, i // 3, i % 3)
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


def tikz_one(source):
    import pymupdf
    stem = source.name.removesuffix(".tikz.tex")
    run = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", f"-jobname={stem}", source.name],
                         cwd=ASSETS, capture_output=True, text=True)
    if run.returncode:
        raise SystemExit("xelatex failed for %s:\n%s" % (stem, run.stdout[-2500:]))
    for junk in (".aux", ".log"):
        (ASSETS / f"{stem}{junk}").unlink(missing_ok=True)
    pymupdf.open(ASSETS / f"{stem}.pdf")[0].get_pixmap(dpi=200).save(ASSETS / f"{stem}.png")


def tikz_figures():
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex:
        list(ex.map(tikz_one, sorted(ASSETS.glob("*.tikz.tex"))))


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
