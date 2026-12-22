"""Write the GPT Image prompts (p_*.txt), style.txt and cue_plan.json for Week 4, Day 2. Run: python3 gen_prompts.py"""
import json
from pathlib import Path
D = Path(__file__).resolve().parent
STYLE = ("Style: isometric axonometric technical drawing, like a plate from a modern engineering handbook: every object is drawn in the same "
         "30-degree isometric view with crisp thin prussian-blue outlines and flat matte faces in only four colours, deep prussian blue, light cerulean, "
         "warm sand and bright copper, each object with one lighter top face and one darker side face, on a plain very pale ice-blue background. No gradients, "
         "no texture, no grain, no cast shadows. Clean, precise, calm, with very few big objects and plenty of empty background, so each picture reads clearly at "
         "about 35 mm wide on a phone. No border, no frame, no grid lines on the background. ABSOLUTELY NO text, letters, numerals, symbols or labels anywhere.")
HEAD = ("Use your built-in image generation tool to create ONE %s and save it exactly as %s (about %s). Use only your own new image for this file, never another "
        "file from any folder. Reply with only the saved path.\n")
GRID = ("Layout, to be cropped by machine: %s EQUAL square cells in an exact %s grid. Between the cells leave wide gutters of plain empty background (about 6 percent of "
        "the sheet width each) with NO lines, frames, borders, shadows or marks in them. Every cell has the same plain background. Draw each scene small enough that it "
        "sits wholly inside its own cell with a clear margin of about 10 percent of the cell on every side: nothing may touch a cell edge or cross into a gutter. "
        "Each scene shows its idea with objects, not words. Cells in reading order (left to right, top to bottom):\n")
CUES = [
 ("cues-1", [
  ("closed-interval", "A straight walkway plank between two solid copper end posts; the plank reaches both posts and both posts are part of it."),
  ("endpoint", "A straight walkway plank; only the very last tile at its right end is bright copper, all other tiles are pale."),
  ("absolute-maximum", "A stepped skyline of five columns of different heights standing on a plank; a small copper flag stands on the single tallest column."),
  ("absolute-minimum", "The same kind of stepped skyline of five columns; a small copper ball rests on top of the single shortest column."),
  ("critical-point", "A smooth ramp road that rises, becomes level at a rounded crest and falls again; a small flat copper tile lies level exactly on the crest."),
  ("candidate-list", "A small tray holding exactly four pegs, two copper pegs at the two ends of the tray and two cerulean pegs in the middle, nothing else."),
  ("second-derivative", "Two curved ramps side by side: one bends like a cup and holds a ball, the other bends like a cap with water drops running off."),
  ("vertex", "A smooth U-shaped channel seen from the side with a copper ball resting at its single lowest point."),
  ("inflection-point", "A smooth S-shaped ramp: its left half bends like a cap and its right half like a cup, with one copper pin exactly where the bend changes."),
 ]),
 ("cues-2", [
  ("adjacent-swap", "Two blocks standing side by side, a tall one and a short one, with two curved copper arrows showing that they exchange places."),
  ("sorted-prefix", "A row of six blocks: the left four rise in height like stairs and stand on a cerulean base, the right two are out of order on a plain base."),
  ("insertion-step", "A row of rising blocks like stairs; one short copper block from the right hops left over two taller blocks into the gap where it fits, with two small arcs."),
  ("inversion", "A row of four blocks; one taller block on the left and one shorter block on the right are both copper and joined by a thin copper arch over the others."),
  ("inversion-count", "A row of four blocks of mixed heights with exactly three thin copper arches of different width joining pairs of blocks above them."),
  ("reversed-list", "A row of five blocks that goes strictly down in height from left to right, like descending stairs."),
  ("nearly-sorted-list", "A row of seven blocks rising like stairs, except that the last two blocks are exchanged and coloured copper."),
  ("equal-keys", "Two blocks of exactly the same height standing side by side with a flat level bar resting on both."),
  ("subset", "An open tray with six different small solids; a smaller cerulean tray beside it holds copies of just three of them."),
 ]),
 ("cues-3", [
  ("empty-set", "One open square tray that is completely empty, seen from above in isometric view."),
  ("in-or-out", "A row of four toggle switches on a panel, two switched up in copper and two switched down in pale sand."),
  ("non-empty-subset", "A group of four small open trays: one empty tray is pushed aside behind a low barrier, the other three each hold at least one ball."),
  ("even-number", "Six balls standing in exactly three neat pairs, each pair on its own tile."),
  ("odd-number", "Seven balls: three neat pairs each on its own tile, and one single copper ball left alone."),
  ("parity-of-product", "A machine with three input funnels, two holding a pale ball and one holding a copper ball; the ball coming out at the bottom is copper."),
  ("sample-space", "A large flat board completely covered by a neat grid of equal small cards, all of them inside one low outer wall."),
  ("equally-likely", "A row of five identical boxes of exactly the same size on a level balance beam."),
  ("complement", "A square board cut in two parts that fit together exactly: a small copper corner piece and the large cerulean rest."),
 ]),
 ("cues-4", [
  ("vector-length", "An arrow standing up from a flat base, with a slim measuring rod of the same length held beside it."),
  ("dot-product", "Two arrows from one common point, a long one and a shorter one; a straight drop line goes from the tip of the shorter one onto the longer one, and the covered part is copper."),
  ("unit-vector", "A transparent globe outline with five equal arrows from its centre, every tip exactly touching the globe surface."),
  ("quadratic-form", "An arrow goes into a small square machine box and a single plain ball comes out on the other side onto a height scale column."),
  ("perpendicular", "Two arrows on a flat base meeting at an exact right angle, with a small square tile fitted in the corner between them."),
  ("mean-zero-vector", "A level balance beam on a central wedge: two copper weights hang below the beam line on the left and two cerulean blocks stand above on the right, exactly balanced."),
  ("eigenvector", "An arrow passes through a square frame and comes out in exactly the same direction, only longer; both arrows lie on one straight thin line."),
  ("eigenvalue", "Two parallel arrows on one straight line, the second exactly twice as long as the first, with a slim ruler of two equal pieces beside it."),
  ("upper-bound", "A ceiling plate held level above a row of five columns; exactly one column touches the ceiling, and its top is copper."),
 ]),
]
TEACH = {
 "teach-A": ("Top left: a walkway seen from the side between two copper end posts: from the left post the path climbs to a rounded hump, dips a little, then climbs to the right post, "
             "whose end tile is clearly the highest place of the whole path; a small copper flag stands on that highest right end.\n"
             "Top right: a smooth U-shaped channel with a copper ball at its lowest point, and a thin vertical rod marking the middle of the channel; both arms of the channel have equal height.\n"
             "Bottom left: a row of five blocks; two neighbouring blocks in the middle, a taller one and a shorter one, are lifted slightly and exchange places along two curved copper arrows; the other three blocks stay on the base.\n"
             "Bottom right: a row of eight blocks rising like stairs with one copper block near the right end that is too short for its place; two small copper arcs show it hopping left over exactly two taller blocks.\n"),
 "teach-B": ("Top left: a control panel with a row of six toggle switches, three up in copper and three down in pale sand; next to the panel an open tray holds exactly three small solids.\n"
             "Top right: two open trays: the left tray holds only pale round balls, the right tray holds the same pale balls and one single copper cube, and the whole floor of the right tray is tinted copper.\n"
             "Bottom left: a transparent globe outline cut by a flat horizontal plate through its centre; one copper arrow from the centre lies flat in the plate and reaches the globe edge at full length.\n"
             "Bottom right: the same transparent globe outline and flat horizontal plate; one prussian-blue arrow from the centre points straight up, away from the plate, and on the plate directly below it there is only a small dot.\n"),
}
(D / "style.txt").write_text(STYLE + "\n")
def w(name, kind, size, body):
    (D / f"p_{name}.txt").write_text(HEAD % (kind, D / f"{name}.png", size) + body)
for name, cells in CUES:
    w(name, "square 3x3 illustration contact sheet", "1536x1536", STYLE + "\n" + GRID % ("nine", "3 by 3") +
      "\n".join("%d. %s" % (i, t) for i, (_, t) in enumerate(cells, 1)) + "\n")
for name, body in TEACH.items():
    w(name, "square 2x2 teaching illustration sheet", "1536x1536", STYLE + "\n" + (GRID % ("four", "2 by 2")).replace("Cells in reading order (left to right, top to bottom):\n", "\n") + body)
w("cover", "wide hero illustration", "1536x1024, landscape", STYLE + "\nTheme: only the allowed choices count. One calm composition, read left to right with large empty areas: "
  "on the left a curved path between two copper end posts whose highest place is the right end tile with a small flag; in the middle a short row of six blocks rising like stairs with one copper block hopping "
  "left over one taller block; then a panel of five toggle switches, some up and some down; on the far right a transparent globe outline with a flat plate through its centre and one copper arrow lying in the plate, reaching the globe edge.\n")
PAGE = ("Every panel has SQUARE corners (no rounding anywhere). The panels look like index cards in a drawer: each card has a small square FOLDER TAB standing on its top-left edge, in a solid colour, and a single thin outline. "
        "Pale ice-blue page, white cards, deep prussian-blue headings, cerulean accents, warm sand fills and bright copper for progress and buttons. Show the composition only, with grey placeholder bars instead of readable text (no real words, letters or numerals): ")
w("web-phone", "portrait phone-screen web page design mock-up", "1024x1536, one tall phone screen filling the image, no device frame",
  "A compact mobile web reading page for an interactive study book in the style of an engineering handbook. " + PAGE +
  "a slim top bar with a small square logo, stopwatch, notes and calculator icons and a thin copper progress line split into short segments; a prussian-blue title band; a collapsible section header row with a chevron; inside it a solid "
  "prussian-blue question card with four white square option rows; a small isometric picture at the left of a definition paragraph; a check card holding a small table and four option rows with square check boxes; a pale sand 'just look' card with "
  "three aligned lines; a follow-up check card with a copper tab; a code card with a small edit icon and a reset icon; a copper evaluate button; a bottom navigation bar with four icons. Tight padding, small type, airy, calm.\n")
w("web-desktop", "landscape desktop web page design mock-up", "1536x1024, a browser viewport, no browser chrome",
  "A desktop web reading page for an interactive study book in the style of an engineering handbook. " + PAGE +
  "a slim top bar; the reading column (about 760 px wide) on the LEFT; on the RIGHT a side panel with several small pinned cards placed side by side in a wrapping row, and below them a notes box with a sort control and a short list of notes; in the "
  "reading column a prussian-blue title band, a section header with a segmented copper progress strip, a small isometric cue picture beside a definition paragraph, a question card, a check card with a small table, and a simple line chart with a dashed straight forecast line.\n")
(D / "cue_plan.json").write_text(json.dumps([[n, [s for s, _ in c]] for n, c in CUES], indent=1))
