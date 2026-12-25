"""Write the GPT Image prompts (p_*.txt), style.txt and cue_plan.json for Week 5, Day 2. Run: python3 gen_prompts.py"""
import json
from pathlib import Path
D = Path(__file__).resolve().parent
STYLE = ("Style: wood inlay (marquetry): every object is cut from thin flat pieces of real wood veneer and laid flush, seen straight from the front, with crisp cut edges, a fine quiet wood grain inside each piece and no shadow. "
         "Only these materials: dark walnut, light maple, grey oak, and one turquoise-stained veneer that is used only for the one thing the picture is about. "
         "The object lies alone on a plain, even, almost white background; the background has no wood grain, no texture, no vignette and no pattern. "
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
  ("outer-row", "Exactly five equal long horizontal bars, one under another; the second bar is turquoise and is pulled out a little to the right."),
  ("outer-reference", "One turquoise horizontal bar at the top; one thin line leads from it down into a small empty square box."),
  ("correlated-subquery", "Exactly three horizontal bars one under another; to the right of each bar stands its own small square box; the three boxes are turquoise."),
  ("inner-count", "One wide shallow tray, seen from the front, completely empty; beside it one turquoise ring, also empty inside."),
  ("larger-count", "Exactly five upright bars of rising height on one ground line; the third bar is walnut, the two higher bars at the right are turquoise, the two lower ones are maple."),
  ("rank", "A winners' stand of exactly three joined blocks of different heights, the highest in the middle; the highest block is turquoise."),
  ("lower-half-test", "One level balance beam on one triangular support, tilted down to the left; exactly three turquoise cubes at the left end, exactly one maple cube at the right end."),
  ("exists-test", "One box seen from the front with its lid open a little; exactly one turquoise ball lies inside."),
  ("not-exists-test", "One open box seen from the front, completely empty; its empty inside is turquoise."),
 ]),
 ("cues-2", [
  ("group-size", "Exactly six shapes in two rows of three: three turquoise triangles, two walnut circles and one maple square."),
  ("zero-over-zero", "Two sloping ramps, one from the left and one from the right, run down to the same point on one ground line; the point is one turquoise dot."),
  ("slope-rule", "Two triangular ramps side by side on one ground line, one steep and one flat; only their sloping top edges are thick turquoise strips."),
  ("second-round", "One round track shaped as a spiral with exactly two turns, with one arrow head at its end; the inner turn is turquoise."),
  ("splitting-the-logarithm", "One long plank sawn into exactly two pieces that lie a little apart; one piece is turquoise; one hand saw stands above the gap."),
  ("small-model", "One big curved strip; one round lens with a handle lies over a small part of it, and inside the lens the strip looks straight and turquoise."),
  ("substitution", "One walnut board with one square hole; one turquoise square block beside it is about to be put into the hole, shown by one short arrow."),
  ("leading-term", "Exactly three cubes in one row on one ground line: one very big turquoise cube, one small maple cube, one tiny walnut cube."),
  ("power-comparison", "Two stacks of flat plates side by side on one ground line, both exactly four plates high; the top plate of each stack is turquoise."),
 ]),
 ("cues-3", [
  ("next-term", "Two equal large walnut squares, one at the left and one at the right, both crossed out by one thin diagonal strip; between them below lies one small turquoise square."),
  ("log-trick", "A high shelf at the left and a low bench at the right; one curved arrow goes from the shelf down to the bench; one heavy turquoise block stands on the bench."),
  ("length-preserving-matrix", "Exactly two sticks of the same length that start at one common point and point in different directions; one is walnut, the other is turquoise."),
  ("test-product", "Two square boards of two by two tiles that overlap at one corner; the tile in the overlap is turquoise."),
  ("orthogonal-matrix", "Exactly two sticks of equal length that meet at a right angle in the lower left corner; a small turquoise square marks the right angle."),
  ("rotation-matrix", "One round dial with one walnut hand pointing right and one turquoise hand pointing up; one curved arrow between them."),
  ("reflection-matrix", "One vertical thin line; at the left one walnut right-angled triangle, at the right its exact mirror picture in turquoise."),
  ("permutation-matrix", "Exactly three shapes in an upper row, circle, square, triangle, and the same three shapes in a lower row in another order, square, triangle, circle; the circle is turquoise in both rows."),
  ("inverse", "One square board of three by three tiles; the tiles on the diagonal from the upper left to the lower right are turquoise; one curved double arrow crosses the diagonal."),
 ]),
 ("cues-4", [
  ("full-rank", "Exactly five upright posts of equal height in one row on one ground line, none is lying; all five have a turquoise cap."),
  ("determinant", "Two squares of exactly the same size side by side; the left one is walnut with one small notch at its left edge; the right one is turquoise with the same notch at its right edge."),
  ("unit-size-eigenvalue", "One big thin ring; exactly four small turquoise balls lie exactly on the ring, at the top, bottom, left and right."),
  ("recursive-function", "Exactly four square frames, one inside another, each smaller than the one around it; the smallest one in the middle is a solid turquoise square."),
  ("stopping-case", "Exactly four steps that go down from left to right and end at one solid turquoise block on the ground."),
  ("call-chain", "One chain of exactly five links from left to right, each link a little smaller than the one before; the last link is turquoise."),
  ("waiting-work", "One simple person figure without a face stands on a step and holds one turquoise cube in both hands."),
  ("halving-call", "Exactly four horizontal bars one under another, starting at the same left edge; each is half as long as the one above; the shortest is turquoise."),
  ("trace-table", "One board with exactly five equal rows and two columns of tiles; the right tile of the lowest row is turquoise, and one arrow at the right side points upwards."),
 ]),
 ("cues-5", [
  ("call-stack", "One stack of exactly five flat trays seen from the front; the top tray is turquoise."),
  ("closed-form", "At the left a long stair of many steps going up to a platform; at the right a lift cabin on one vertical rope beside the same platform; the cabin is turquoise."),
  ("call-tree", "One tree diagram of balls and sticks: one ball at the top, two balls below it, four balls below these; the top ball is turquoise."),
  ("whole-number-division", "Two bowls side by side seen from the front, each with exactly three walnut balls inside; one single turquoise ball lies alone between them on the ground."),
 ]),
]
TEACH = {
 "teach-A": ("Top left: exactly five upright bars of rising height on one ground line; the third bar is turquoise; one arrow goes from it to the right to the two higher bars, one arrow goes from it to the left to the two lower bars.\n"
             "Top right: one level ground line; one walnut arrow goes up from it, one shorter maple arrow goes down from the tip of the walnut arrow; the distance that is left between the ground line and the end is one short turquoise bar.\n"
             "Bottom left: one ring; exactly three sticks of the same length start at its centre and end exactly on the ring in three different directions; one stick is turquoise.\n"
             "Bottom right: a stair that goes down from the left in four steps to one solid turquoise block at the lowest point and goes up again to the right in four steps; on each step at the right lies one small cube.\n"),
}
(D / "style.txt").write_text(STYLE + "\n")
def w(name, kind, size, body):
    (D / f"p_{name}.txt").write_text(HEAD % (kind, D / f"{name}.png", size) + body)
for name, cells in CUES:
    n, words, g = (3, "nine", "3 by 3") if len(cells) == 9 else (2, "four", "2 by 2")
    w(name, f"square {n}x{n} illustration contact sheet", "1536x1536", STYLE + "\n" + GRID % (words, g) +
      "\n".join("%d. %s" % (i, t) for i, (_, t) in enumerate(cells, 1)) + "\n")
for name, body in TEACH.items():
    w(name, "square 2x2 teaching illustration sheet", "1536x1536", STYLE + "\n" + (GRID % ("four", "2 by 2")).replace("Cells in reading order (left to right, top to bottom):\n", "\n") + body)
w("cover", "wide hero illustration", "1536x1024, landscape", STYLE + "\nTheme: take one step, and see what stays. One calm composition, read left to right with large empty areas, everything on one level line: "
  "five upright bars of rising height with the middle one turquoise; then a round lens over a curved strip; then a ring with two sticks of equal length at a right angle; on the far right a stair that goes down to one solid turquoise block.\n")
w("web-phone", "portrait phone-screen web page design mock-up", "1024x1536, one tall phone screen filling the image, no device frame",
  "A compact mobile web reading page for an interactive study book with a wood inlay identity. Very light warm grey page, white cards with a thin grey-brown line, dark walnut headings and bands, turquoise only for progress and the main button, square corners. "
  "Show the composition only, with grey placeholder bars instead of readable text (no real words, letters or numerals): a slim top bar with a small square logo, three icons and a thin progress line; a walnut title band; a section header row; "
  "a solid walnut question card with a small white table and four white option rows; a small inlay picture at the left of a paragraph; a check card with four option rows; a pale maple 'just look' card with three aligned coloured lines and a small picture; a code card; a main button; a bottom navigation bar with four icons.\n")
(D / "cue_plan.json").write_text(json.dumps([[n, [s for s, _ in c]] for n, c in CUES], indent=1))
