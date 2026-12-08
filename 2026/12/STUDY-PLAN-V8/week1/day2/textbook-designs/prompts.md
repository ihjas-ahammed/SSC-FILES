# Day 2 design prompts

All images were generated with the built-in GPT Image tool through `codex exec`. No image contains text; labels are typeset by the builder from [figlabels.py](../figlabels.py).

## Cover and layout references

- [Cover art](cover-art.png): [p_cover.txt](p_cover.txt)
- [Single-column reference](single-column-reference.png): [p_single.txt](p_single.txt)
- [Two-column reference](two-column-reference.png): [p_double.txt](p_double.txt)

Palette: indigo headings, coral rules and accents, sage hairlines. Body type TeX Gyre Pagella, headings Source Sans Pro.

## Figure sheets

Circuits are no longer taken from images. They are line diagrams in [schematics.py](../schematics.py), so sheets P and S are kept only as a record.

- [fig-sheet-P.png](fig-sheet-P.png) · [p_P.txt](p_P.txt): coupling circuits. Only the RC-coupled board (panel 1) is used. Its transformer and direct-coupled boards had wiring that upsets the d.c. bias.
- [fig-sheet-S.png](fig-sheet-S.png) · [p_S.txt](p_S.txt): the corrected transformer-coupled (panel 1) and direct-coupled (panel 3) boards.
- [fig-sheet-Q.png](fig-sheet-Q.png) · [p_Q.txt](p_Q.txt): mass-defect balance, binding-energy curve, packing-fraction curve, neutron removal.
- [fig-sheet-R.png](fig-sheet-R.png) · [p_R.txt](p_R.txt): nanosheet, gas thermometer, pressure lines to absolute zero, isobaric piston.
- [fig-cues-N1.png](fig-cues-N1.png) · [p_K1.txt](p_K1.txt): nuclear definition cues.
- [fig-cues-N2.png](fig-cues-N2.png) · [p_K2.txt](p_K2.txt): temperature, reservoir, nanosheet and coupling cues.
- `reused-draft1-*`, `reused-draft2-*`: prompts are in the matching [old draft](../../old_drafts/) folder.
