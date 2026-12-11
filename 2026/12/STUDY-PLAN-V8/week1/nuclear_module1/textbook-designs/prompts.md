# Nuclear Module 1 design prompts

All images were generated with the built-in GPT Image tool through `codex exec`, one job per image, run in parallel. The prompt files name a scratch save path; the images were then copied here. No image contains text; labels are typeset by the builder from [figlabels.py](../figlabels.py). Shared style: 3D clay-render physical models on white; protons are glossy copper-red balls, neutrons matte ivory balls, electrons small graphite beads; palette deep violet, copper, sea green.

## Cover and layout references

- [Cover art](cover-art.png): [p_cover.txt](p_cover.txt). Violet shelves, a sea-green binding-energy ribbon and a half-translucent nucleus, with the top 42% left empty for the title.
- [Single-column reference](single-column-reference.png): [p_single.txt](p_single.txt)
- [Two-column reference](two-column-reference.png): [p_double.txt](p_double.txt)

## Figure sheets (2×2)

- [fig-sheet-A.png](fig-sheet-A.png) · [p_A.txt](p_A.txt): Thomson's plum pudding (`w-thomson`), the gold-foil experiment (`w-foil`), a nucleus inside a glass atom (`w-scale`), an electron wave longer than the nucleus (`x-electron`).
- [fig-sheet-B.png](fig-sheet-B.png) · [p_B.txt](p_B.txt): water drop and nucleus (`w-drop`), interior and surface nucleons (`x-surface`), proton–proton repulsion across a nucleus (`x-coulomb`), proton and neutron shelves (`w-asym`).
- [fig-sheet-C.png](fig-sheet-C.png) · [p_C.txt](p_C.txt): a spinning charged ball with its moment (`x-moment`), prolate, spherical and oblate shapes (`w-shapes`), space inversion (`w-parity`), two identical balls changing places (`x-exchange`).
- [fig-sheet-D.png](fig-sheet-D.png) · [p_D.txt](p_D.txt): a ball tossed between two nucleons (`w-throw`), a nucleon in a pion cloud (`x-pion`), saturation (`x-saturation`). Cell 3 (a potential landscape) is not used; the potential is drawn exactly in `plots.py`.
- [fig-sheet-E.png](fig-sheet-E.png) · [p_E.txt](p_E.txt): shelves with gaps (`w-shelves`), Pauli-blocked theatre seats (`w-pauli`), spin parallel and antiparallel to the orbit (`w-spinorbit`). Cell 3 is not used: it paired a proton with a neutron.

## Definition cue sheets (3×3)

- [fig-cues-K1.png](fig-cues-K1.png) · [p_K1.txt](p_K1.txt): proton–electron hypothesis, proton–neutron hypothesis, Z/A/N, isotopes, isobars (A = 7), isotones (N = 4), mirror nuclei, closest approach, nuclear radius. The isotope, isobar and isotone cells were counted ball by ball.
- [fig-cues-K2.png](fig-cues-K2.png) · [p_K2.txt](p_K2.txt): electron volt, nuclear spin, parity, boson, fermion, magnetic moment, magneton, quadrupole moment, nuclear shapes.
- [fig-cues-K3.png](fig-cues-K3.png) · [p_K3.txt](p_K3.txt): short range, charge independence, saturation, exchange force, pions, liquid drop model, volume, surface and Coulomb energies.
- [fig-cues-K4.png](fig-cues-K4.png) · [p_K4.txt](p_K4.txt): asymmetry, pairing, mass formula, most stable isobar (also `x-ho`), line of stability, magic numbers, doubly magic, shell model, mean potential.
- [fig-cues-K5.png](fig-cues-K5.png) · [p_K5.txt](p_K5.txt): spin–orbit coupling, configuration, unpaired nucleons (also `x-pairing`), Pauli blocking. Cells 5–9 are blank.
- [fig-cues-K6.png](fig-cues-K6.png) · [p_K6.txt](p_K6.txt): one cue per form, added with the GATE week 2 rules: even–even, odd-A and odd–odd nuclei (pairs counted ball by ball), prolate, oblate, spin parallel and antiparallel to the orbit, even and odd parity. All nine cells checked.

## Reused

- `../../day2/textbook-designs/fig-cues-N1.png` and `fig-sheet-Q.png`: binding-energy cues and the balance pictures of readings 4–7.
