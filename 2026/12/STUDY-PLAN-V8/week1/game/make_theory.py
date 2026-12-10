# Cuts the readings of the two-column ("adapt") Day 2 and Day 3 textbooks into
# phone-width column images for the game's theory reader.
#
#   python3 make_theory.py      ->  theory/*.webp  +  theory.json
#
# Each reading starts at its PDF bookmark and runs, column by column (left, then
# right, then the next page), up to the next reading's bookmark. Each column
# slice is rendered at 2.4x, trimmed of blank rows, and saved as WebP, so the
# text, equations and figures are exactly those of the printed adapt edition.
import json, os, io
import pymupdf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'theory')
SCALE, QUALITY = 2.4, 55          # about 590 px wide: sharp on phones, about 40% smaller than 3.2x at q72
COLS = [(46, 292), (303, 549)]       # left and right column, PDF points
TOP, BOT = 28, 812                   # below the running header, above the page number
SPLIT = 297.6                        # gutter: bookmarks left of it belong to the left column

BOOKS = [('d2', 'Day 2', os.path.join(WEEK, 'day2', 'day2_textbook_adapt.pdf')),
         ('d3', 'Day 3', os.path.join(WEEK, 'day3', 'day3_textbook_adapt.pdf'))]


def trim(img):
    """Crop blank rows at the top and bottom; return None if the slice is empty."""
    g = img.convert('L')
    w, h = g.size
    px = g.load()
    def blank(y):
        return all(px[x, y] > 244 for x in range(0, w, 3))
    y0, y1 = 0, h - 1
    while y0 < h and blank(y0): y0 += 1
    while y1 > y0 and blank(y1): y1 -= 1
    if y1 - y0 < 12: return None
    pad = int(6 * SCALE)
    return img.crop((0, max(0, y0 - pad), w, min(h, y1 + pad)))


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith('.webp'): os.remove(os.path.join(OUT, f))
    readings = []
    for tag, day, path in BOOKS:
        doc = pymupdf.open(path)
        marks = []
        for lvl, title, page, dest in doc.get_toc(simple=False):
            if title == 'Contents': continue
            to = dest.get('to')
            marks.append((title, page - 1, 0 if to.x < SPLIT else 1, max(TOP, to.y)))
        # a position is (page, column, y); readings run from one mark to the next
        ends = [(m[1], m[2], m[3]) for m in marks[1:]] + [(len(doc) - 1, 1, BOT)]
        for i, (title, p0, c0, y0) in enumerate(marks):
            p1, c1, y1 = ends[i]
            rid = f'{tag}r{i + 1}'
            imgs = []
            p, c = p0, c0
            while (p, c) <= (p1, c1):
                top = y0 if (p, c) == (p0, c0) else TOP
                bot = y1 if (p, c) == (p1, c1) else BOT
                if bot - top > 8:
                    x0, x1 = COLS[c]
                    pix = doc[p].get_pixmap(matrix=pymupdf.Matrix(SCALE, SCALE),
                                            clip=pymupdf.Rect(x0, top, x1, bot), alpha=False)
                    img = trim(Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB'))
                    if img is not None:
                        name = f'{rid}-{len(imgs) + 1}.webp'
                        img.save(os.path.join(OUT, name), 'WEBP', quality=QUALITY, method=6)
                        imgs.append({'src': 'theory/' + name, 'w': img.width, 'h': img.height,
                                     'page': p + 1})
                p, c = (p, 1) if c == 0 else (p + 1, 0)
            readings.append({'id': rid, 't': title, 'day': day, 'img': imgs})
            print(f'{rid}  {day}  {title}: {len(imgs)} slices')
    json.dump(readings, open(os.path.join(HERE, 'theory.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    size = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
    print(f'{sum(len(r["img"]) for r in readings)} images, {size // 1024} KB')


if __name__ == '__main__':
    main()
