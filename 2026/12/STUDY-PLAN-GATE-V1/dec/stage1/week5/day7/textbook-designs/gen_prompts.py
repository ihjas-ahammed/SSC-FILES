"""Write the GPT Image prompts (p_*.txt), style.txt and cue_plan.json for Week 5, Day 7. Run: python3 gen_prompts.py"""
import json
from pathlib import Path
D = Path(__file__).resolve().parent
STYLE = ("Style: soft chalk pastel drawing: every object is one broad, even, velvety shape of pressed chalk with softly rubbed edges and a very fine grain, and with a thin dark petrol chalk contour, seen straight from the front, with no cast shadow. "
         "Only these colours: dark petrol, pale aqua, pale honey yellow, warm light grey, and one strong tangerine orange that is used only for the one thing the picture is about. "
         "The object lies alone on a plain, even, almost white background; the background has no paper texture, no vignette, no chalk dust, no smudges and no pattern. "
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
  ("superkey", "Exactly five aqua keys of different shapes in one row, hung on one straight bar; one large tangerine ring goes round the first two keys together."),
  ("candidate-key", "One single slim tangerine key alone in the middle; two aqua keys lie apart from it, one at each side, each much smaller."),
  ("primary-key", "Exactly three keys hang in one row on one bar: the middle one is tangerine and has a small honey yellow crown above it, the other two are aqua."),
  ("composite-key", "Exactly two half keys that fit together like two puzzle pieces, one aqua and one tangerine, with a small gap between them."),
  ("null-value", "Exactly four square boxes in one row; three of them hold one aqua ball each, the third box is empty and its outline is tangerine."),
  ("not-null", "One square box with one aqua ball inside; a thick tangerine lid closes the box from above."),
  ("unique-column", "One tall strip of exactly four boxes, one under another; each holds a different simple shape: one circle, one square, one triangle, one star; the star is tangerine, the others are aqua."),
  ("foreign-key", "One small aqua table grid at the left and one honey yellow table grid at the right; one thick tangerine arrow goes from a cell of the left grid to a cell of the right grid."),
  ("repeated-reference", "At the left exactly three aqua balls one under another; from each ball one arrow goes to the same single large tangerine ball at the right."),
 ]),
 ("cues-2", [
  ("refused-row", "One horizontal row of three small aqua boxes that stands before a closed tangerine barrier; behind the barrier is a stack of three such rows."),
  ("exponential-derivative", "Exactly two identical rising aqua curves side by side, each steeper to the right; one tangerine arrow goes from the first curve to the second one."),
  ("sign-factor", "One aqua coin and the same coin turned over in tangerine, with one curved arrow from the first coin to the second one."),
  ("hyperbolic-cosine", "One aqua hanging chain between two upright posts of the same height, a symmetric bowl shape; the lowest point is marked by one tangerine ball."),
  ("nth-derivative", "One staircase of exactly five equal aqua steps that goes down to the right; one tangerine ball lies on the lowest step."),
  ("derivative-cycle", "Exactly two aqua houses, and two tangerine curved arrows that make one closed loop from the first house to the second one and back."),
  ("even-function", "One symmetric aqua valley curve with one upright tangerine line exactly in its middle, like a mirror."),
  ("odd-function", "One smooth aqua S-shaped curve through one tangerine dot in the centre: the right half goes up, the left half goes down by the same amount."),
  ("power-series", "Exactly four building blocks in one row, each one smaller than the one before; the third one is tangerine, the others are aqua."),
 ]),
 ("cues-3", [
  ("factorial-undo", "One stack of exactly four aqua plates, and next to it one tangerine hand crane hook that lifts the top plate off."),
  ("rotation-matrix", "One aqua square and the same square turned by about thirty degrees round its centre, drawn over it as a tangerine outline; one curved arrow shows the turn."),
  ("turning-angle", "Two straight petrol arrows from one common point, one flat to the right and one rising; the wedge between them is filled tangerine."),
  ("angles-add", "One flat fan from one common point with exactly two wedges side by side, a aqua wedge and a tangerine wedge; together they make one larger wedge."),
  ("matrix-power", "Exactly four equal arrows from one common point like the hands of a clock, each turned a little further than the one before; the last one is tangerine, the others are aqua."),
  ("full-turn", "One round aqua clock face without marks, with one tangerine arrow that goes all the way round the rim and ends where it began."),
  ("turn-order", "One round pie with exactly six equal wedges, five of them aqua and one tangerine."),
  ("remainder", "Exactly three closed honey yellow egg boxes in one row, and at the right exactly two single tangerine balls that are left over."),
  ("identity-matrix", "One square board of exactly three by three tiles; the three tiles on the diagonal from the upper left to the lower right are tangerine, the other six are light grey."),
 ]),
 ("cues-4", [
  ("inverse-turn", "Two curved arrows round one common aqua disc: a aqua one goes clockwise at the top, a tangerine one of the same length goes the other way at the bottom."),
  ("transpose-turn", "One square board of exactly two by two tiles with a thin diagonal line from the upper left to the lower right; the tile at the upper right and the tile at the lower left are tangerine, and a small curved arrow with two heads joins them; the other two tiles are aqua."),
  ("recursion", "Exactly four open boxes, each one standing inside the next larger one; the smallest box in the middle is tangerine, the others are aqua."),
  ("base-case", "One staircase of exactly four aqua steps going down that ends on one solid flat tangerine floor block."),
  ("function-call", "One aqua telephone receiver at the left and one honey yellow machine box at the right; one tangerine arrow goes from the receiver to the box."),
  ("return-value", "One honey yellow machine box with one tangerine ball that comes out of its front along a short arrow to the left."),
  ("runtime-stack", "One stack of exactly five flat trays on a table, four aqua ones and the top one tangerine; a short arrow points down at the top tray."),
  ("stack-depth", "One stack of exactly four aqua trays, and next to it one upright tangerine arrow with two heads as high as the whole stack."),
  ("call-tree", "One tree diagram with round balls: one tangerine ball at the top, exactly two aqua balls below it, and exactly two smaller aqua balls below each of these; thin lines join them."),
 ]),
 ("cues-5", [
  ("leaf-call", "One tree branch that splits in two; at the end of each part is one leaf, both leaves are tangerine, the branch is petrol."),
  ("call-count", "One large aqua box that holds one single tangerine ball and exactly two smaller honey yellow boxes side by side."),
  ("repeated-call", "One tree diagram with exactly five round balls joined by thin lines; two of the balls, in different places, are tangerine and look exactly the same, the other three are aqua."),
  ("hyperbolic-pair", "Exactly two curves over one flat ground line: one aqua curve that rises to the right and one tangerine curve that is its mirror image and falls to the right; they cross in the middle."),
 ]),
]
TEACH = {
 "teach-A": ("Top left: three small aqua cards, one under another, at the left; from each card one arrow goes to a table at the right with three rows; two of the three arrows go to the same row, and this row is tangerine, the other rows are honey yellow.\n"
             "Top right: one closed loop of exactly two aqua round stations with two curved tangerine arrows, one from the first to the second and one back.\n"
             "Bottom left: one large aqua disc with exactly six equal arrows from its centre like the spokes of a wheel; one of them is tangerine; one curved arrow goes round outside the disc.\n"
             "Bottom right: one tree diagram with round balls joined by thin lines: one tangerine ball at the top, two aqua balls below it, four aqua balls below them.\n"),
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
w("cover", "wide hero illustration", "1536x1024, landscape", STYLE + "\nTheme: again and again. One calm composition, read left to right with large empty areas, everything on one level line: three aqua keys in a row of which one is tangerine; then a round disc with six spokes and an arrow round it; then two stations joined by a closed loop of two arrows; then a small tree diagram of round balls. No text.\n")
w("web-phone", "portrait phone-screen web page design mock-up", "1024x1536, one tall phone screen filling the image, no device frame",
  "A compact mobile web reading page for an interactive study book with a soft chalk pastel identity. Very light aqua-white page, white square-cornered cards with a thin petrol line and a soft chalk stroke of aqua along the top edge, dark petrol bands, petrol headings, tangerine orange only for progress and the main button. "
  "Show the composition only, with grey placeholder bars instead of readable text (no real words, letters or numerals): a slim top bar with a small square logo, three icons and a thin progress line; a petrol title band with a rubbed chalk edge; a section header row; "
  "a solid petrol question card with a small white table and four white option rows; a small chalk pastel picture at the left of a paragraph; a check card with four option rows; a pale honey yellow 'just look' card with three aligned coloured lines and a small picture; a code card; a main button; a bottom navigation bar with four icons.\n")
(D / "cue_plan.json").write_text(json.dumps([[n, [s for s, _ in c]] for n, c in CUES], indent=1))
