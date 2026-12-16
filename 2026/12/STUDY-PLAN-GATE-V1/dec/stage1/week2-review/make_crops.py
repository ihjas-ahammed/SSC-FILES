"""Cut the Codex sheets in textbook-designs/ into cue cells (3x3) and teaching panels (2x2).

cues-N.png  -> cues/cues-N-K.jpg  (K = 1..9, reading order)
teach-X.png -> teach/teach-X-K.jpg (K = 1..4: top left, top right, bottom left, bottom right)

A missing sheet is skipped; the builder then prints a placeholder box for its crops.
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
SRC = HERE / "textbook-designs"
INSET = {"cues": 0.035, "teach": 0.04}
# per-crop overrides: (left, top, right, bottom) insets as fractions of the cell
OVERRIDE = {}


def cut(sheet, rows, cols, kind, out_dir):
    img = Image.open(sheet).convert("RGB")
    w, h = img.size
    cw, ch = w / cols, h / rows
    out_dir.mkdir(exist_ok=True)
    k = 0
    for r in range(rows):
        for c in range(cols):
            k += 1
            name = f"{sheet.stem}-{k}"
            l, t, rr, b = OVERRIDE.get(name, (INSET[kind],) * 4)
            box = (int(c * cw + l * cw), int(r * ch + t * ch),
                   int((c + 1) * cw - rr * cw), int((r + 1) * ch - b * ch))
            crop = img.crop(box)
            crop.thumbnail((900, 900))
            crop.save(out_dir / f"{name}.jpg", quality=86, optimize=True)
            print("cut", name, box)


def main():
    for sheet in sorted(SRC.glob("cues-*.png")):
        cut(sheet, 3, 3, "cues", HERE / "cues")
    for sheet in sorted(SRC.glob("teach-*.png")):
        cut(sheet, 2, 2, "teach", HERE / "teach")


if __name__ == "__main__":
    main()
