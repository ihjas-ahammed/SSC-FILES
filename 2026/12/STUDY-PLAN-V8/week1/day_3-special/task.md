# Week 1, Day 3 special: sources, illustrations and build

## Local sources

The [day index](index.md) explains why there are model questions in place of PYQs and gives every answer check.

| Use | Source | Pages |
| --- | --- | --- |
| Background: Thomson scattering, atomic scattering factor, Bragg's law, diffraction from samples, structure factor, size broadening and the Scherrer equation, the powder diffractometer | Kulkarni, *Nanotechnology: Principles and Practices* (`TEXTBOOKS/`), §§7.5.1–7.5.7 | printed pp. 167–178 |
| Syllabus position | [Nanoscience syllabus](../../sem6-physics/nanoscience%20and%20technology/syllabus.pdf) | Module IV units 20–21 (Book 2 §§7.5.1, 7.5.4, 7.5.6) |
| PYQ search | `pyq/phy/*/*.html`, `phy/*/module1.md` | no match for "Rietveld" or "Williamson" |

## Method sources (not in the local textbooks)

- H. M. Rietveld, *J. Appl. Cryst.* 2 (1969) 65–71: whole-pattern least-squares refinement.
- R. A. Young (ed.), *The Rietveld Method* (IUCr/OUP, 1993): the calculated-intensity expression, profile functions, agreement indices and refinement strategy.
- G. Caglioti, A. Paoletti and F. P. Ricci, *Nucl. Instrum.* 3 (1958) 223: $H^2=U\tan^2\theta+V\tan\theta+W$.
- R. J. Hill and C. J. Howard, *J. Appl. Cryst.* 20 (1987) 467: $W_p=s_p(ZMV)_p/\sum s_i(ZMV)_i$.
- G. K. Williamson and W. H. Hall, *Acta Metall.* 1 (1953) 22–31: separation of size and strain broadening.
- B. D. Cullity, *Elements of X-ray Diffraction*: the size-broadening argument (half the base spread taken as the FWHM) and the strain-broadening derivation.

These were not opened during this run; the readings use their standard, widely taught results. Anatase and rutile cell constants are standard values ($a=3.785$, $c=9.514$ Å; $a=4.594$, $c=2.959$ Å).

## Illustrations

- New for this day, all made with GPT Image through `codex exec`, one job per image, run in parallel: two 2×2 sheets (`fig-sheet-A`, `fig-sheet-B`), two 3×3 cue sheets (`fig-cues-K1`, `fig-cues-K2`), the cover and two layout references. Prompts: [prompts.md](textbook-designs/prompts.md). Every panel was checked before use.
- [figlabels.py](figlabels.py) maps each `@ cue`, `@ example` and `@ wide` name to a panel and holds the typeset labels; `witerate` uses a tighter crop box. Labels were placed on 0.1-step grid previews and checked on the rendered pages.
- [plots.py](plots.py) draws the exact figures with TikZ/pgfplots from the reading's own numbers: Bragg geometry, the diffractometer, the fcc cell, Gaussian/Lorentzian/pseudo-Voigt shapes, the Caglioti curve, the zero shift, the Rietveld plot (synthetic fcc pattern with Poisson noise), the strain-broadened peak, size against strain width, and the CeO$_2$ Williamson–Hall plot. These are the figures a student may need to redraw.
- [Definition cue sheets](textbook-designs/definition-cues.pdf): 18 bolded terms, one picture each.

## Design

Palette: burgundy headings and question bar, warm-sand rules and question tint, teal labels and header rule. Body type XCharter, headings Archivo. Day 3 used pine green, amber and slate blue with Libertinus Serif and Inter.

## Build

Run `python -B build_textbooks.py` inside this folder. It needs XeLaTeX with pgfplots, circuitikz, booktabs, colortbl, adjustbox, XCharter and Archivo, and the Python packages mistune 3, PyMuPDF, Pillow and NumPy. It stops unless there are 4 model questions matching the reading headers, 4 practice items per model question, and a drawing for every figure. Each model question must appear once in each PDF.

Builder changes from Day 3: model questions are read from `readings.md` (`@ question ID kind | text`) instead of exam HTML; long tables wrap their text columns; schematics keep their natural size and shrink only to fit; in the two-column edition, line-drawing examples sit above their text in one unbreakable block; in the single-column edition each reading starts on a new page.
