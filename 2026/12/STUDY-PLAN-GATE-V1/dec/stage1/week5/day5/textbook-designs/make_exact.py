"""Draw cues-exact.png: the pictures whose geometry the image model got wrong, in the same linocut inks.

A 3 by 3 sheet like the others (make_assets.py takes the cells through REDRAWN and TEACH). Order: floor-function, tail,
piece-probability / orthonormal-system, orthogonal-complement, teach-shadow / group-by-clause, having-clause, empty.
Run: python3 make_exact.py
"""
from math import exp
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
PINE, SAGE, SAND, RED, PAPER = "#0B4F2A", "#93B47A", "#E3C592", "#B3261E", "#FDFDFC"


def poly(pts, fill):
    return '<polygon points="%s" fill="%s"/>' % (" ".join("%.1f,%.1f" % p for p in pts), fill)


def rect(x, y, w, h, fill):
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill)


def arrow(x0, y0, x1, y1, fill, w=20, head=52):
    dx, dy = x1 - x0, y1 - y0
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    px, py = -uy, ux
    bx, by = x1 - ux * head, y1 - uy * head
    k = head * 0.55
    return poly([(x0 + px * w / 2, y0 + py * w / 2), (bx + px * w / 2, by + py * w / 2), (bx + px * k, by + py * k), (x1, y1),
                 (bx - px * k, by - py * k), (bx - px * w / 2, by - py * w / 2), (x0 - px * w / 2, y0 - py * w / 2)], fill)


def line(x0, y0, x1, y1, col, w, dash=""):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-dasharray="%s"/>' % (x0, y0, x1, y1, col, w, dash)


def heap(cx, base, n, fill, s=58, g=8):
    """n tiles on a ground line: 1, 2 or 3 of them as a pile."""
    rows = {1: [1], 2: [2], 3: [2, 1]}[n]
    out = ""
    for r, k in enumerate(rows):
        x = cx - (k * s + (k - 1) * g) / 2
        out += "".join(rect(x + i * (s + g), base - (r + 1) * s - r * g, s, s, fill) for i in range(k))
    return out


# every cell is 800 wide; the drawing keeps a margin of about 110
def floor_function():     # a ball above the middle step; the arrow goes down to that step, not to the higher one
    steps = "".join(rect(110 + i * 195, 610 - i * 130, 190, 80 + i * 130, PINE) for i in range(3))
    return steps + '<circle cx="432" cy="205" r="42" fill="%s"/>' % RED + arrow(432, 268, 432, 470, RED, 18, 50)


def curve(f, x0, x1, n=60):
    return [(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]


def tail():               # the area below the curve: left of a in sage, from a on in red
    f = lambda x: 650 - 470 * exp(-(x - 120) / 210)      # noqa: E731
    a = 330
    out = poly(curve(f, 120, a) + [(a, 650), (120, 650)], SAGE) + poly(curve(f, a + 8, 690) + [(690, 650), (a + 8, 650)], RED)
    p = curve(f, 120, 690)
    return out + '<polyline points="%s" fill="none" stroke="%s" stroke-width="16"/>' % (" ".join("%.1f,%.1f" % q for q in p), PINE) + rect(110, 650, 590, 14, PINE)


def piece_probability():  # five bars on one ground line, each 0.68 of the one before; the second one is red
    out, h = "", 440.0
    for i in range(5):
        out += rect(120 + i * 114, 650 - h, 104, h, RED if i == 1 else SAGE)
        h *= 0.68
    return out + rect(110, 650, 590, 14, PINE)


def orthonormal_system(): # two arrows of the same length and a right angle
    return rect(230, 500, 70, 70, RED) + arrow(220, 590, 220, 170, PINE, 22, 62) + arrow(209, 580, 629, 580, PINE, 22, 62)


FLOOR = [(110, 640), (560, 640), (700, 490), (250, 490)]


def orthogonal_complement():   # a flat floor and one pole that stands upright on it
    return poly(FLOOR, SAGE) + rect(390, 170, 26, 400, RED) + poly([(416, 570), (470, 570), (470, 516), (456, 516), (456, 556), (416, 556)], PINE)


def shadow():             # the arrow and the dashed plumb line down to the tip of its shadow on the floor
    return (poly(FLOOR, SAGE) + arrow(235, 585, 560, 545, RED, 20, 56) + arrow(235, 575, 560, 190, PINE, 22, 62)
            + line(560, 210, 560, 530, PINE, 8, "26 16"))


def group_by():           # three, two and one tile
    return heap(215, 560, 3, RED) + heap(425, 560, 2, PINE) + heap(600, 560, 1, PINE) + rect(110, 568, 580, 14, SAND)


def having():             # heaps of one, three and two above the bar; only the heap of three goes on
    s = heap(190, 300, 1, PINE) + heap(400, 300, 3, RED) + heap(612, 300, 2, PINE)
    s += rect(110, 330, 215, 24, SAND) + rect(475, 330, 215, 24, SAND)
    return s + arrow(400, 330, 400, 480, RED, 16, 46) + heap(400, 650, 3, RED)


CELLS = [floor_function, tail, piece_probability, orthonormal_system, orthogonal_complement, shadow, group_by, having]


def main():
    body = "".join('<g transform="translate(%d,%d)">%s</g>' % (i % 3 * 800, i // 3 * 800, f()) for i, f in enumerate(CELLS))
    # a small, slow wobble of the edges: a hand-cut block, with every place and count as drawn
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2400 2400" width="2400" height="2400"><filter id="cut" x="0" y="0" width="100%%" height="100%%" filterUnits="userSpaceOnUse">'
           '<feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" '
           'xChannelSelector="R" yChannelSelector="G"/></filter><rect width="2400" height="2400" fill="%s"/><g filter="url(#cut)">%s</g></svg>' % (PAPER, body))
    (HERE / "cues-exact.svg").write_text(svg)
    subprocess.run(["rsvg-convert", "-o", str(HERE / "cues-exact.png"), str(HERE / "cues-exact.svg")], check=True)


if __name__ == "__main__":
    main()
