"""Write the GPT Image prompts (p_*.txt), style.txt and cue_plan.json for Week 5, Day 4. Run: python3 gen_prompts.py"""
import json
from pathlib import Path
D = Path(__file__).resolve().parent
STYLE = ("Style: hand-cut linocut print: every object is a flat, even field of matt printing ink with crisp, slightly angular knife-cut edges and at most a few short cut lines inside, seen straight from the front, with no shadow and no gradient. "
         "Only these ink colours: deep pine green, soft sage green, warm sand, and one brick red that is used only for the one thing the picture is about. "
         "The object lies alone on a plain, even, almost white background; the background has no texture, no vignette, no stray cut marks and no pattern. "
         "Simple geometric shapes, very few big objects, plenty of empty background, so each picture reads clearly at about 35 mm wide on a phone. No flowers, no ornament, no faces, no frame, no border. "
         "ABSOLUTELY NO text, letters, numerals, symbols or labels anywhere.")
HEAD = ("Use your built-in image generation tool to create ONE %s and save it exactly as %s (about %s). Use only your own new image for this file, never another "
        "file from any folder. Reply with only the saved path.\n")
GRID = ("Layout, to be cropped by machine: %s EQUAL square cells in an exact %s grid. Between the cells leave wide gutters of plain empty background (about 6 percent of "
        "the sheet width each) with NO lines, frames, borders, shadows or marks in them. Every cell has the same plain background. Draw each scene small enough that it "
        "sits wholly inside its own cell with a clear margin of about 10 percent of the cell on every side: nothing may touch a cell edge or cross into a gutter. "
        "Each scene shows its idea with objects, not words. Cells in reading order (left to right, top to bottom):\n")
CUES = [
 ("cues-1", [
  ("group-by-clause", "Exactly six equal tiles sorted into exactly three separate small heaps next to each other: a heap of three, a heap of two and one single tile; only the heap of three is brick red, the others are pine green."),
  ("grouped-table", "At the left one tall stack of exactly six thin flat bars; one arrow to the right; at the right one short stack of exactly three thin flat bars, these are brick red."),
  ("column-alias", "One plain pine green box with one blank brick red luggage tag tied to it by a string."),
  ("derived-table", "One small brick red table grid of two by three cells standing inside a large sage green open bracket-shaped tray."),
  ("visible-column", "One sage green wall with exactly one open window; through the window one brick red block is seen; beside the wall stands one pine green block outside."),
  ("join-back", "At the left one column of exactly six equal pine green tiles; at the right exactly three brick red tiles; thin lines lead from the first three left tiles to the first red tile, from the next two to the second one, and from the last one to the third one."),
  ("self-join-count", "One small set of exactly three pine green discs at the left and the same set of three discs at the right in sage; from the top left disc exactly three brick red lines go to all three discs at the right."),
  ("key-group", "Exactly six separate small round plates in two rows of three, each plate holds exactly one single tile; one of the tiles is brick red, the others are pine green."),
  ("having-clause", "One horizontal sieve; above it three heaps of blocks; below it one single brick red heap of three blocks has fallen through."),
 ]),
 ("cues-2", [
  ("null-skipping-count", "One row of exactly four equal round discs; the third disc is only an empty thin outline, the other three are brick red."),
  ("floor-function", "One staircase of exactly three wide steps seen from the side in pine green; one brick red ball floats above the middle step and a short vertical arrow points down from it to that step."),
  ("unit-piece", "One long horizontal bar cut into exactly five equal pieces that lie a little apart; the third piece is brick red, the others are sage green."),
  ("jump", "Two flat horizontal pine green bars; the right one lies clearly higher than the left one; one short vertical brick red arrow goes up at the place between them."),
  ("probability-density", "One smooth pine green hill curve filled below with sage green; one vertical strip under the curve is brick red."),
  ("rate", "Exactly two falling curves that start at the same height at the left; the first one falls slowly and is pine green, the second one falls steeply and is brick red."),
  ("tail", "One falling curve, high at the left and low at the right, the region below it filled; the left part of the region is sage green, the whole right part up to the end is brick red."),
  ("piece-probability", "One falling staircase of exactly five bars, each lower than the one before; the second bar is brick red, the others are sage green."),
  ("constant-ratio", "Exactly four squares in one row on one ground line, each exactly half as high as the one before; the second one is brick red."),
 ]),
 ("cues-3", [
  ("log-undo", "One long pine green arrow goes to the right; directly below it one brick red arrow of the same length goes back to the left."),
  ("outer-product", "One tall narrow upright sage bar at the left, one long flat horizontal sage bar at the top, and in the corner between them one big square board of exactly four by four brick red tiles."),
  ("coordinate", "One slanted pine green arrow over one long thin horizontal line; one thin dashed line goes straight down from the arrow tip to the line; the piece of the line below the arrow is a thick brick red bar."),
  ("orthonormal-system", "Exactly two arrows of the same length from one common point, one straight up and one straight to the right, with one small brick red square in the corner between them; the arrows are pine green."),
  ("projection-sum", "Exactly three thin flat square sheets, lying one above the other with small gaps, each in sage; below them one thick square brick red block of the same width."),
  ("kept-part", "One flat sage floor seen at a slant; one slanted pine green arrow rises above it; on the floor directly below lies its shadow, one thick brick red arrow."),
  ("lost-part", "One flat sage floor seen at a slant; one slanted pine green arrow rises above it; from the floor straight up to its tip goes one thick brick red vertical bar."),
  ("repeated-projection", "Exactly two flat sage floors side by side with one arrow between them from left to right; on each floor lies exactly the same brick red arrow, in the same place."),
  ("trace", "One square board of exactly four by four sand coloured tiles; only the four tiles on the diagonal from the upper left to the lower right are brick red."),
 ]),
 ("cues-4", [
  ("zero-eigenvalue", "At the left one upright pine green arrow; one short arrow to the right; at the right only one small brick red dot on a ground line."),
  ("orthogonal-complement", "One flat sage floor seen at a slant; one upright brick red pole stands on it at a right angle; one small square corner mark at its foot."),
  ("symmetric-matrix", "One square board cut along its diagonal from the upper left to the lower right by a thin gap; both halves are mirror images: in each half one tile at the mirrored place is brick red, all other tiles are sage."),
  ("array", "One long row of exactly six equal square boxes standing directly side by side without gaps; the fourth box is brick red, the others are pine green."),
  ("direct-access", "One long row of exactly six equal square boxes without gaps in sage; one single long brick red arrow from above points straight into the fourth box."),
  ("linked-list", "Exactly four separate square boxes at different heights; one short brick red arrow leads from each box to the next one."),
  ("pointer", "One square pine green box with a small round hole at its right side; one brick red arrow starts in the hole and points to a second box, which is only partly coloured in sage."),
  ("walk", "One row of exactly five separate boxes; one brick red path hops in small arcs from box to box over the first four gaps, one arc after another."),
  ("sorted-order", "Exactly five upright bars on one ground line, each clearly higher than the one before from left to right; the last and highest one is brick red."),
 ]),
 ("cues-5", [
  ("lost-half", "One long row of exactly eight equal boxes; the left four boxes are only thin empty outlines, the right four are brick red."),
  ("linear-search", "One row of exactly five equal boxes in sage; one brick red magnifying glass stands over the first box and one arrow points along the row to the right."),
  ("logarithm-count", "Exactly four horizontal bars, one under another, all starting at the same left edge; each bar is exactly half as long as the bar above it; the last and shortest one is brick red, the others are pine green."),
  ("walk-total", "One horizontal bar made of exactly four pieces laid end to end; each piece is exactly half as long as the piece before it; the first and longest piece is brick red, the others are pine green, sage and sand."),
 ]),
]
TEACH = {
 "teach-A": ("Top left: exactly three separate piles of flat tiles on one ground line, three tiles, two tiles and one tile high; above each pile hangs one small blank brick red tag.\n"
             "Top right: one falling curve; below it, side by side on one ground line, exactly five bars of the same width that get lower from left to right, each half as high as the one before; the first bar is brick red, the others are sage.\n"
             "Bottom left: one flat sage floor seen at a slant, one slanted pine green arrow above it, one thick brick red arrow on the floor directly below it, and one thin dashed vertical line from the tip of the green arrow down to the tip of the red one.\n"
             "Bottom right: above one row of exactly seven equal boxes standing side by side, with one long brick red arrow from above straight into the middle box; below, clearly separate, one row of exactly seven smaller boxes joined by short arrows, with a pine green path that hops along the first three.\n"),
}
(D / "style.txt").write_text(STYLE + "\n")
def w(name, kind, size, body):
    (D / f"p_{name}.txt").write_text(HEAD % (kind, D / f"{name}.png", size) + body)
for name, cells in CUES:
    k = ("nine", "3 by 3", "3x3") if len(cells) == 9 else ("four", "2 by 2", "2x2")
    w(name, "square %s illustration contact sheet" % k[2], "1536x1536", STYLE + "\n" + GRID % k[:2] +
      "\n".join("%d. %s" % (i, t) for i, (_, t) in enumerate(cells, 1)) + "\n")
for name, body in TEACH.items():
    w(name, "square 2x2 teaching illustration sheet", "1536x1536", STYLE + "\n" + (GRID % ("four", "2 by 2")).replace("Cells in reading order (left to right, top to bottom):\n", "\n") + body)
w("cover", "wide hero illustration", "1536x1024, landscape", STYLE + "\nTheme: cut it into pieces. One calm composition, read left to right with large empty areas, everything on one level line: "
  "three heaps of tiles, three, two and one; then a staircase of falling bars; then a slanted arrow with its red shadow on a flat floor; on the far right a row of eight boxes of which the left half is only an outline.\n")
w("web-phone", "portrait phone-screen web page design mock-up", "1024x1536, one tall phone screen filling the image, no device frame",
  "A compact mobile web reading page for an interactive study book with a linocut print identity. Very light sage-white page, white cards with a thin green line and a narrow cut-edge strip along the top, deep pine green headings and bands, brick red only for progress and the main button, square corners. "
  "Show the composition only, with grey placeholder bars instead of readable text (no real words, letters or numerals): a slim top bar with a small square logo, three icons and a thin progress line; a pine green title band; a section header row; "
  "a solid pine green question card with a small white table and four white option rows; a small linocut picture at the left of a paragraph; a check card with four option rows; a pale sand 'just look' card with three aligned coloured lines and a small picture; a code card; a main button; a bottom navigation bar with four icons.\n")
(D / "cue_plan.json").write_text(json.dumps([[n, [s for s, _ in c]] for n, c in CUES], indent=1))
