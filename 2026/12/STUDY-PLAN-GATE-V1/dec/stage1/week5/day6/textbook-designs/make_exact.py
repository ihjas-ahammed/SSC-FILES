"""Draw cues-exact.png: the pictures whose geometry the image model got wrong, in the same washes and ink line.

A 2 by 2 sheet (make_assets.py takes the cells through REDRAWN and TEACH). Order: mean, teach-halves, empty, empty.
Run: python3 make_exact.py
"""
from math import exp
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
BLUE, STONE, INK, PINK, PAPER = "#BFE0FA", "#CFC6BD", "#3B2418", "#F2447A", "#FDFDFC"


def poly(pts, fill):
    return '<polygon points="%s" fill="%s" stroke="%s" stroke-width="6" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), fill, INK)


def rect(x, y, w, h, fill):
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill)


# every cell is 800 wide; the drawing keeps a margin of about 100
def mean():               # three blocks at 55, 120 and 185 left of the support, one block at 360 right of it: 55 + 120 + 185 = 360
    c, y = 330, 420
    assert 55 + 120 + 185 == 360
    blocks = "".join(rect(c + d - 29, y - 58, 58, 58, BLUE) for d in (-55, -120, -185, 360))
    return blocks + rect(c - 225, y, 630, 30, STONE) + poly([(c, y + 30), (c - 72, y + 150), (c + 72, y + 150)], PINK)


def halves():             # the hill x^2 e^(-x), cut at its median: both parts have the same area
    f = lambda x: x * x * exp(-x)                                      # noqa: E731
    big, n = 9.0, 9000
    ar = [f(big * i / n) for i in range(n + 1)]
    tot, s, m = sum(ar), 0.0, 0
    while s < tot / 2:
        s += ar[m]
        m += 1
    m = big * m / n
    X, Y = (lambda x: 90 + 620 * x / big), (lambda x: 560 - 620 * f(x))      # noqa: E731
    part = lambda a, b: [(X(a + (b - a) * i / 80), Y(a + (b - a) * i / 80)) for i in range(81)] + [(X(b), 560), (X(a), 560)]      # noqa: E731
    return poly(part(0, m), PINK) + poly(part(m, big), BLUE)


CELLS = [mean, halves]


def main():
    body = "".join('<g transform="translate(%d,%d)">%s</g>' % (i % 2 * 800, i // 2 * 800, f()) for i, f in enumerate(CELLS))
    # a small, slow wobble of the ink line, with every place as drawn
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1600" width="1600" height="1600"><filter id="ink" x="0" y="0" width="100%%" height="100%%" filterUnits="userSpaceOnUse">'
           '<feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="6" '
           'xChannelSelector="R" yChannelSelector="G"/></filter><rect width="1600" height="1600" fill="%s"/><g filter="url(#ink)">%s</g></svg>' % (PAPER, body))
    (HERE / "cues-exact.svg").write_text(svg)
    subprocess.run(["rsvg-convert", "-o", str(HERE / "cues-exact.png"), str(HERE / "cues-exact.svg")], check=True)


if __name__ == "__main__":
    main()
