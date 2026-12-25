"""Write the GPT Image prompts (p_*.txt), style.txt and cue_plan.json for Week 4, Day 3. Run: python3 gen_prompts.py"""
import json
from pathlib import Path
D = Path(__file__).resolve().parent
STYLE = ("Style: leaded stained-glass panel: every object is built from a few big flat panes of coloured glass joined by even, dark slate lead lines of one constant thickness, "
         "seen straight from the front with light behind it, so that the panes glow softly and evenly. Only these glass colours: slate violet, pale lavender, soft mint green, cool pewter grey, and one warm glowing amber-rust "
         "that is used only for the one thing the picture is about. The object stands alone on a plain, even, very pale lavender-white background; the background is NOT glass and has no lead lines. "
         "Simple geometric shapes, very few big objects, plenty of empty background, so each picture reads clearly at about 35 mm wide on a phone. No church, no saints, no flowers, no ornament, no window frame, no border. "
         "ABSOLUTELY NO text, letters, numerals, symbols or labels anywhere.")
HEAD = ("Use your built-in image generation tool to create ONE %s and save it exactly as %s (about %s). Use only your own new image for this file, never another "
        "file from any folder. Reply with only the saved path.\n")
GRID = ("Layout, to be cropped by machine: %s EQUAL square cells in an exact %s grid. Between the cells leave wide gutters of plain empty background (about 6 percent of "
        "the sheet width each) with NO lines, frames, borders, shadows or marks in them. Every cell has the same plain background. Draw each scene small enough that it "
        "sits wholly inside its own cell with a clear margin of about 10 percent of the cell on every side: nothing may touch a cell edge or cross into a gutter. "
        "Each scene shows its idea with objects, not words. Cells in reading order (left to right, top to bottom):\n")
CUES = [
 ("cues-1", [
  ("sample", "A stack of six flat horizontal bars, one above the other; exactly one whole bar is glowing amber, the other five are lavender."),
  ("test-set", "Ten small squares in a row; the last two squares stand apart on the right behind a closed gate, and those two are amber; the other eight are lavender."),
  ("training-set", "A round-headed simple robot looks at a board that carries a neat grid of twelve squares; the grid of squares is amber."),
  ("overfitting", "Five round dots at different heights; one wild wavy amber ribbon bends sharply up and down so that it passes exactly through every dot."),
  ("validation-set", "Three robots of different colours stand in a row in front of one small separate amber tray that holds three squares."),
  ("fold", "One long horizontal bar cut into exactly five equal blocks with small gaps between them; one block is amber, four are mint."),
  ("cross-validation", "Four horizontal bars one under another, each cut into four equal blocks; in each bar a different block is amber, so that the four amber blocks make a diagonal from top left to bottom right."),
  ("mean-error", "Four columns of different heights, and one level amber bar that crosses all of them at their middle height."),
  ("leave-one-out", "A ring of eight round discs; one single amber disc is moved out of the ring to the right, and its place in the ring is empty."),
 ]),
 ("cues-2", [
  ("tuple", "A table grid with five rows and three columns; exactly one whole row is amber, the other rows are lavender."),
  ("attribute", "A table grid with five rows and three columns; exactly one whole column is amber, the other columns are lavender."),
  ("primary-key", "Four rows in a list, each row begins with a differently shaped tile (circle, square, triangle, diamond), and a big amber key points at that first column."),
  ("foreign-key", "Two small table grids side by side; an amber arrow goes from one cell in the right table to the matching first cell of a row in the left table."),
  ("cartesian-product", "Two discs on the left and three squares on the right; every disc is joined to every square by a straight line, six lines in all, all lines amber."),
  ("join-condition", "Two jigsaw pieces of different colours that fit together exactly; the joint between them is amber."),
  ("predicate", "A turnstile gate with a row of discs waiting at the left; one amber disc has passed to the right, one grey disc has dropped into a bin under the gate."),
  ("logical-and", "Three gates one behind another along one straight path, all three open; one amber ball has rolled through all three to the end."),
  ("projection", "A wide table grid with four columns at the left; an arrow leads to a narrow grid at the right that holds only two of those columns, in amber."),
 ]),
 ("cues-3", [
  ("derivative", "A smooth hill road curve with a small amber wedge triangle under one point of the slope, showing how steep it is there."),
  ("tangent-line", "A smooth curved arc and one straight amber bar that touches the arc at exactly one point."),
  ("exponential-function", "A row of six columns, each about one and a half times as high as the one before; the last and highest one is amber."),
  ("composite-function", "Two square machines joined by a pipe; a disc enters the first machine, a square travels in the pipe, and an amber triangle leaves the second machine."),
  ("chain-rule", "Three toothed gear wheels of three different sizes that mesh in a row; the last wheel is amber."),
  ("reciprocal", "A tall narrow bar beside a low wide bar of the same area, with a curved amber arrow that turns the one into the other."),
  ("sigmoid", "A smooth S-shaped amber ribbon that starts flat at the lower left, rises steeply in the middle and becomes flat at the upper right, between two level pewter bars, one at the bottom and one at the top."),
  ("half-turn-symmetry", "An S-shaped ribbon with an amber pin at its exact centre; two curved arrows show a half turn around the pin."),
  ("logit", "A level beam goes from a height scale at the left to an S-shaped ribbon, and from there an amber arrow drops straight down to the ground line."),
 ]),
 ("cues-4", [
  ("linear-combination", "Two arrows of different colours, one stretched and one shortened, placed tip to tail, and one amber arrow from the start to the end point."),
  ("independent-vectors", "Three arrows from one point in three clearly different directions, like the edges at a corner of a box; the upright one that leaves the flat base is amber."),
  ("dependent-vectors", "Three arrows from one point that all lie flat in one tilted plate; the third one, amber, lies between the other two in the same plate."),
  ("rank", "Four arrows from one point: two solid ones span a flat tile, and two pale ones lie inside the same tile; the tile is amber."),
  ("null-space", "Several arrows go into a square machine; most come out at the other side, but one amber arrow ends inside as a single dot."),
  ("gram-matrix", "A three by three square board of tiles; the three diagonal tiles are amber, and each pair of mirrored tiles has the same colour."),
  ("invertible-matrix", "A square machine turns a square into a slanted shape, and a second machine with an amber arrow going backwards turns the slanted shape into the same square again."),
  ("singular-value", "A circle at the left and, after an arrow, an ellipse at the right; the long half-axis and the short half-axis of the ellipse are two bars, the long one amber."),
  ("positive-definite", "A round bowl standing on a table; an amber ball rests at the one lowest point of the bowl."),
 ]),
]
TEACH = {
 "teach-A": ("Top left: a long row of ten equal squares; the last one stands behind a small closed gate at the right in pewter; of the other nine, exactly one is amber and is lifted above the row, and eight are mint and stay in the row.\n"
             "Top right: three robots of different size side by side, each with a score column beside it; the lowest score column is amber and its robot has a small amber flag.\n"
             "Bottom left: two table grids, the left one with four rows, the right one with three rows; straight lead lines join each row of the right table to exactly one row of the left table; one joined pair of rows is amber.\n"
             "Bottom right: a wide funnel with three sieves one under another; many small discs on the top, fewer after each sieve, and exactly three amber discs in the bowl at the bottom.\n"),
 "teach-B": ("Top left: a smooth S-shaped ribbon with three short straight bars that touch it: an almost level bar near the bottom, a steep amber bar at the centre, an almost level bar near the top.\n"
             "Top right: one upright bar of fixed height cut into two pieces, a lower amber piece and an upper mint piece, and beside it a rectangle whose width has the length of the amber piece and whose height has the length of the mint piece.\n"
             "Bottom left: two arrows from one point with a clearly open angle; they span a big slanted four-sided amber area.\n"
             "Bottom right: two arrows from one point that lie on the very same straight line, one longer than the other; there is no area between them, only a thin amber line.\n"),
}
# cells drawn again (the first drawing showed the wrong thing); one 3x3 sheet, order = REDRAWN in make_assets.py
FIX = [
  ("test-set", "One single straight horizontal row of ten equal small squares. The first eight squares are lavender and stand free. Then comes one thin upright pewter barrier post, as tall as two squares. To the right of the post stand the last two squares, both amber. Nothing else."),
  ("derivative", "One single thick violet curve that rises from the lower left to the upper right and bends like the side of a hill, seen exactly from the side. Under the middle of the curve, touching it, stands one amber right-angled triangle: its sloping long side lies exactly along the curve, its other two sides are level and upright. No landscape."),
  ("foreign-key", "Two table grids side by side with a clear space between them. The left grid has four rows and two columns, the right grid has four rows and two columns. One cell in the FIRST column of the left grid is amber. One cell in the LAST column of the right grid is amber. One curved amber arrow goes from the amber cell of the right grid to the amber cell of the left grid."),
  ("gram-matrix", "A three by three square board of nine tiles that is mirror-symmetric about its diagonal from top left to bottom right. Row one: amber, violet, mint. Row two: violet, amber, pewter grey. Row three: mint, pewter grey, amber. Exactly these colours."),
  ("linear-combination", "Two arrows placed tip to tail like two sides of a triangle: a long violet arrow goes to the lower right, then from its tip a shorter mint arrow goes steeply up to the upper right. One amber arrow is the third side: it goes straight from the start of the violet arrow to the tip of the mint arrow."),
  ("logit", "A smooth violet S-shaped curve that rises from the lower left to the upper right above a level pewter ground line. From a point at the left edge a level amber line runs right until it meets the curve at one amber dot. From exactly this same dot an amber arrow goes straight down to the ground line. The arrow starts at the dot on the curve and nowhere else."),
  ("mean-error", "Four upright lavender columns on one ground line, side by side: the first has height two units, the second four units, the third six units, the fourth four units. One long thin level amber bar crosses all four columns at the height of exactly four units: the first column is lower than the bar, the third is higher than the bar, the second and the fourth just reach it."),
  ("teach-sieves", "Three flat level pewter sieves one under another with space between them. Above the top sieve lie eight amber discs. Between the first and the second sieve are five amber discs. Between the second and the third sieve are three amber discs. Under the third sieve is a shallow violet bowl with two amber discs. Every disc is amber; the numbers are exactly eight, five, three, two."),
  ("projection", "At the left one table grid with four rows and four columns, whose second and fourth columns are amber and whose other columns are lavender. In the middle one pewter arrow that points right. At the right one narrow table grid with four rows and only two columns, both amber."),
]
(D / "style.txt").write_text(STYLE + "\n")
def w(name, kind, size, body):
    (D / f"p_{name}.txt").write_text(HEAD % (kind, D / f"{name}.png", size) + body)
for name, cells in CUES:
    w(name, "square 3x3 illustration contact sheet", "1536x1536", STYLE + "\n" + GRID % ("nine", "3 by 3") +
      "\n".join("%d. %s" % (i, t) for i, (_, t) in enumerate(cells, 1)) + "\n")
w("cues-5", "square 3x3 illustration contact sheet", "1536x1536", STYLE + "\n" + GRID % ("nine", "3 by 3") +
  "\n".join("%d. %s" % (i, t) for i, (_, t) in enumerate(FIX, 1)) + "\n")
for name, body in TEACH.items():
    w(name, "square 2x2 teaching illustration sheet", "1536x1536", STYLE + "\n" + (GRID % ("four", "2 by 2")).replace("Cells in reading order (left to right, top to bottom):\n", "\n") + body)
w("cover", "wide hero illustration", "1536x1024, landscape", STYLE + "\nTheme: use only what the answer depends on: most of the glass is cool and dim, and only the few panes that matter glow amber. One calm composition, read left to right with large empty areas: "
  "on the left a row of eight squares with one amber square lifted out; then a small table grid with one amber row; then an S-shaped ribbon between two level bars with one amber point on it; "
  "on the far right two arrows from one point that span a slanted four-sided amber area.\n")
PAGE = ("Every panel has SQUARE corners (no rounding anywhere). The panels look like panes set in lead: every card has an even dark slate outline of about 2 px, and at the left end of its head row stands a short strip of three small touching square panes in violet, mint and amber. "
        "Very pale lavender page, white cards, deep slate-violet headings, mint and lavender fills, amber-rust only for progress and the main button. Show the composition only, with grey placeholder bars instead of readable text (no real words, letters or numerals): ")
w("web-phone", "portrait phone-screen web page design mock-up", "1024x1536, one tall phone screen filling the image, no device frame",
  "A compact mobile web reading page for an interactive study book with a stained-glass identity. " + PAGE +
  "a slim top bar with a small square logo, stopwatch, notes and calculator icons and a thin amber progress line split into short segments; a deep slate-violet title band with a thin row of coloured square panes under it; a collapsible section header row with a chevron; inside it a solid "
  "slate-violet question card with four white square option rows; a small stained-glass picture at the left of a definition paragraph; a check card holding a small table and four option rows; a pale mint 'just look' card with "
  "three aligned lines in which some parts are violet, green and amber, and a small picture beside them; a dark code card with coloured code lines; an amber evaluate button; a bottom navigation bar with four icons. Tight padding, small type, airy, calm.\n")
w("web-desktop", "landscape desktop web page design mock-up", "1536x1024, a browser viewport, no browser chrome",
  "A desktop web reading page for an interactive study book with a stained-glass identity. " + PAGE +
  "a slim top bar; the reading column (about 760 px wide) on the LEFT; on the RIGHT a side panel with small pinned cards side by side in a wrapping row, and below them a notes box in which each note has its text at full width and one thin line with a small tag and two tiny icons under it; in the "
  "reading column a slate-violet title band, a section header with a segmented amber progress strip, a small stained-glass cue picture beside a definition paragraph, a question card, a check card with a small table, and a wide pale mint 'just look' card with coloured lines at the left and a figure at the right.\n")
(D / "cue_plan.json").write_text(json.dumps([[n, [s for s, _ in c]] for n, c in CUES], indent=1))
