# Day 3 special design prompts

All images were generated with the built-in GPT Image tool through `codex exec`, one job per image, run in parallel. The prompt files name a scratch save path; the images were then copied here. No image contains text; labels are typeset by the builder from [figlabels.py](../figlabels.py).

## Cover and layout references

- [Cover art](cover-art.png): [p_cover.txt](p_cover.txt)
- [Single-column reference](single-column-reference.png): [p_single.txt](p_single.txt)
- [Two-column reference](two-column-reference.png): [p_double.txt](p_double.txt)

## Figure sheets

- [fig-sheet-A.png](fig-sheet-A.png) · [p_A.txt](p_A.txt): powder and diffraction cones (`wpowder`), overlapping peaks (`woverlap`), refinement in cycles (`witerate`), two-phase powder on a balance (`x-phase`).
- [fig-sheet-B.png](fig-sheet-B.png) · [p_B.txt](p_B.txt): large and small crystallites with narrow and wide peaks (`wsize`), a strained lattice (`x-strain`), instrumental broadening (`x-inst`), uniform and non-uniform strain (`wuniform`). In the strained lattice the arrows push sideways rather than vertically; the squeezed and stretched rows still read correctly, so the panel was kept.
- [fig-cues-K1.png](fig-cues-K1.png) · [p_K1.txt](p_K1.txt): powder pattern, Rietveld refinement, profile function, FWHM, scale factor (also `x-scale`), background, multiplicity, preferred orientation, thermal factor. Cell 3 is also the Scherrer example.
- [fig-cues-K2.png](fig-cues-K2.png) · [p_K2.txt](p_K2.txt): Lorentz–polarization factor (also `x-lp`), least squares, agreement indices (also `x-indices`), crystallite, microstrain, size broadening, strain broadening, instrumental broadening, Williamson–Hall plot (also `x-wh`).
