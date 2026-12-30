"""Write the GPT Image prompts (p_*.txt), style.txt and cue_plan.json for Week 5, Day 6. Run: python3 gen_prompts.py"""
import json
from pathlib import Path
D = Path(__file__).resolve().parent
STYLE = ("Style: loose watercolour with a fine ink line: every object is one even, clear watercolour wash with a thin, slightly uneven espresso brown fountain pen outline, seen straight from the front, with no cast shadow. "
         "Only these colours: powder blue, soft slate blue, warm stone grey, the espresso brown of the ink line, and one strong raspberry pink that is used only for the one thing the picture is about. "
         "The object lies alone on a plain, even, almost white background; the background has no paper texture, no vignette, no splashes, no stray drops and no pattern. "
         "Simple shapes, very few big objects, plenty of empty background, so each picture reads clearly at about 35 mm wide on a phone. No flowers, no ornament, no faces, no frame, no border. "
         "ABSOLUTELY NO text, letters, numerals, symbols or labels anywhere.")
HEAD = ("Use your built-in image generation tool to create ONE %s and save it exactly as %s (about %s). Use only your own new image for this file, never another "
        "file from any folder. Reply with only the saved path.\n")
GRID = ("Layout, to be cropped by machine: %s EQUAL square cells in an exact %s grid. Between the cells leave wide gutters of plain empty background (about 6 percent of "
        "the sheet width each) with NO lines, frames, borders, shadows or marks in them. Every cell has the same plain background. Draw each scene small enough that it "
        "sits wholly inside its own cell with a clear margin of about 10 percent of the cell on every side: nothing may touch a cell edge or cross into a gutter. "
        "Each scene shows its idea with objects, not words. Cells in reading order (left to right, top to bottom):\n")
CUES = [
 ("cues-1", [
  ("cumulative-function", "One smooth S-shaped curve that rises from a low flat start at the left to a high flat end at the right; the region below the curve from the left edge up to the middle is filled raspberry pink, the rest is powder blue."),
  ("climb", "One line that is flat and low at the left, then rises straight as a slope, then is flat and high at the right; only the sloping middle part is thick raspberry pink, the flat parts are slate blue."),
  ("interval-probability", "One smooth powder blue hill with a flat ground line; one wide upright strip in the middle right part of the hill is raspberry pink."),
  ("right-side", "One smooth hill with a flat ground line, cut by one upright line a little right of its top; the part to the right of the line is raspberry pink, the part to the left is powder blue."),
  ("slope-density", "One rising curve that is gentle at the left and steep at the right; at the steep place one short straight thick raspberry pink line touches the curve."),
  ("median", "Exactly eight equal balls in one row on a ground line, with one thin upright raspberry pink post exactly in the middle: four balls at its left and four balls at its right, all powder blue."),
  ("quantile", "One long horizontal bar divided by one upright raspberry pink post at about one quarter of its length; the short left part is raspberry pink, the long right part is powder blue."),
  ("uniform-distribution", "One wide flat rectangle on a ground line, everywhere the same height, filled raspberry pink; the ground line goes on to the left and to the right."),
  ("midpoint", "One long horizontal powder blue bar with one round raspberry pink dot exactly at its centre; two arrows of the same length go from the dot to the two ends."),
 ]),
 ("cues-2", [
  ("mean", "One horizontal beam balanced on one raspberry pink triangle; at the left of the triangle close to it stand three powder blue blocks, at the right far from it stands one powder blue block."),
  ("training-set", "One open powder blue box with exactly five raspberry pink balls inside; a small round machine wheel stands next to it and an arrow leads from the box to the wheel."),
  ("test-set", "Two boxes: the left one is open and holds grey balls; the right one is closed with a raspberry pink ribbon round it and lies apart."),
  ("overfitting", "Exactly six powder blue dots; one wild raspberry pink curve with strong ups and downs goes exactly through every dot."),
  ("underfitting", "Exactly six powder blue dots that lie on a clear arch, like a rainbow; one straight flat raspberry pink line that misses most of them."),
  ("bias", "One round target with three rings in powder blue; exactly five small raspberry pink dots lie very close together, clearly away from the centre in the upper right part."),
  ("variance", "One round target with three rings in powder blue; exactly five small raspberry pink dots are spread widely all round the centre in all directions."),
  ("noise", "One straight rising slate blue line; exactly six small raspberry pink dots lie scattered a little above and a little below it."),
  ("ridge-penalty", "One tall upright arrow in powder blue next to the same arrow made much shorter; one raspberry pink elastic spring pulls the short one down to the ground line."),
 ]),
 ("cues-3", [
  ("l1-norm", "Exactly four upright bars on one ground line, seen side by side: two are powder blue and of normal height, the other two are gone and only a flat raspberry pink mark on the ground line shows their place."),
  ("validation-set", "One long horizontal bar cut into three pieces that lie a little apart: a long powder blue piece, a short raspberry pink piece, and a short stone grey piece."),
  ("symbol", "One small blank raspberry pink luggage tag tied by a string to a powder blue umbrella."),
  ("implication", "One one-way street: two powder blue houses with one single thick raspberry pink arrow from the left house to the right house."),
  ("only-if", "One closed powder blue gate in a stone grey wall; one raspberry pink key hangs in front of the gate."),
  ("biconditional", "Two powder blue houses with exactly two raspberry pink arrows between them, one above the other: the upper arrow points to the right, the lower arrow points to the left."),
  ("otherwise", "One railway track that splits into two tracks at a switch; the upper branch is raspberry pink and leads to a small house, the lower branch is stone grey and ends at a buffer."),
  ("guard", "One open umbrella in raspberry pink; below it stands one small powder blue balance scale; outside the umbrella the ground is empty."),
  ("equivalent", "Exactly two tall strips side by side, each made of four square boxes, one under another; in both strips the first and the last box are raspberry pink and the two middle ones are stone grey."),
 ]),
 ("cues-4", [
  ("or-form", "One wall with exactly two open doors side by side, one powder blue and one raspberry pink; one path from below splits and leads to both doors."),
  ("always-true", "One tall strip of exactly four square boxes, one under another, and all four boxes are raspberry pink."),
  ("separating-row", "Exactly two tall strips side by side, each made of four square boxes, one under another, all powder blue, only the third box of the right strip is raspberry pink; a magnifying glass is held over this box."),
  ("place-value", "At the left exactly three tall upright sticks of the same height, at the right exactly four small cubes; the sticks are raspberry pink, the cubes are powder blue."),
  ("distinct-digits", "Exactly five simple flat shapes in one row, all different: one circle, one square, one triangle, one star, one crescent; the star is raspberry pink, the others are powder blue."),
  ("consecutive-numbers", "One staircase of exactly five equal steps in powder blue; two raspberry pink balls lie on two steps directly next to each other."),
  ("crossing-ten", "One row of exactly ten small cubes glued together into one long raspberry pink stick at the left; at the right, a little apart, one single powder blue cube."),
  ("odd-sum", "Exactly seven equal balls in two rows: exactly three balls in the upper row directly above the first three of the lower row, and exactly four balls in the lower row; the last ball, which has no partner above it, is raspberry pink, the others are powder blue."),
  ("last-digit", "One round wheel with exactly ten equal sectors; one of the sectors is raspberry pink, the others are powder blue; one small pointer stands at the top."),
 ]),
 ("cues-5", [
  ("square-gap", "One square board of exactly four by four equal tiles; the sixteen tiles: the three by three block at the lower left is powder blue, the top row and the right column together are raspberry pink."),
  ("neighbour-squares", "Exactly two square boards side by side on one ground line; the left one has exactly three by three tiles in powder blue, the right one has exactly four by four tiles in raspberry pink."),
  ("digit-bounds", "One long horizontal line with exactly two upright fence posts; the part of the line between the posts is thick and raspberry pink, the parts outside are thin and grey."),
  ("elimination", "Exactly four equal cards in one row; three of them are stone grey and lie face down, one is raspberry pink and stands up."),
 ]),
]
TEACH = {
 "teach-A": ("Top left: one smooth hill on a flat ground line, cut by one thin upright line into a left part and a right part with the same area; the left part is raspberry pink, the right part is powder blue; the hill has a long flat tail to the right.\n"
             "Top right: exactly two round targets with three rings side by side; on the left target exactly five small raspberry pink dots lie very close together but away from the centre; on the right target exactly five small raspberry pink dots are spread widely round the centre.\n"
             "Bottom left: above, two powder blue houses with one single raspberry pink arrow from the left one to the right one; below, clearly separate, two powder blue houses with two arrows between them, one to the right and one to the left, both raspberry pink.\n"
             "Bottom right: one stone grey wall across a road; at the left side of the wall stands one powder blue ball, at the right side one raspberry pink ball, both close to the wall.\n"),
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
w("cover", "wide hero illustration", "1536x1024, landscape", STYLE + "\nTheme: on both sides. One calm composition, read left to right with large empty areas, everything on one level line: a hill cut by an upright line into two halves of the same area; then a balance beam that is level; then two houses with one arrow in each direction between them; on the far right two balls close to the left and the right side of a low wall.\n")
w("web-phone", "portrait phone-screen web page design mock-up", "1024x1536, one tall phone screen filling the image, no device frame",
  "A compact mobile web reading page for an interactive study book with a watercolour and fine ink line identity. Very light blue-white page, white cards with a thin espresso brown ink line and a soft powder blue wash along the left edge, deep slate blue bands, espresso brown headings, raspberry pink only for progress and the main button, softly rounded corners. "
  "Show the composition only, with grey placeholder bars instead of readable text (no real words, letters or numerals): a slim top bar with a small square logo, three icons and a thin progress line; a slate blue title band with a soft wash edge; a section header row; "
  "a solid slate blue question card with a small white table and four white option rows; a small watercolour picture at the left of a paragraph; a check card with four option rows; a pale stone 'just look' card with three aligned coloured lines and a small picture; a code card; a main button; a bottom navigation bar with four icons.\n")
(D / "cue_plan.json").write_text(json.dumps([[n, [s for s, _ in c]] for n, c in CUES], indent=1))
