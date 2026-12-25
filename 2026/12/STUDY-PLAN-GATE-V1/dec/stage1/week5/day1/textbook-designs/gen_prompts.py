"""Write the GPT Image prompts (p_*.txt), style.txt and cue_plan.json for Week 5, Day 1. Run: python3 gen_prompts.py"""
import json
from pathlib import Path
D = Path(__file__).resolve().parent
STYLE = ("Style: plasticine relief: every object is modelled from smooth coloured modelling clay and pressed flat on a plain sheet, seen straight from above, with soft rounded edges, a few faint finger marks and one very short soft shadow. "
         "Only these colours: deep forest green, sage green, warm cream white, light grey, and one tomato red that is used only for the one thing the picture is about. "
         "The object lies alone on the plain, even, almost white background; the background has no texture, no vignette and no pattern. "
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
  ("base-rate", "Exactly ten simple standing pegs with round heads in two rows of five; exactly two of them are tomato red, the other eight are sage green."),
  ("sensitivity", "A flat round net; exactly four tomato red balls lie inside it and exactly one tomato red ball lies outside at the right."),
  ("specificity", "An open gate of two posts; exactly four sage green balls in one row pass through it; no red ball."),
  ("false-positive-rate", "One tomato red alarm bell beside exactly one sage green ball."),
  ("count-table", "One big tray at the top; two lines lead down to two smaller trays; two lines lead from each of them down to two small cups, four cups in total; the first cup is tomato red."),
  ("total-positive-share", "Two streams of balls, a short one of tomato red balls from the left and a longer one of sage green balls from the right, run down into one wide bowl."),
  ("positive-predictive-value", "One wide bowl seen from the front that holds exactly five balls in one row: three are tomato red and two are sage green."),
  ("bayes-formula", "Two separate paths start at two different points at the left and end at one flag at the right; one path is tomato red, the other is sage green."),
  ("updated-base-rate", "Two steps going down to the right; one tomato red ball lies on the lower step, and one curved dashed line shows that it came from the upper step."),
 ]),
 ("cues-2", [
  ("confusion-matrix", "One square tray with two rows and two columns of round cups; the cups hold different numbers of small balls: many, few, few, many."),
  ("correct-cell", "One square board of two by two tiles; the upper left tile and the lower right tile are tomato red, the other two are cream."),
  ("accuracy", "One round target of two rings; exactly four darts stand inside the inner ring and exactly one dart stands outside the target; the inner ring is tomato red."),
  ("majority-baseline", "One row of exactly five balls, four sage green and the last one cream; one tomato red rubber stamp above has put the same square mark under every ball."),
  ("recall", "One row of exactly five tomato red balls; a loop of string lies around the first four, the fifth is outside."),
  ("precision", "One basket seen from the front with exactly five balls: four are tomato red and one is sage green."),
  ("decision-threshold", "Five upright bars of different height on one ground line; one level tomato red bar crosses at a middle height; exactly two bars rise above it."),
  ("f1-score", "One level balance beam on one support; a big weight hangs at the left, a small weight at the right; one tomato red ball sits on the beam near the small weight."),
  ("macro-average", "Three bowls of clearly different size in one row; in each stands one tomato red flag, and all three flags have exactly the same size."),
 ]),
 ("cues-3", [
  ("strategy", "One signpost with exactly three blank arms that point in three directions; one arm is tomato red."),
  ("move-table", "One board of three rows and three columns of equal blank tiles; the middle row is tomato red."),
  ("worst-reply", "One row of three upright bars: tall, very short, middle; one hand points at the very short bar, which is tomato red."),
  ("guaranteed-value", "Three posts of different height on one ground line; one level tomato red net is stretched exactly at the height of the shortest post."),
  ("best-strategy", "Three level strips one under another; at the right end of each strip stands one peg, the pegs have three different heights; the strip with the tallest peg is tomato red."),
  ("value-of-the-game", "One small cup on a stand that holds exactly one tomato red ball."),
  ("line-of-best-play", "A small tree: one node at the top, three nodes below it, two small nodes below each of the three; one path from the top through the middle node to one small node is tomato red."),
  ("random-opponent", "One tomato red cube with blank faces rolls beside a row of three blank square tiles."),
  ("dominated-move", "Two rows of three upright bars, one row above the other; every bar of the lower row is a little shorter than the bar above it; the lower row is crossed out by one tomato red strip."),
 ]),
 ("cues-4", [
  ("place-value", "From left to right: one big square plate, one long thin rod, one small cube; the small cube is tomato red."),
  ("digit-sum", "Three blank square tiles in one row are pushed together by two short arrows from the left and from the right into one tomato red bar below them."),
  ("digit-product", "Three toothed wheels in one row that grip each other; the middle one is tomato red."),
  ("prime-number", "One single solid tomato red hexagonal block; beside it lies one knife that has not cut it."),
  ("prime-factorization", "At the left one big block; at the right the four small blocks it was made of, lying apart; one arrow goes from left to right; the small blocks are tomato red."),
  ("digit-split", "Exactly three cups in one row; the first holds one small block, the second holds two small blocks, the third holds one small block; the two blocks in the second cup are tomato red."),
  ("arrangement", "Two rows of the same three shapes, a circle, a square and a triangle, in a different order in each row; the triangle is tomato red in both rows."),
  ("leading-digit", "Three blank square tiles in one row on three steps that go down from left to right; the tile on the highest step at the left is tomato red."),
  ("zero-digit", "One row of three square places; the first place is an empty tomato red outline, the other two hold solid sage green tiles."),
 ]),
]
TEACH = {
 "teach-A": ("Top left: a small group of exactly two tomato red pegs at the left and a large group of exactly ten sage green pegs at the right; one short stream of tomato red balls and one longer stream of sage green balls run from the groups down into one shared bowl.\n"
             "Top right: one square tray of two by two cups; the upper left cup is tomato red; one arrow runs from it to the right along its row and one arrow runs from it down its column.\n"
             "Bottom left: exactly three open doors side by side; in front of each door stands one upright bar, the three bars have different heights, and behind it stands one taller bar; the tallest of the three front bars is tomato red.\n"
             "Bottom right: exactly three cups in one row; two small blocks lie together in the first cup, one block lies in the second cup, one plain cream ball lies in the third cup; the two blocks in the first cup are tomato red.\n"),
}
(D / "style.txt").write_text(STYLE + "\n")
def w(name, kind, size, body):
    (D / f"p_{name}.txt").write_text(HEAD % (kind, D / f"{name}.png", size) + body)
for name, cells in CUES:
    w(name, "square 3x3 illustration contact sheet", "1536x1536", STYLE + "\n" + GRID % ("nine", "3 by 3") +
      "\n".join("%d. %s" % (i, t) for i, (_, t) in enumerate(cells, 1)) + "\n")
for name, body in TEACH.items():
    w(name, "square 2x2 teaching illustration sheet", "1536x1536", STYLE + "\n" + (GRID % ("four", "2 by 2")).replace("Cells in reading order (left to right, top to bottom):\n", "\n") + body)
w("cover", "wide hero illustration", "1536x1024, landscape", STYLE + "\nTheme: which total do you divide by, which side do you look from? One calm composition, read left to right with large empty areas, everything on one level line: "
  "a wide bowl with three tomato red and two sage green balls; then a square tray of two by two cups with one tomato red cup; then a small tree with one node, three nodes below it and one tomato red path; on the far right three cups with small blocks.\n")
w("web-phone", "portrait phone-screen web page design mock-up", "1024x1536, one tall phone screen filling the image, no device frame",
  "A compact mobile web reading page for an interactive study book with a modelling-clay identity. Warm cream page, white cards with a thin sage line, forest green headings and bands, tomato red only for progress and the main button, square corners. "
  "Show the composition only, with grey placeholder bars instead of readable text (no real words, letters or numerals): a slim top bar with a small square logo, three icons and a thin progress line; a forest green title band; a section header row; "
  "a solid forest green question card with a small white table and four white option rows; a small clay picture at the left of a paragraph; a check card with four option rows; a pale sage 'just look' card with three aligned coloured lines and a small picture; a code card; a main button; a bottom navigation bar with four icons.\n")
(D / "cue_plan.json").write_text(json.dumps([[n, [s for s, _ in c]] for n, c in CUES], indent=1))
