# Day 1 design prompts

Generated with the built-in GPT Image tool. The two interior images guided the typesetting. The cover artwork is used in both PDF editions.

## Cover

Scientific editorial illustration, portrait A4 proportions, premium university physics study workbook cover artwork. No text, numbers, letters, glyphs or labeling. Warm ivory background, pale sage, ultramarine blue and tiny rust accents. Upper 43 percent entirely warm ivory and empty for typeset title. Lower half: three motifs integrated into one coherent screenprinted composition: a decaying blue wave crossing a shaded finite barrier, a thin transistor-circuit motif and pressure-volume curves with translucent area fill. Abstract cover artwork, distinct from a technical diagram. Crisp ink, restrained color, flat full bleed, no shadow or mockup.

[Cover artwork](cover-art.png)

## Single-column reference

One straight-on full portrait A4 printed-page design reference, single column, for a university physics student textbook. Ivory-white paper, ultramarine heading, dark near-black serif body, rust accent, thin crisp green rules. A refined editorial educational page. Title 'Bias and the load line', small source caption, a shaded previous-year question block, compact readable prose, with a simple schematic line graphic adjacent to a worked example, and a quiet numbered practice panel. Comfortable 15mm margins. No mockup, perspective, branding or shadows. The example content is placeholder for layout reference.

[Single-column reference](single-column-reference.png)

## Two-column reference

One front-on portrait A4 printed-page design reference, two narrow balanced columns separated by a thin rule, for university physics. Ivory-white paper, ultramarine chapter title spanning columns, dark serif text, restrained rust highlights, sage-blue rules. Title 'Work and the first law'. In the left column a shallow tinted exam question block and a p–V plot beside a term. In the right column a clean worked example and numbered practice panel. Comfortable 15mm margins. Crisp technical book typographic layout. No perspective, shadows, or mockup. The example content is placeholder for layout reference.

[Two-column reference](two-column-reference.png)

## Teaching figures

The readings use vector plots and schematics drawn from the stated equations and circuit relationships. The exam circuit for D 10684 Q.15 comes directly from the local paper. [Definition cue sheets](definition-cues.pdf)


## Day 1 revision · 2×2 teaching sheet

Generated with the built-in GPT Image tool. The four crops are included in both textbook editions.

Scientific-educational image asset for a university physics textbook. Create one square 2×2 teaching illustration contact sheet, exactly four separate flat editorial cutaways, one centered in each equal-size quadrant, with wide clean white horizontal and vertical gutters so each quadrant can be cropped. White or near-white background. Denim blue and muted terracotta details, slate linework, restrained cel shading, textbook clarity, generous padding within each quadrant. No letters, text, numerals, arrows, graphs, labels, or page headings. Top left: side view of one sharp metallic scanning tunnelling microscope tip hovering above a flat dark metallic sample surface, with a very narrow visibly empty gap, no contact and no arc. Top right: cutaway of a simple parallel-plate capacitor, exactly two flat parallel blue metal plates, a thin terracotta dielectric slab between them, and one wire leading away from each plate in opposite directions, no wires bridging the gap. Bottom left: a clear vertical cylinder containing air with a snug freely sliding horizontal piston, rod above it, and three small flat weights stacked on the rod platform, cutaway view showing the sealed gas chamber below the piston. Bottom right: a small sealed glass vial immersed in an open beaker of blue water, clear cap and clear vial, no tubes, thin white intact glass wall separating vial contents from water, illustrating a rigid closed sample in thermal contact with a surrounding bath. Do not merge concepts across quadrants. Flat-on instructional illustration, no extra apparatus.

- Top left · Tunnelling tip gap in Potential steps and tunnelling.
- Top right · Capacitor plates and dielectric in Transistor action and faithful amplification.
- Bottom left · Incrementally weighted piston in Thermal equilibrium and quasistatic change.
- Bottom right · Sealed vial and water bath in Ensembles and reservoirs.

[Generated teaching sheet](teaching-sheet.png)


## Day 1 rebuild from review.md (2026-12-07)

Both images were generated through Codex's built-in GPT Image tool. [STM 3D render](stm-3d.png) is placed beside the scanning tunnelling microscope passage. [Teaching sheet 2](teaching-sheet-2.png) supplies four crops: NPN electron flow, water wave at a step, wave fading inside a wall, and a valve-and-pipe analogy for base control. The labelled step, matching, barrier, STM, NPN, common-emitter, waveform, bias, and leakage figures are exact vectors in `day1_diagrams.py` (`WIDE`).

STM prompt: clay-style 3D close-up of a sharp metal tip above a lattice of blue spheres with a visible gap and a dotted electron stream; no text or labels.

Sheet 2 prompt: 2×2 flat editorial sheet with wide gutters and no text: NPN cutaway with electron dots crossing a thin base, water wave on a raised channel step, wave fading in a thin wall, and a thin control pipe opening a valve in a thick pipe.

## Figure sheets A–G (2026-12-07)

All former vector figures were redrawn as GPT Image 2×2 sheets (`fig-sheet-A.png` to `fig-sheet-G.png`, prompts in `p_A.txt` to `p_G.txt`). The images contain no text. Labels and equations are typeset by the builder from `../figlabels.py`. Sheet G replaced the step-matching and NPN-arrow panels after review.

## Figure sheets A–F, 3D redo (2026-12-07)

The flat sheets looked like code, so all six were regenerated in a 3D clay-render physical-object style (prompts `p_A.txt` to `p_F.txt`). Sheet G was dropped: its match and NPN panels are now in A and B. Labels stay typeset in `../figlabels.py`.

## Definition-cue sheets K1–K4 (2026-12-07)

Four 3×3 GPT Image sheets (`fig-cues-1.png` to `fig-cues-4.png`, prompts `p_K1.txt` to `p_K4.txt`) give one picture per defined term paragraph, in the same 3D clay-render style, without text. They appear beside the definitions and in `definition-cues.pdf`.
