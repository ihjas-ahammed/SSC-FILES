"""Write the GPT Image prompts (p_*.txt), style.txt and cue_plan.json for Week 5, Day 3. Run: python3 gen_prompts.py"""
import json
from pathlib import Path
D = Path(__file__).resolve().parent
STYLE = ("Style: cloisonne enamel: every object is a flat, smooth, glossy field of coloured enamel enclosed by one thin even line of pale gold wire, seen straight from the front, with crisp simple outlines and no shadow. "
         "Only these enamel colours: deep plum, dusty rose, pearl grey, and one warm saffron orange that is used only for the one thing the picture is about. "
         "The object lies alone on a plain, even, almost white background; the background has no texture, no vignette and no pattern. "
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
  ("mean", "One level horizontal beam on one saffron triangular support; exactly three plum round weights lie on the beam, two close together near the left end and one at the right."),
  ("deviation", "One horizontal rod with one short vertical plum mark in the middle; one rose dot on the rod at the right; the piece of the rod between the mark and the dot is saffron."),
  ("sum-of-squares", "Exactly three solid squares of clearly different sizes in one row on one ground line, all three saffron."),
  ("square-shortcut", "Two points, one at the left and one at the right; one long plum path with many bends joins them, and one straight saffron path joins them."),
  ("ordered-pair", "Exactly two plum pegs side by side; one curved saffron arrow goes from the left one to the right one above, one curved rose arrow goes back below."),
  ("double-sum", "One square board of exactly three by three equal tiles; the three tiles on the diagonal from the upper left to the lower right are grey, the other six are saffron."),
  ("pair-rule", "At the left exactly four dots, every two of them joined by a thin line; one arrow to the right; at the right one single solid saffron square."),
  ("variance", "One big square cut into exactly four equal vertical strips that lie a little apart; one strip is saffron, the others are rose."),
  ("sample-variance", "Exactly five upright pegs in one row; the first four are saffron, the last one stands apart and is only an empty outline."),
 ]),
 ("cues-2", [
  ("half-sum", "One square board of exactly four by four equal tiles; only the six tiles above the diagonal from the upper left to the lower right are saffron, all others are pearl grey."),
  ("standard-deviation", "One solid rose square; its lower side is a thick saffron bar."),
  ("weight-vector", "One board with exactly two round knobs side by side, each with one pointer; the pointer of the left knob points up, the pointer of the right knob points far to the right; the right pointer is saffron."),
  ("prediction", "Two slanted streams from the upper left and the upper right run into one cup below; the cup is saffron."),
  ("absolute-error", "One round target at the right and one arrow that has stopped before it at the left; the gap between the arrow tip and the target is one saffron bar."),
  ("mean-absolute-error", "Exactly three upright rose bars of different height on one ground line; one level saffron line crosses all three at a middle height."),
  ("squared-error", "One very small square and one very big square side by side on one ground line; the big one is saffron."),
  ("regularizer", "One balance with two pans, seen from the front; on the left pan lies one rose cube, on the right pan lies one saffron bag."),
  ("squared-length", "One slanted plum rod; on it stands one solid saffron square that has exactly this rod as one side."),
 ]),
 ("cues-3", [
  ("penalty-weight", "One long horizontal rail with one saffron slider handle on it, a little left of the middle."),
  ("regularized-loss", "One tower of exactly two blocks: a tall plum block below, a short saffron block on top."),
  ("shrinking", "Exactly three horizontal arrows one under another, starting at the same left edge; each is clearly shorter than the one above; the shortest is saffron."),
  ("ridge-formula", "One horizontal thin line; above it one plum block; below it exactly two blocks side by side, one rose and one saffron."),
  ("pull", "One small post in the middle; one spring stretched from the post to the right to one saffron ball."),
  ("world", "Exactly four small trays in two rows of two, each with exactly two round lamps; first tray both lamps saffron, second tray only the left lamp saffron, third tray only the right lamp saffron, fourth tray no lamp saffron; dark lamps are plum."),
  ("implication", "Exactly four parallel horizontal roads one under another; only the second road is blocked by one saffron barrier."),
  ("true-worlds", "One square of exactly two by two big tiles; three tiles are saffron, the lower right one is plum."),
  ("entailment", "One small solid saffron circle lies wholly inside one large rose circle, not in its middle but a little to the left."),
 ]),
 ("cues-4", [
  ("counterexample", "One horizontal chain of exactly five equal links; the fourth link is saffron and broken open."),
  ("knowledge-base", "One open box with exactly three upright blank cards in it, seen from the front; the middle card is saffron."),
  ("valid-sentence", "Exactly four round lamps in one row, all four saffron."),
  ("contradiction", "Exactly four round lamps in one row, all four dark plum; one thin saffron ring lies around the whole row."),
  ("contrapositive", "One right-angled triangle in plum at the left; at the right the same triangle turned by half a turn, in saffron; two short arrows between them, one in each direction."),
  ("indirect-proof", "One box seen from the front, filled to the top with plum cubes; one saffron cube sits on top so that the lid cannot close and stands open at a slant."),
  ("empty-premise", "One small circle that is only an empty saffron outline lies wholly inside one large solid rose circle."),
  ("base", "One single big saffron cube standing on one flat grey stone plate."),
  ("exponent", "Exactly five equal rose cubes in one row on one ground line; above the right end of the row floats one small saffron round disc."),
 ]),
 ("cues-5", [
  ("product-rule", "One row of exactly three plum cubes at the left and one row of exactly two saffron cubes at the right on the same line, pushed together by two short arrows from outside."),
  ("power-rule", "Exactly three equal rows, one under another, of exactly two cubes each; the first row is saffron, the other two are plum."),
  ("quotient-rule", "One row of exactly five cubes on one line; the last two are only thin empty outlines, the first three are saffron."),
  ("negative-exponent", "One long horizontal bar; above it nothing but one small grey disc; below it one saffron cube."),
  ("common-base", "Exactly three towers of different height, two, three and five cubes high, all built of the same small cube; the lowest cube of each tower is saffron."),
  ("equal-exponents", "One level balance beam with two pans; on each pan stands one tower of exactly three cubes; the top cube of each tower is saffron."),
  ("fractional-exponent", "One solid rose square; beside it at the right one upright saffron rod of exactly the same height."),
  ("block", "One big closed saffron box with a window in its front; behind the window lie three small plum shapes: a circle, a square and a triangle."),
  ("common-exponent", "Two rows of exactly four cubes each, one under the other; the cubes of the upper row are clearly larger and saffron, those of the lower row are smaller and plum."),
 ]),
]
TEACH = {
 "teach-A": ("Top left: at the left exactly five dots on an invisible ring, every two of them joined by a thin plum line; at the right the same five dots joined only to one saffron dot in their centre.\n"
             "Top right: exactly two towers side by side on one ground line; both have the same tall plum lower block; the upper block of the left tower is large and rose, the upper block of the right tower is small and saffron.\n"
             "Bottom left: one square board of exactly four by four pearl grey tiles; a group of two by two tiles is saffron; it lies inside a larger group of three by three tiles that is rose.\n"
             "Bottom right: one closed saffron box at the left, one long curved arrow over the top to the right, and there the same closed saffron box standing on a plum pedestal.\n"),
}
(D / "style.txt").write_text(STYLE + "\n")
def w(name, kind, size, body):
    (D / f"p_{name}.txt").write_text(HEAD % (kind, D / f"{name}.png", size) + body)
for name, cells in CUES:
    w(name, "square 3x3 illustration contact sheet", "1536x1536", STYLE + "\n" + GRID % ("nine", "3 by 3") +
      "\n".join("%d. %s" % (i, t) for i, (_, t) in enumerate(cells, 1)) + "\n")
# two cells of cues-1 and cues-2 that came out wrong, drawn again on a sheet of their own (see REDRAWN in make_assets.py)
w("cues-fix", "square 2x2 illustration contact sheet", "1536x1536", STYLE + "\n" + GRID % ("four", "2 by 2") +
  "1. One perfectly level horizontal rose beam on one saffron triangular support; the support stands clearly LEFT of the middle of the beam, at one third of its length; two plum round weights lie side by side at the left end, one single plum round weight of the same size lies at the far right end.\n"
  "2. One solid saffron square standing on its lower side; its lower side is one thick plum rod of exactly the same length as the square is wide.\n"
  "3. One perfectly level horizontal rose beam on one saffron triangular support in its exact middle; one plum round weight of the same size at each end.\n"
  "4. One solid saffron square, tilted by about 20 degrees; one of its four sides, the lower one, is one thick plum rod of exactly the same length, tilted in the same way.\n")
for name, body in TEACH.items():
    w(name, "square 2x2 teaching illustration sheet", "1536x1536", STYLE + "\n" + (GRID % ("four", "2 by 2")).replace("Cells in reading order (left to right, top to bottom):\n", "\n") + body)
w("cover", "wide hero illustration", "1536x1024, landscape", STYLE + "\nTheme: write it another way, and it becomes easy. One calm composition, read left to right with large empty areas, everything on one level line: "
  "four dots with every two joined by thin lines; then a tower of a tall plum block with a small saffron block on top; then a small saffron circle inside a large rose circle; on the far right three towers built of the same small cube, two, three and five cubes high.\n")
w("web-phone", "portrait phone-screen web page design mock-up", "1024x1536, one tall phone screen filling the image, no device frame",
  "A compact mobile web reading page for an interactive study book with a cloisonne enamel identity. Very light pearl page, white cards with a thin pale gold line, deep plum headings and bands, saffron only for progress and the main button, square corners. "
  "Show the composition only, with grey placeholder bars instead of readable text (no real words, letters or numerals): a slim top bar with a small square logo, three icons and a thin progress line; a plum title band; a section header row; "
  "a solid plum question card with a small white table and four white option rows; a small enamel picture at the left of a paragraph; a check card with four option rows; a pale rose 'just look' card with three aligned coloured lines and a small picture; a code card; a main button; a bottom navigation bar with four icons.\n")
(D / "cue_plan.json").write_text(json.dumps([[n, [s for s, _ in c]] for n, c in CUES], indent=1))
