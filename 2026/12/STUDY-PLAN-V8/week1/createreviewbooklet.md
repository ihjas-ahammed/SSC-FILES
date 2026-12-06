# Create a top-bound review notepad

Make a landscape pocket notepad that reads in two passes. Read the front of each leaf and flip it over the top edge. After the last front, turn the whole pad over once and read the backs. Keep the study-card numbers sequential across both passes.

## Prepare the review cards

1. Start with the editable review HTML. Number the cards in reading order. Apply the requested content edits before laying out the sheets. Keep formulas, useful diagrams, worked steps, and key terms legible. When removing a full derivation, keep the result and a short prompt for deriving it.
2. Use landscape cards measuring **71.5 × 49.7 mm**. Reflow dense content onto a continuation card. Check the rendered equations and code for vertical and horizontal overflow, then enlarge the text where the card has spare room.
3. Save the ordinary reading-order deck as `<name>.pdf`. Keep the editable `<name>.html` alongside it.

## Lay out the duplex sheets

Each **A4 landscape** sheet side holds a **4 × 4** card grid. Pair cards vertically into eight strips per sheet. A duplex sheet supplies 32 card faces. The 64-card example uses two physical sheets.

| PDF page | Sheet | Print side | Print pass |
| --- | --- | --- | --- |
| 1 | A | Front | Odd pages |
| 2 | A | Back | Even pages |
| 3 | B | Front | Odd pages |
| 4 | B | Back | Even pages |

For a deck with `N` card slots, use `L = N / 2` leaves and `N / 4` strips. Fill complete 32-slot sheets and mark any unused slots as blanks. For strip `s` counted from the outside inward, use these card slots.

| Print side | Upper panel, rotated 180° | Lower panel, upright |
| --- | ---: | ---: |
| Front | `L + s` | `s` |
| Back | `N + 1 − s` | `L + 1 − s` |

On each sheet front, put the first four strip numbers in the upper strip row and the next four in the lower strip row, left to right. On the back, swap the two strip rows and preserve the columns. This matches a top-to-bottom turn around the sheet’s long edge. The 180° rotation of each upper panel makes the reverse pass upright once the assembled pad is turned over side-to-side with the spine at the top.

For 64 cards, strip **01** has **33 above 01** on the print front and **64 above 32** on the print back. Strip **16** has **48 above 16** on the print front and **49 above 17** on the print back. Sheet A holds strips **01–08** and Sheet B holds **09–16**.

## Export a fast print PDF

1. Render each card to its own small vector PDF page before imposing the sheets. Chromium can export one tile per page from the HTML after MathJax has finished. Use a page slightly larger than the card during export to allow for print rounding. Crop to the exact tile bounds during imposition.
2. Place the isolated vector cards onto the A4 sheets at their original scale. PyMuPDF can embed each small page with `show_pdf_page` and rotate the upper panels. Embedding an entire 16-card source page for every clipped tile makes the viewer repeatedly process that full page.
3. Draw solid lines at the outside grid edges and between strips. Draw dashed horizontal folds through the middle of each strip. Put its number and FRONT or BACK label in the lower panel’s margin. Label the bottom edge of every sheet side. Save as `<name>_out.pdf`.
4. Set the PDF viewer preferences to **single-sided (Simplex)** and **no print scaling**. Bookmark each sheet side. Keep each front immediately before its back in the PDF so the odd pages are fronts and the even pages are backs.
5. Inspect the rendered sheets at print size. Check that each strip matches across the long-edge flip, all upper panels are rotated, and the cut guides align. Simulate reading the leaf fronts in stack order and the backs in reverse stack order. Verify the result runs from the first card through the last. When optimizing an existing export, compare its render time and check the extracted text against the earlier PDF.

## Build the preview

Save a self-contained `<name>_preview.html` using upright thumbnails of the actual cards. Share the same strip mapping between the PDF and the print diagram.

- **Flip one card** opens on a single landscape card. Scroll, swipe, or use the arrow keys to flip a leaf over the top. Only the transition from the last front to the first back turns the whole pad over. In the 64-card example, that is **32 → 33**.
- **Read cards** shows a continuous scroll through the reading order.
- **Print & assemble** shows each sheet front and back, upper panel rotations, cut and fold lines, and the numbered stack order. Let the reader locate an individual card or strip on the sheet.

Test the first flip, the transition between passes, the last card, the sheet toggles, and the preview on a narrow screen.

## Print and assemble

1. Select **A4 landscape**, **actual size (100%)**, **one-sided printing**, and **one PDF page per side**. Print **odd pages only** in ascending order. For a two-sheet deck, enter **1, 3** if the dialog has no odd-page filter.
2. Hold the printed fronts upright. Flip the stack **top-to-bottom over a long horizontal edge**, as with a calendar. The front’s marked **BOTTOM EDGE** becomes the back’s **top edge**. Left and right stay on the same sides.
3. Reload the blank faces toward the printer’s print side. Make sure **Sheet A feeds first**, followed by Sheet B. Use the same settings and print **even pages only**, **2, 4** for a two-sheet deck. Before cutting, hold each sheet to the light to confirm that its matching strip numbers align.
4. Cut only the solid lines and keep each two-card strip intact. Crease the dashed lines. Place strip **01** at the bottom and stack the strips in ascending order, all **BACK side up**. In the 64-card example, on strip 01, upside-down **64** is above upright **32**. Fold the top half down to show card **01**, then staple along the top crease.
5. For the 64-card example, flip the leaves over the top to read cards **01–32**. Flip the last leaf behind as well and square the stack. Turn the entire pad over side-to-side, with the staples still at the top, and read cards **33–64**.
