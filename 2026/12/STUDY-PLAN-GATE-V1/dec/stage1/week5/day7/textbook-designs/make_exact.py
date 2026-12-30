"""Draw cues-exact.png: the wheel with exactly six arrows (the image model drew eight). Run: python3 make_exact.py"""
from math import cos, pi, sin
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
AQUA, INK, ORANGE, PAPER = "#9DEBDD", "#1F5F66", "#F9761C", "#FDFDFD"


def arrow(x0, y0, x1, y1, col, w=9, head=34):
    d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    bx, by = x1 - ux * head, y1 - uy * head
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%d" stroke-linecap="round"/>' % (x0, y0, bx, by, col, w)
            + '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (x1, y1, bx - uy * 18, by + ux * 18, bx + uy * 18, by - ux * 18, col))


def main():
    c, r = 400, 235
    P = lambda a, q: (c + q * cos(a), c - q * sin(a))      # noqa: E731
    out = ['<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="%s" stroke-width="9"/>' % (c, c, r, AQUA, INK)]
    for k in range(6):
        out.append(arrow(c, c, *P(k * pi / 3, r - 26), ORANGE if k == 1 else INK))
    (x0, y0), (x1, y1) = P(0.08, 290), P(pi / 3, 290)      # one turn of 60 degrees, against the clock
    out.append('<path d="M%.1f,%.1f A290,290 0 0 0 %.1f,%.1f" fill="none" stroke="%s" stroke-width="13" stroke-linecap="round"/>' % (x0, y0, x1, y1, ORANGE))
    tx, ty = -sin(pi / 3), -cos(pi / 3)
    out.append(arrow(x1 - tx * 4, y1 - ty * 4, x1 + tx * 46, y1 + ty * 46, ORANGE, 13, 46))
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="1200" height="1200"><filter id="chalk" x="0" y="0" width="100%%" height="100%%" filterUnits="userSpaceOnUse">'
           '<feTurbulence type="fractalNoise" baseFrequency="0.25" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter>'
           '<rect width="800" height="800" fill="%s"/><g filter="url(#chalk)">%s</g></svg>' % (PAPER, "".join(out)))
    (HERE / "cues-exact.svg").write_text(svg)
    subprocess.run(["rsvg-convert", "-o", str(HERE / "cues-exact.png"), str(HERE / "cues-exact.svg")], check=True)


if __name__ == "__main__":
    main()
