# Day 2 design prompts

All images were generated with the built-in GPT Image tool through `codex exec`, one job per sheet, run in parallel. No image contains text. Labels are typeset by the builder from [figlabels.py](../figlabels.py).

## Cover and layout references

- [Cover art](cover-art.png): glass cube with a glowing saffron dot and standing waves, a tapped copper coil with a capacitor, and teal and plum p–V curves, with an empty top for the title. Prompt: [p_cover.txt](p_cover.txt).
- [Single-column reference](single-column-reference.png). Prompt: [p_single.txt](p_single.txt).
- [Two-column reference](two-column-reference.png): fill the left column before the right. Prompt: [p_double.txt](p_double.txt).

Day 2 palette: deep teal headings, saffron rules and accents, plum hairlines. Questions sit in a pale-teal block with a saffron left edge. Navy, green and rust boxes mark prerequisites, methods and checks. Body type is Source Serif Pro and headings are Fira Sans.

## Figure sheets (2×2)

- [fig-sheet-A.png](fig-sheet-A.png): Nanoscience: infinite well with three standing waves; cube energy-level shelves; four density-of-states graphs; glass cube with axes. Prompt: [p_A.txt](p_A.txt).
- [fig-sheet-B.png](fig-sheet-B.png): CE amplifier: practical circuit; emitter bypass split; a.c. equivalent circuit; inverted input and output waves. Prompt: [p_B.txt](p_B.txt).
- [fig-sheet-C.png](fig-sheet-C.png): Load lines and decibels: d.c. line with Q; divider-bias circuit; d.c. and a.c. lines crossing at Q; doubling bars beside equal steps. Prompt: [p_C.txt](p_C.txt).
- [fig-sheet-D.png](fig-sheet-D.png): Multistage and feedback: three-stage cascade; frequency response with 0.707 line; feedback-divider amplifier; narrow and wide responses. Prompt: [p_D.txt](p_D.txt).
- [fig-sheet-E.png](fig-sheet-E.png): Oscillators and systems: LC tank and damped wave; Hartley oscillator; open, closed and isolated pans; engine cylinder cutaway. Prompt: [p_E.txt](p_E.txt).
- [fig-sheet-F.png](fig-sheet-F.png): Equilibrium and counting: two blocks reaching one temperature; sand grains versus a dropped weight; box of 100 coins; multiplicity bars. Prompt: [p_F.txt](p_F.txt).
- [fig-sheet-G.png](fig-sheet-G.png): Hydrostatic system; boxes in a heat bath; two p–V paths; rigid tank and free piston on flames. Prompt: [p_G.txt](p_G.txt).
- [fig-sheet-H.png](fig-sheet-H.png): Adiabatic and isothermal: insulated compression; adiabat between two isotherms; shaded isotherm area; isotherm and adiabat crossing. Prompt: [p_H.txt](p_H.txt).
- [fig-sheet-I.png](fig-sheet-I.png): Solids and liquids, dots: sealed mercury flask; pressure vessel and pump; dot in a glass cage; quantum-dot vials by size. Prompt: [p_I.txt](p_I.txt).

## Definition-cue sheets (3×3)

- [fig-cues-1.png](fig-cues-1.png). Prompt: [p_K1.txt](p_K1.txt).
- [fig-cues-2.png](fig-cues-2.png). Prompt: [p_K2.txt](p_K2.txt).
- [fig-cues-3.png](fig-cues-3.png). Prompt: [p_K3.txt](p_K3.txt).
- [fig-cues-4.png](fig-cues-4.png). Prompt: [p_K4.txt](p_K4.txt).
- [fig-cues-5.png](fig-cues-5.png). Prompt: [p_K5.txt](p_K5.txt).
- [fig-cues-6.png](fig-cues-6.png). Prompt: [p_K6.txt](p_K6.txt).
- [fig-cues-7.png](fig-cues-7.png). Prompt: [p_K7.txt](p_K7.txt).
- [fig-cues-8.png](fig-cues-8.png). Prompt: [p_K8.txt](p_K8.txt).

Cell 1 of cue sheet 3 drew curved lines where straight a.c. and d.c. load lines were asked for. Cell 3 of cue sheet 8 drew one slope instead of two. Neither is used. The `acload` and `slopes` cues reuse sheet C panel 3 and sheet H panel 4.

Every sheet prompt shares one style block: 3D clay-render physical models, chunky rod axes, glossy ribbon curves, real-looking components, wide gutters, and no text. Each scene gives exact geometry: counts, order, relative heights, and which curve is steeper.
