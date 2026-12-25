"""Write the GPT Image prompts (p_*.txt), style.txt and cue_plan.json for Week 4, Day 4. Run: python3 gen_prompts.py"""
import json
from pathlib import Path
D = Path(__file__).resolve().parent
STYLE = ("Style: hand-made felt applique: every object is cut from a few big flat pieces of thick wool felt, laid on a felt ground and held by one neat line of running stitches just inside each edge, "
         "seen straight from the front in soft even daylight, with only a very thin soft shadow under each piece. Only these felt colours: deep bottle teal, pale sea-glass blue, warm straw yellow, soft stone grey, and one strong raspberry red "
         "that is used only for the one thing the picture is about. The object stands alone on a plain, even, very pale cream background; the background is smooth and has no stitches and no weave. "
         "Simple geometric shapes, very few big objects, plenty of empty background, so each picture reads clearly at about 35 mm wide on a phone. No buttons, no flowers, no ornament, no frame, no border, no needle, no thread spool. "
         "ABSOLUTELY NO text, letters, numerals, symbols or labels anywhere.")
HEAD = ("Use your built-in image generation tool to create ONE %s and save it exactly as %s (about %s). Use only your own new image for this file, never another "
        "file from any folder. Reply with only the saved path.\n")
GRID = ("Layout, to be cropped by machine: %s EQUAL square cells in an exact %s grid. Between the cells leave wide gutters of plain empty background (about 6 percent of "
        "the sheet width each) with NO lines, frames, borders, shadows or marks in them. Every cell has the same plain background. Draw each scene small enough that it "
        "sits wholly inside its own cell with a clear margin of about 10 percent of the cell on every side: nothing may touch a cell edge or cross into a gutter. "
        "Each scene shows its idea with objects, not words. Cells in reading order (left to right, top to bottom):\n")
CUES = [
 ("cues-1", [
  ("sorted-array", "One straight row of seven upright bars on one level ground line, side by side; each bar is a little taller than the one on its left, so the tops make even stairs that rise to the right. The last, tallest bar is raspberry."),
  ("linear-search", "One straight row of seven equal square tiles. A small raspberry arrow hops in little arcs from the first tile to the second, to the third, to the fourth: one arc for each step, always one tile further."),
  ("middle-element", "One straight row of exactly seven equal square tiles; only the fourth tile, exactly in the middle with three tiles on each side, is raspberry and is lifted a little above the row."),
  ("three-way-comparison", "One signpost with three arms at a fork: one arm points left, one arm points right, and one raspberry arm points straight up."),
  ("binary-search", "Three rows of tiles one under another, all centred on nothing but lined up at the right side: the top row has seven tiles, the row under it only the right three of them, the lowest row only one single raspberry tile."),
  ("search-range", "One straight row of nine equal square tiles between two upright bracket posts: the posts stand around the four tiles at the right, which are raspberry; the five tiles outside the posts are pale stone grey."),
  ("recursive-call", "Four open boxes of the same shape, one inside the other, each clearly smaller than the one around it; the smallest box in the centre is raspberry."),
  ("base-case", "A staircase of four steps that goes down to the right and ends at one flat empty raspberry tray on the floor. The tray is empty."),
  ("worst-case", "A tree of paths that starts at one point at the top and forks downwards; the paths end at different depths; the single longest path, from the top to the lowest end, is raspberry."),
 ]),
 ("cues-2", [
  ("non-negative-solution", "Three open bowls side by side: the first holds four round balls, the second is completely empty and is raspberry, the third holds two round balls."),
  ("positive-solution", "Three open bowls side by side, and every bowl holds at least one round ball: three balls, one ball, two balls. All balls are raspberry."),
  ("ordered-solution", "Two pairs of bowls, one pair above the other. Upper pair: the left bowl holds one ball, the right bowl holds three balls. Lower pair: the left bowl holds three balls, the right bowl holds one ball. Between the two pairs a raspberry bar with a slanted stroke that says they are not the same."),
  ("combination", "One straight row of five round discs; exactly two of them, the second and the fifth, are raspberry and are lifted out above the row."),
  ("stars-and-bars", "One straight row of seven round balls with exactly two upright raspberry sticks standing between them: two balls, a stick, four balls, a stick, one ball."),
  ("empty-box", "One straight row: two round balls, then two upright raspberry sticks standing side by side directly next to each other with nothing between them, then three round balls."),
  ("give-one-first", "Four open bowls side by side; exactly one raspberry ball lies in each bowl. Above the bowls hangs one round heap of many straw-yellow balls that are not given out yet."),
  ("gap", "One straight row of exactly five round balls with clear equal spaces between them; in exactly two of the four spaces stands one upright raspberry stick."),
  ("slack-variable", "Three open bowls side by side that hold a few straw-yellow balls each, and at the right, a little apart, one extra raspberry bowl that catches the balls that are left over."),
 ]),
 ("cues-3", [
  ("game-tree", "A tree drawn from the top down: one round node at the top, two round nodes under it, and under each of these two square tiles, joined by straight strips; the top node is raspberry."),
  ("max-node", "One round node at the top with three square tiles of different height hanging under it on strips; a raspberry arrow goes from the biggest tile up to the node."),
  ("min-node", "One round node at the top with three square tiles of clearly different size hanging under it on strips; a raspberry arrow goes from the smallest tile up to the node."),
  ("utility", "A path of three strips that goes down from a round node to one single square raspberry tile at the very end, with a small flag on that tile."),
  ("minimax-value", "A tree of round nodes over four square tiles; a raspberry line runs from one of the bottom tiles through the middle node up to the top node."),
  ("alpha", "One upright wall scale with one raspberry marker shelf fixed at a middle height; a strong stand holds the shelf from below, so it cannot go down."),
  ("beta", "One upright wall scale with one raspberry marker shelf fixed at a middle height; two strings hold the shelf from above like a ceiling, so nothing can go over it."),
  ("pruning", "A small tree with two branches; the right branch is cut through by a pair of open raspberry scissors, and the cut-off part hangs loose below."),
  ("subtree", "A round node with two strips going down: at the left one square tile, at the right one big closed raspberry triangle that hides everything inside it."),
 ]),
 ("cues-4", [
  ("linear-model", "Two thin crossing axis strips that meet in the centre, and one straight raspberry strip that rises from the lower left to the upper right and passes exactly through the crossing point."),
  ("prediction", "One straight slanted strip that rises to the right above a level ground line; from one point on the ground a thin dotted strip goes straight up and meets the slanted strip at one raspberry ball that lies exactly on it."),
  ("residual", "One straight slanted strip; one round teal ball floats clearly above it; a short upright raspberry stick joins the ball straight down to the strip."),
  ("squared-error", "One short upright raspberry stick, and beside it a full square whose side is exactly as long as the stick; the square is pale raspberry."),
  ("sum-of-squares", "Three squares of clearly different size stand side by side on one level ground line, touching each other; one raspberry band runs under all three and joins them."),
  ("least-squares-slope", "A wide smooth U-shaped bowl curve seen exactly from the side; one raspberry ball rests at its single lowest point."),
  ("normal-equation", "A balance beam that is exactly level on one pointed support; two teal weights at the left and one raspberry weight at the right; the beam is in balance."),
  ("intercept", "Two thin crossing axis strips; one straight teal strip rises to the right and crosses the upright axis well above the crossing point; the piece of the upright axis between the two crossing places is raspberry."),
  ("mean", "Three upright bars of different height on one ground line, and one level raspberry strip that crosses all three at one middle height."),
 ]),
]
TEACH = {
 "teach-A": ("Top left: a thick closed book opened exactly in the middle; its left half is pale stone grey and slides away to the left, its right half stays and is teal; a raspberry bookmark stands in the middle of the half that stays.\n"
             "Top right: one straight row of exactly seven square tiles whose heights rise from left to right; the fourth tile is raspberry; a big straw-yellow arrow under the row points to the three tiles at the right; the three tiles at the left are pale stone grey.\n"
             "Bottom left: exactly four open teal bowls in a row; one hand-sized raspberry ball drops into each bowl, one ball for each bowl; at the right stands one jar full of straw-yellow balls.\n"
             "Bottom right: one straight row of round straw-yellow balls that is divided into four groups by exactly three upright raspberry sticks: three balls, one ball, four balls, two balls.\n"),
 "teach-B": ("Top left: two simple toy robots pull one level bar: the teal robot stands above the bar and pulls it up, the straw-yellow robot stands below the bar and pulls it down; the bar is raspberry.\n"
             "Top right: a tree with two big branches from one top node; the left branch is whole and teal; at the right branch a closed raspberry gate stands across the strip, and all the pieces behind the gate are pale stone grey.\n"
             "Bottom left: two thin crossing axis strips and one straight teal strip through the crossing point; exactly three round straw-yellow balls lie near the strip but not on it; from each ball one short upright raspberry stick goes straight to the strip.\n"
             "Bottom right: one straight strip that can turn like a seesaw around one pin at its left end; three pale copies of the strip show it at three angles; the middle one is raspberry; three round straw-yellow balls lie near the middle one.\n"),
}
(D / "style.txt").write_text(STYLE + "\n")
def w(name, kind, size, body):
    (D / f"p_{name}.txt").write_text(HEAD % (kind, D / f"{name}.png", size) + body)
for name, cells in CUES:
    w(name, "square 3x3 illustration contact sheet", "1536x1536", STYLE + "\n" + GRID % ("nine", "3 by 3") +
      "\n".join("%d. %s" % (i, t) for i, (_, t) in enumerate(cells, 1)) + "\n")
for name, body in TEACH.items():
    w(name, "square 2x2 teaching illustration sheet", "1536x1536", STYLE + "\n" + (GRID % ("four", "2 by 2")).replace("Cells in reading order (left to right, top to bottom):\n", "\n") + body)
w("cover", "wide hero illustration", "1536x1024, landscape", STYLE + "\nTheme: make the problem smaller first. One calm composition, read left to right with large empty areas, everything on one level line: "
  "on the left a long row of square tiles of which only the last few are still in colour and one is raspberry; then four small bowls with one raspberry ball in each; then a small tree of round nodes whose right branch is cut off by raspberry scissors; "
  "on the far right one slanted straight strip with three round balls close to it and a short raspberry stick from each ball to the strip.\n")
PAGE = ("Every panel has SQUARE corners (no rounding anywhere). The panels look like felt patches sewn onto a page: every card has a thin solid edge and, a few pixels inside it, one line of short even running stitches (a dashed line) all the way round; the head row of each card carries one small square raspberry patch with a cross-stitch at the left. "
        "Pale cream page, white cards, deep bottle-teal headings and bands, sea-glass blue and straw-yellow fills, raspberry only for progress and the main button. Show the composition only, with grey placeholder bars instead of readable text (no real words, letters or numerals): ")
w("web-phone", "portrait phone-screen web page design mock-up", "1024x1536, one tall phone screen filling the image, no device frame",
  "A compact mobile web reading page for an interactive study book with a sewn-felt identity. " + PAGE +
  "a slim top bar with a small square logo, stopwatch, notes and calculator icons and a thin raspberry progress line split into short segments; a deep bottle-teal title band with one dashed stitch line along its lower edge; a collapsible section header row with a chevron; inside it a solid "
  "bottle-teal question card with a small tree diagram on a white patch and four white square option rows; a small felt picture at the left of a definition paragraph; a check card holding a small table and four option rows; a pale straw-yellow 'just look' card with "
  "three aligned lines in which some parts are teal, blue and raspberry, and a small picture beside them; a dark code card with coloured code lines; a raspberry evaluate button; a bottom navigation bar with four icons. Tight padding, small type, airy, calm.\n")
w("web-desktop", "landscape desktop web page design mock-up", "1536x1024, a browser viewport, no browser chrome",
  "A desktop web reading page for an interactive study book with a sewn-felt identity. " + PAGE +
  "a slim top bar; the reading column (about 760 px wide) on the LEFT; on the RIGHT a side panel with small pinned cards side by side in a wrapping row, and below them a notes box in which each note has its text at full width and one thin line with a small tag and two tiny icons under it; in the "
  "reading column a bottle-teal title band, a section header with a segmented raspberry progress strip, a small felt cue picture beside a definition paragraph, a question card, a check card with a small table, and a wide pale straw-yellow 'just look' card with coloured lines at the left and a figure at the right.\n")
(D / "cue_plan.json").write_text(json.dumps([[n, [s for s, _ in c]] for n, c in CUES], indent=1))

# cells whose first drawing was wrong: the balls all on one side, a beam that could not balance, a strip below the middle
w("cues-5", "square 2x2 teaching illustration sheet", "1536x1536", STYLE + "\n" + (GRID % ("four", "2 by 2")).replace("Cells in reading order (left to right, top to bottom):\n", "\n") +
  "Top left: two thin stone-grey crossing axis strips, one level and one upright; one straight teal strip rises from the lower left to the upper right exactly through the crossing point at about 35 degrees; exactly three round straw-yellow balls: the first and the third float clearly ABOVE the teal strip, the second is clearly BELOW it; from each ball one short exactly upright raspberry stick goes to the teal strip.\n"
  "Top right: one round teal pin at the lower left; three straight strips start at this pin like the sticks of an open fan: the upper and the lower strip are pale stone grey, the middle strip rises at about 30 degrees and is raspberry; exactly three round straw-yellow balls lie along the raspberry strip: one touches it from above, one touches it from below, one touches it from above.\n"
  "Bottom left: exactly three upright bars stand on one level ground strip: the left bar is short, the middle bar is twice as tall, the right bar is three times as tall; one thin level raspberry strip runs across the picture exactly at the TOP EDGE of the middle bar: so it passes above the short bar, lies on top of the middle bar, and crosses the tall bar.\n"
  "Bottom right: a balance beam, exactly level, on one pointed support under its exact middle; on the left half TWO equal teal balls lie one on top of the other close to the middle, a quarter of the beam from the left end; on the right half ONE equal raspberry ball lies at the far right end.\n")

# second fix sheet: the arrows of the linear search skipped tiles, and the search range was not one row
w("cues-6", "square 2x2 teaching illustration sheet", "1536x1536", STYLE + "\n" + (GRID % ("four", "2 by 2")).replace("Cells in reading order (left to right, top to bottom):\n", "\n") +
  "Top left: one level row of exactly five equal big square tiles; above them exactly four curved raspberry arrows: the first goes from tile one to tile two, the second from tile two to tile three, the third from tile three to tile four, the fourth from tile four to tile five; no tile is skipped.\n"
  "Top right: one single level row of exactly nine equal square tiles; the first five from the left are pale stone grey, the last four at the right are bottle teal; one tall thin raspberry post stands just before tile six and one tall thin raspberry post stands just after tile nine, so the two posts stand around the four teal tiles.\n"
  "Bottom left: one single level row of exactly seven equal square tiles; the first three are pale stone grey, the fourth is raspberry, the last three are bottle teal.\n"
  "Bottom right: one single level row of three equal round bottle-teal bowls and one raspberry bowl at the right; each teal bowl holds one straw-yellow ball, the raspberry bowl holds two.\n")
