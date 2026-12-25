"""Write the GPT Image prompts (p_*.txt), style.txt and cue_plan.json for Week 4, Day 5. Run: python3 gen_prompts.py"""
import json
from pathlib import Path
D = Path(__file__).resolve().parent
STYLE = ("Style: hand-painted tin-glazed ceramic, like blue-and-white tile painting: every object is painted with a few confident brush strokes of cobalt blue, a dark blue outline of even width and flat pale-blue washes inside, "
         "on a glossy, even, almost white glaze, seen straight from the front. Only these colours: dark cobalt, mid cobalt, pale sky-blue wash, white glaze, and one warm saffron orange that is used only for the one thing the picture is about. "
         "The object stands alone on the plain, even, almost white background; the background has no pattern, no crackle, no vignette and no shading. "
         "Simple geometric shapes, very few big objects, plenty of empty background, so each picture reads clearly at about 35 mm wide on a phone. No flowers, no ornament, no corner motifs, no frame, no border, no tile edges, no grout lines. "
         "ABSOLUTELY NO text, letters, numerals, symbols or labels anywhere.")
HEAD = ("Use your built-in image generation tool to create ONE %s and save it exactly as %s (about %s). Use only your own new image for this file, never another "
        "file from any folder. Reply with only the saved path.\n")
GRID = ("Layout, to be cropped by machine: %s EQUAL square cells in an exact %s grid. Between the cells leave wide gutters of plain empty background (about 6 percent of "
        "the sheet width each) with NO lines, frames, borders, shadows or marks in them. Every cell has the same plain background. Draw each scene small enough that it "
        "sits wholly inside its own cell with a clear margin of about 10 percent of the cell on every side: nothing may touch a cell edge or cross into a gutter. "
        "Each scene shows its idea with objects, not words. Cells in reading order (left to right, top to bottom):\n")
CUES = [
 ("cues-1", [
  ("aggregate-function", "A wide funnel; five round balls of different size fall in at the top, and exactly one saffron ball comes out at the bottom."),
  ("where-clause", "A flat sieve held level: three big balls stay on top of the sieve and are saffron; four small pale balls have fallen through and lie below it."),
  ("maximum", "Five upright bars of clearly different height on one level ground line, in mixed order; only the single tallest bar, the second from the right, is saffron and carries a small flag on top."),
  ("count-of-rows", "Four equal wide flat boxes stacked in one neat pile, and to the right one hand-held clicker counter whose round button is saffron."),
  ("subquery", "One big open box; inside it stands one smaller closed box, and the smaller box is saffron."),
  ("scalar-subquery", "A closed saffron box with one small opening at its right side; exactly one single round ball rolls out of the opening along a level line."),
  ("table-alias", "Two exactly identical small tables of three rows by three columns stand side by side; a blank saffron tag hangs on a string from the left table and a blank pale-blue tag hangs from the right table."),
  ("strict-comparison", "One horizontal saffron bar at a middle height; three upright pillars stand in front of it: the first ends clearly below the bar, the second ends exactly at the bar, the third rises clearly above the bar."),
  ("null-value", "Four equal square trays in one row; three hold one round ball each; the third tray is empty and has a saffron rim drawn as a dashed line."),
 ]),
 ("cues-2", [
  ("half-open-interval", "One straight level rod; at its left end an open hollow ring, at its right end a filled solid saffron disc of the same size."),
  ("missing-end", "A path rises evenly along a slope to the right and ends just before a small open hollow saffron ring in the air; there is a small clear gap between the end of the path and the ring."),
  ("absolute-maximum", "One smooth mountain line with two peaks of clearly different height; a saffron flag stands on the highest peak only."),
  ("tie", "One smooth mountain line with two peaks of exactly the same height, joined by one level dashed line at the top; a saffron flag stands on each of the two peaks."),
  ("critical-point", "One smooth hill; at its rounded top lies one short level saffron plank that touches the hill exactly at the top."),
  ("candidate-list", "One level tray with four round holes in a row; three holes hold a saffron ball each and the fourth hole at the far left is empty."),
  ("root", "One smooth wavy line that crosses one straight level ground line at exactly one place; the crossing place carries one saffron ball."),
  ("sign-change", "One straight level water line; one round ball floats clearly above it at the left, one round ball hangs clearly below it at the right, and one smooth saffron line joins the two balls and passes through the water line once."),
  ("monotone-piece", "One smooth curve with one hill and one valley; two thin upright dashed lines through the top of the hill and the bottom of the valley cut it into three pieces; the middle, falling piece is saffron."),
 ]),
 ("cues-3", [
  ("main-diagonal", "One square board of four by four equal square tiles; the four tiles from the upper left corner to the lower right corner are saffron, all other tiles are white."),
  ("upper-triangular-matrix", "One square board of four by four equal square tiles; the tiles on and above the line from the upper left corner to the lower right corner are blue, the six tiles below that line are empty white; one saffron staircase line separates the two parts."),
  ("pivot", "One upright door hinge seen from the front with a saffron pin through it; the flat door leaf turns around the pin."),
  ("multiplier", "Two rows of three square blocks; the upper row is copied by a saffron stretching frame into a longer lower row, so every block of the lower row is exactly twice as wide as the block above it."),
  ("elimination-step", "One square board of three by three equal tiles; one arrow goes from the first row down to the second row, and the first tile of the second row is an empty saffron outline."),
  ("back-substitution", "A staircase of four steps seen from the side; one saffron ball climbs from the lowest step at the right to the highest step at the left, shown by three small arcs, one for each step upwards."),
  ("operation-count", "One wooden abacus with three level wires; a row of beads on each wire; the beads that are pushed to the right side are saffron."),
  ("triangular-sum", "Round balls stacked in a triangle with one ball in the top row, two in the second, three in the third and four in the lowest row; the lowest row is saffron."),
  ("order-of-growth", "Two smooth curves that start at the same corner point: one rises slowly and stays low, the other bends upwards steeply and is saffron and leaves the first far below."),
 ]),
 ("cues-4", [
  ("key-comparison", "One balance scale with two pans: a small block on the left pan, a big block on the right pan, the right pan lower; the pointer in the middle is saffron."),
  ("swap", "One tall block and one short block side by side; two curved saffron arrows, one above and one below, show that they change places."),
  ("needless-comparison", "A short block at the left and a tall block at the right side by side, already in rising order; one saffron magnifying glass is held over the two; no arrows."),
  ("bubble-pass", "One straight row of five blocks of different height; one saffron frame stands around the first two blocks, and three pale frames show the places where the frame goes next, each one block further right."),
  ("shrinking-pass", "Four level strips one under another, all starting at the same left line: the first is the longest, each one below is one unit shorter; the last and shortest strip is saffron."),
  ("early-stop", "One row of five blocks that rise like stairs; at the right a round saffron stop paddle on a stick, blank, with nothing written on it."),
  ("insertion-by-swaps", "One row of five blocks: four blocks rise like stairs, the last block at the right is short and saffron and jumps to the left over two taller blocks in two small arcs, one arc for each block."),
  ("stopping-comparison", "A row of three blocks: a short saffron block leans at the right side of an even shorter block like at a wall and stops there; a tall block stands behind it at the right."),
  ("nearly-sorted", "One row of six blocks that rise like stairs from left to right, except that the last two have changed places; these last two blocks are saffron."),
 ]),
]
TEACH = {
 "teach-A": ("Top left: one big open box with a smaller saffron box inside; from the small box one single ball comes out and lands on top of one upright measuring post at the right.\n"
             "Top right: one level saffron bar at a middle height over a row of exactly six upright pillars on one ground line; exactly two pillars rise above the bar, one ends exactly at the bar, three end below it.\n"
             "Bottom left: one smooth curve over a level ground line: it starts at the left at an open hollow ring, climbs to a hill, falls to a valley and climbs to a filled disc at the right; the disc and the top of the hill have exactly the same height; the lowest point of the valley carries a saffron ball.\n"
             "Bottom right: one smooth curve that first rises, then falls, then rises again and crosses one level ground line at exactly three places; the three crossing places carry one saffron ball each.\n"),
 "teach-B": ("Top left: a square board of four by four tiles; the six tiles below the diagonal are already empty white and a small broom leans beside them at rest; the lowest right corner tile is saffron.\n"
             "Top right: four rows of round balls, all rows start at the same left line: the lowest row has one saffron ball, the row above it two balls, then three balls, and the top row has four balls.\n"
             "Bottom left: one row of exactly five blocks with heights that rise from left to right except the last two, which have changed places; four thin curved blue lines join each neighbouring pair of blocks from above, one line for each pair; the line that joins the last two blocks is saffron.\n"
             "Bottom right: one hand slides a saffron block from the right along a row of three rising blocks; the block has passed one taller block and now touches a shorter block where it stops.\n"),
}
(D / "style.txt").write_text(STYLE + "\n")
def w(name, kind, size, body):
    (D / f"p_{name}.txt").write_text(HEAD % (kind, D / f"{name}.png", size) + body)
for name, cells in CUES:
    w(name, "square 3x3 illustration contact sheet", "1536x1536", STYLE + "\n" + GRID % ("nine", "3 by 3") +
      "\n".join("%d. %s" % (i, t) for i, (_, t) in enumerate(cells, 1)) + "\n")
for name, body in TEACH.items():
    w(name, "square 2x2 teaching illustration sheet", "1536x1536", STYLE + "\n" + (GRID % ("four", "2 by 2")).replace("Cells in reading order (left to right, top to bottom):\n", "\n") + body)
w("cover", "wide hero illustration", "1536x1024, landscape", STYLE + "\nTheme: settle one part first, then count the rest. One calm composition, read left to right with large empty areas, everything on one level line: "
  "on the left one big open box with a small saffron box inside it; then a smooth curve with a hill and a valley that begins at an open hollow ring and ends at a filled saffron disc; then a square board of four by four tiles whose tiles below the diagonal are empty; "
  "on the far right one row of five blocks that rise like stairs except the last two, which are saffron and have changed places.\n")
PAGE = ("The page looks like a wall of large plain glazed tiles: each card is one white tile with a thin cobalt line a few pixels inside its edge and very slightly rounded corners (3 px); between the cards there is a narrow even pale-grey joint like grout. The head row of each card carries one small solid saffron quarter-circle in its left corner. "
        "Very pale blue-grey page, white cards, deep cobalt headings and bands, sky-blue fills, saffron only for progress and the main button. Show the composition only, with grey placeholder bars instead of readable text (no real words, letters or numerals): ")
w("web-phone", "portrait phone-screen web page design mock-up", "1024x1536, one tall phone screen filling the image, no device frame",
  "A compact mobile web reading page for an interactive study book with a blue-and-white glazed tile identity. " + PAGE +
  "a slim top bar with a small square logo, stopwatch, notes and calculator icons and a thin saffron progress line split into short segments; a deep cobalt title band; a collapsible section header row with a chevron; inside it a solid "
  "cobalt question card with a small table on a white tile and four white option rows; a small blue-and-white picture at the left of a definition paragraph; a check card holding a small table and four option rows; a pale sky-blue 'just look' card with "
  "three aligned lines in which some parts are cobalt, green and saffron, and a small picture beside them; a dark code card with coloured code lines; a saffron evaluate button; a bottom navigation bar with four icons. Tight padding, small type, airy, calm.\n")
(D / "cue_plan.json").write_text(json.dumps([[n, [s for s, _ in c]] for n, c in CUES], indent=1))

# sheet 1 came out covered with flower ornament and does not match the other three: the same nine cells, drawn plain
PLAIN = ("Very plain: flat pale-blue shapes with one even dark blue outline, like a simple technical icon; no pattern, no flowers, no leaves, no decoration on any object, no shine marks, no perspective, everything seen straight from the front. ")
w("cues-5", "square 3x3 illustration contact sheet", "1536x1536", STYLE + " " + PLAIN + "\n" + GRID % ("nine", "3 by 3") + "\n".join([
  "1. A wide plain funnel; five round pale-blue balls stand above its opening, and exactly one saffron ball is below its spout.",
  "2. One flat level sieve drawn as a thick dashed horizontal line; exactly three big saffron balls lie on top of the line; exactly four small pale-blue balls are below the line.",
  "3. Five plain upright bars of clearly different height side by side on one ground line; only the tallest bar, the fourth, is saffron and carries a small flag.",
  "4. A neat pile of exactly four equal wide flat boxes; at the right of the pile one tall thin saffron bracket that spans the height of the whole pile.",
  "5. One big square outline box; inside it one smaller solid saffron square, with clear space around it.",
  "6. One closed saffron square at the left; a short dark blue arrow goes from it to the right to exactly one single pale-blue ball.",
  "7. Exactly two identical small tables of three rows by three columns side by side; ONE saffron tag hangs under the left table and ONE pale-blue tag hangs under the right table; exactly two tags in total.",
  "8. One long thin horizontal saffron line; exactly three upright bars under and across it on one ground line: the first bar ends clearly below the line, the top of the second bar touches the line exactly, the third bar rises clearly above the line.",
  "9. Four equal square trays in one row, each seen straight from the front as a square outline; the first, second and fourth hold one pale-blue ball each; the third is empty and its outline is a saffron dashed line."]) + "\n")
# cells of the other sheets that showed the wrong thing
w("cues-6", "square 3x3 illustration contact sheet", "1536x1536", STYLE + " " + PLAIN + "\n" + GRID % ("nine", "3 by 3") + "\n".join([
  "1. One straight thick level dark blue line; exactly at its left tip sits an open hollow ring that is centred on the line; exactly at its right tip sits a solid saffron disc of the same size that is centred on the line; like a dumb-bell.",
  "2. One smooth dark blue curve that rises from the lower left to the upper right; exactly at the upper right tip of the curve sits one open hollow saffron ring that is centred on the tip of the curve.",
  "3. Two level bars, one above the other, both starting at the same left line and both divided by thin lines into three equal parts: the upper bar is short, the lower bar is saffron and exactly twice as long.",
  "4. A row of exactly five blocks on one ground line: the first four rise like stairs, the fifth at the right is short and saffron, lower than the third block; two small curved arrows above the row: the first goes from the fifth block to the left over the fourth block, the second goes on to the left over the third block.",
  "5. A row of exactly three blocks on one ground line, touching each other: at the left a short pale-blue block, in the middle a saffron block that is a little taller, at the right a tall pale-blue block; one short thick upright dark blue bar stands between the left block and the saffron block like a stop.",
  "6. One long thin horizontal saffron line; exactly six upright bars on one ground line: the first, third and sixth end clearly below the line, the top of the fourth touches the line exactly, the second and the fifth rise clearly above the line.",
  "7. A row of exactly four blocks on one ground line: short, middle height, saffron block, tall; the saffron block is lower than the tall block at its right and higher than the block at its left; one curved arrow goes from the right of the tall block over it to the saffron block.",
  "8. One big square outline box with a smaller solid saffron square inside it; a dark blue arrow goes from the saffron square out of the big box to the right and points at the top of one upright pale-blue bar that carries one saffron ball on its top.",
  "9. One square board of three by three tiles; the three tiles below the diagonal are empty white, the other six are pale blue; one saffron arrow climbs from the lowest right tile along the diagonal to the upper left tile."]) + "\n")
