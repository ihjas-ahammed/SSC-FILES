# STUDY-PLAN-V8 Process Log

## Processes Completed & In Progress

### 1. Textbook Cutouts (`./sem6-physics/`)
- Verified and rebuilt all **24 module PDFs** (4 modules × 6 courses) from source textbooks in `C:\Users\user\Documents\GitHub\SSC-FILES\TEXTBOOKS\`.
- Verified via `verify_all_24.py`: valid page counts (>0), bookmarks/TOC, and metadata across all 24 PDFs.

### 2. PYQ Collection & Web Enrichment (`./pyq/phy/`)
- Indexed, hashed (MD5), and classified all PYQs from project root `C:\Users\user\Documents\GitHub\SSC-FILES\PYQ` (including visual inspection of scanned papers), copying **47** verified PDFs initially (originals in `/PYQ` left untouched).
- Searched and downloaded additional Calicut University, Applied Physics, Electronics, and affiliated college PYQs from public repositories (`scholar.uoc.ac.in`, `dspace.mccclt.ac.in`, `pmgc.ac.in`), splitting multi-paper UOC DSpace PDFs into standalone papers and deduplicating by MD5 hash and QP code.
- Populated **152 verified PYQ PDFs** across `./pyq/phy/<course_name>/`:
  - `electrical and photovoltaic devices`: 11 PDFs (`PHY5D01(1)`, `ELE6B16(b)`, `ELE5D03`)
  - `electronics ii`: 42 PDFs (`PHY5B09`, `PH5B12`, `APH6B14(EL1)`/`APY6B14(E1)`, `APH4C04`/`APY4C04`, `APH3C03`/`APY3C03`, `APH2C02`/`APY2C02`, `APH2CJ101`, `PHY2C02`/`PHY3C03`, `PHY1C04`, `PHY4E14`, `ELE3B04/3B05/3C05/4B06/5D02`)
  - `nanoscience and technology`: 12 PDFs (`PHY6B14(EL2)`/`PHY6B13(E2)` Nanoscience & Technology, `PHY5EJ302(1)`/`(2)` & `PHY6B13(E3)`/`PHY6B14(EL3)` Materials Science, PG `PHY4E11`)
  - `nuclear and particle physics`: 27 PDFs (`PHY6B12`, `PHY2MN102`, `PHY4C04`, PG `PHY3C10`)
  - `optoelectronics and semiconductor devices`: 40 PDFs (`PHY6B11`, `PHY5EJ301(1)`, `PHY3MN202`, `PHY2C02`/`PHY3C03`, `APH2CJ101`, `ELE6B16(a)`, PG `PHY4E13`/`4E14`/`4E21`/`3C11`/`4E17`)
  - `thermodynamics`: 20 PDFs (`PHY6B10`, `PHY1MN102`, `PHY1C01`/`PH1C01`)

### 3. PDF → Printable A4 HTML Conversion (`electronics ii`, `nanoscience and technology`, `thermodynamics`)
- Method documented in [`./pyq/phy/conversion.md`](./pyq/phy/conversion.md):
  - Exact A4 print CSS (`@page`, `.paper-page` per original page, `Turn over` and running headers).
  - Semantic verbatim transcription of extracted text and visually inspected scanned PNGs (`dpi=145`).
  - Equations rendered via **MathJax v3 (`tex-svg.js`)** + offline-safe HTML/Unicode notation; all circuit diagrams, logic gates, K-maps/tables, waveforms, and plots recreated as crisp **inline `<svg>`** / HTML `<table>`.
  - Verified round-trip back to A4 PDF (`html2pdf`) using headless Chrome (`chrome.exe --headless --disable-gpu --no-pdf-header-footer --user-data-dir=... --virtual-time-budget=3000 --print-to-pdf=...`) before deleting source `.pdf` files.
- **Status (Updated 2026-12-07)**:
  - **101/101** HTML files verified via headless Chrome `--print-to-pdf` (`0` failures across all converted courses; `73/74` prior + `27/27` Nuclear & Particle Physics exact page-count matches, with ID 14 `PHY1C01 Properties of Matter and Thermodynamics 2020.html` intentionally restoring missing Page 3 Section E).
  - All **101** source PDFs deleted after verification; storage across converted folders reduced from **82,954,082 bytes (79.11 MB)** to **1,102,479 bytes (1.05 MB)** (**98.7% saved**):
    - `electronics ii`: `42 .html`, `0 .pdf` (`489,767` bytes)
    - `nanoscience and technology`: `12 .html`, `0 .pdf` (`122,403` bytes)
    - `nuclear and particle physics`: `27 .html`, `0 .pdf` (`277,096` bytes; down from `26,827,949` bytes / `25.59 MB`, **99.0% saved** — includes verbatim transcription of misfiled `D 112401` in `PHY2MN102 Modern Physics and Nuclear Physics Nov 2024.html` containing `COP1MN101/COM1MN101` Fundamentals of Entrepreneurship)
    - `thermodynamics`: `20 .html`, `0 .pdf` (`213,213` bytes)
  - Remaining folders untouched as PDFs (ready for future conversion using `./pyq/phy/conversion.md`):
    - `electrical and photovoltaic devices`: `11 .pdf` (`6,452,161` bytes)
    - `optoelectronics and semiconductor devices`: `40 .pdf` (`30,700,035` bytes)

### 4. Module-to-PYQ Curriculum Mapping (`./phy/`)
- Created [`./phy/thermodynamics/module1.md`](./phy/thermodynamics/module1.md) following the `../STUDY-PLAN-GATE-V1/dec/stage1/<book>/chapter{N}.md` methodology (no future-module leakage into Modules 2–4 or later Kinetic Theory/Quantum Statistics).
- **Sources read and cross-mapped:**
  - Syllabus: `./sem6-physics/thermodynamics/thermodynamics.pdf` (Module I: Units 1–8)
  - Textbook cutout: `./sem6-physics/thermodynamics/thermodynamics-textbook-module-1.pdf` (27 pages; Blundell & Blundell `§§1.2–1.3`, `§1.4` partial, `§§2.1–2.2`, `§4.1`, `§4.2` partial, `§§11.1–11.3`, `§§12.1–12.4`, Exercises)
  - Module 1 notes cutout: `./sem6-physics/thermodynamics/thermodynamics-module-1.pdf` (58 pages; Plus-Two Toolkit `T1–T8`, Ch. 2–6 including `[extra]` `§§1.4, 4.2–4.6, 12.4`, Unique Solved Problems `1.1–1.12`)
  - PYQs: All **20** HTML papers in `./pyq/phy/thermodynamics/*.html` (8 `PHY6B10` 6th-sem papers + 12 `PH1C01`/`PHY1C01`/`PHY1MN102` 1st-sem papers).
- **Verified coverage & remaining gaps (`thermodynamics`):**
  - Mapped **127** PYQ entries solvable solely by Module 1 (+ Toolkit/General Physics prerequisites), plus **13** explicitly flagged borderline/multi-module questions.
  - Remaining Thermodynamics modules (`module2.md`–`module4.md`) not yet generated.
- Created [`./phy/electronics ii/module1.md`](./phy/electronics%20ii/module1.md) following the same methodology (no future-module leakage into Modules 2–4 `FETs`, `Op-Amps`, `Digital Electronics`).
- **Sources read and cross-mapped (`electronics ii`):**
  - Syllabus: `./sem6-physics/electronics ii/electronics-ii.pdf` (Module I: Units 1–5)
  - Textbook cutout: `./sem6-physics/electronics ii/electronics-ii-textbook-module-1.pdf` (177 pages; Mehta & Mehta Ch. 8 `§§8.1–8.25`, Ch. 9 `§§9.1–9.11`, Ch. 11 `§§11.1–11.17`, Ch. 12 `§§12.1–12.21`)
  - Module 1 notes cutout: `./sem6-physics/electronics ii/electronics-ii-module-1.pdf` (52 pages; Plus-Two Toolkit `T1–T8`, Ch. 2–5, Chapter 8/9/11/12 exercises & unique synthesis problems)
  - PYQs: All **42** HTML papers in `./pyq/phy/electronics ii/*.html` (11 5th/6th-sem papers + 13 1st/2nd/3rd-sem analog/devices/optics-electronics papers + 18 Op-Amp/Digital/M.Sc./Communication papers).
- **Verified coverage & remaining gaps (`electronics ii`):**
  - Mapped **127** PYQ entries across 23 papers containing Module-1-sole questions (and marked 19 non-Module-1 papers as `*None*`), plus **12** explicitly flagged borderline/multi-module questions.
  - Remaining Electronics II modules (`module2.md`–`module4.md`) not yet generated.
- Created [`./phy/nanoscience and technology/module1.md`](./phy/nanoscience%20and%20technology/module1.md) following the same methodology (no future-module leakage into Modules 2–5 `Nanostructures`, `Synthesis`, `Analysis Techniques`, `Applications` or `Materials Science`).
- **Sources read and cross-mapped (`nanoscience and technology`):**
  - Syllabus: `./sem6-physics/nanoscience and technology/nanoscience-and-technology.pdf` (Module I: Units 1–6)
  - Textbook cutout: `./sem6-physics/nanoscience and technology/nanoscience-and-technology-textbook-module-1.pdf` (43 pages; scanned Chattopadhyay & Banerjee Ch. 5 `§§5.1–5.3.6(i)` visually inspected via 7 PNG contact sheets + Kulkarni `§§1.5, 1.5.1–1.5.2`)
  - PYQs: All **12** HTML papers in `./pyq/phy/nanoscience and technology/*.html` (2 `Nanoscience and Technology` papers + 10 `Materials Science` papers).
- **Verified coverage & remaining gaps (`nanoscience and technology`):**
  - Mapped **11** PYQ entries across the 2 `Nanoscience and Technology` papers (and marked all 10 `Materials Science` papers as `*None*`), plus **6** explicitly flagged borderline/multi-module questions.
  - Added `./phy/nuclear and particle physics/module1.md` mapping **88** Module 1 PYQ entries across all **27** converted papers (**38** in 8 core `PHY6B12`/`APY6B13`/`APH6B12` papers, **20** in 12 `PHY2MN102`/`PHY4C04`/misfiled `COP1MN101` papers, and **30** in 7 `PHY3C10` M.Sc. papers), with explicit borderline scoping (Reference Book 3 Beiser `§§11.2–11.3` for Larmor frequency & $N$-$Z$ stability plot, `[extra]` `§§1.11–1.12`/`2.4`, and Modules 2–4/PG boundaries). Verified `88 == 88` summary-to-detail parity.
  - Remaining ungenerated maps: `nuclear and particle physics` `module2.md`–`module5.md`, `nanoscience and technology` `module2.md`–`module4.md`, and other courses (`electrical and photovoltaic devices`, `optoelectronics and semiconductor devices`).

### Last Run Log (2026-12-06)
- Verified and rebuilt 24 `./sem6-physics/` module PDFs (`verify_all_24.py`).
- Aggregated 152 PYQs into `./pyq/phy/` (47 from `../../../PYQ` + 105 deduplicated from `scholar.uoc.ac.in`, `dspace.mccclt.ac.in`, `pmgc.ac.in`).
- Documented A4 HTML + MathJax + SVG + Chrome `html2pdf` workflow in `./pyq/phy/conversion.md`.
- Converted 74 PYQs (`electronics ii`, `nanoscience and technology`, `thermodynamics`) to printable HTML, verified 74/74 via Chrome `--print-to-pdf`, and deleted the 74 source PDFs.
- Generated and validated [`./phy/thermodynamics/module1.md`](./phy/thermodynamics/module1.md) (127 Module-1 PYQ mappings across all 20 `./pyq/phy/thermodynamics/*.html` papers; Python structural and numerical verification passed).
- Generated and validated [`./phy/electronics ii/module1.md`](./phy/electronics%20ii/module1.md) (127 Module-1 PYQ mappings across all 42 `./pyq/phy/electronics ii/*.html` papers; Python structural verification passed).
- Generated and validated [`./phy/nanoscience and technology/module1.md`](./phy/nanoscience%20and%20technology/module1.md) (11 Module-1 PYQ mappings across all 12 `./pyq/phy/nanoscience and technology/*.html` papers; Python structural verification passed).

- **Module 1 Unexamined Topics Enrichment (Completed & Verified)**: Integrated all unexamined Module 1 syllabus/cutout topics directly into the most strongly connected PYQ question entries via `*(Connected Unexamined Module 1 Topic — ...)*` bullets (preserving 1-to-1 summary/detailed entry parity):
  - `phy/thermodynamics/module1.md`: 28 connected-topic insertions across `127/127` entries (verified).
  - `phy/electronics ii/module1.md`: 22 connected-topic insertions across `127/127` entries (verified).
  - `phy/nanoscience and technology/module1.md`: 11 connected-topic insertions across `11/11` entries (verified).

### Read-only review (2026-12-06)

- Read this file and the root repository `CLAUDE.md` (2 files). Both `Get-Content` commands succeeded.
- No project tests ran. The file counts and progress above were read from the log and remain unverified in this review.

### FYUG Week 1 Markdown setup (2026-12-06)

- Copied all 11 Markdown files from `../STUDY-PLAN-GATE-V1/dec/stage1/week2/` into `./week1/`, preserving their relative paths across 3 folders.
- Adapted daily and review workflows, the Day 1 index and source map, and design prompts for CU-FYUGP Semester VI Physics. Linked the 3 available Module 1 question maps. The 4 GATE readings serve as format examples and reference their existing illustrations in the source folder.
- PowerShell checks matched the source and destination Markdown inventories, resolved 58 local links, and confirmed all 4 examples retained their original reading text. Day 1 FYUG question selection and PDF production remain pending.

### FYUG Week 1, Day 1 question index (2026-12-06)

- Filled `./week1/day1/index.md` with the first 2 Nanoscience and Technology, first 30 Electronics II, and first 30 Thermodynamics questions in their Module 1 map order, for 62 questions total.
- Matched all 62 unique paper/question IDs and original pages to 8 local HTML papers. Verified all 16 index links. Checked the textbook references using PDF text extraction for Electronics II and Thermodynamics and rendered page inspection for the scanned Nanoscience cutout.
- Added concept and exercise pointers and selected answer checks. FYUG reading notes, illustrations, and textbook editions remain pending.

### FYUG Week 1, Day 1 textbook PDFs (2026-12-06)

- Built `./week1/day1/day1_textbook.pdf` (15 A4 pages, 715,108 bytes) and `./week1/day1/day1_textbook_adapt.pdf` (14 A4 pages, 717,607 bytes). Both contain the 62 indexed past questions across 12 topic readings, 12 illustrated worked examples, and 24 original practice problems.
- Added 9 files across the day folder and its design subfolder: two textbooks, editable reading notes, two Python build sources, three generated design images, and a two-page definition cue PDF. Linked the editions, prompts, and figure sources from the Day 1 Markdown.
- XeLaTeX builds completed with no overfull box or missing-character diagnostics. Rendered and inspected both editions. Matched all 62 paper/question/page references in each PDF and verified 13 bookmarks, 12 contents links, and the circuit and cross-page subparts of D 10684 Q.15. The two student editions share the same readings and practice.

### FYUG create-day workflow and Day 1 revision (2026-12-06)

- Updated `week1/task_createday.md` to require left-column-first flow, labeled color cues, a GPT Image 2×2 teaching sheet when illustrations help, a question-by-question reading audit, and Electronics I prerequisite coverage for Electronics II.
- Revised all 12 readings and documented local Electronics I sources for transistor action, biasing, circuit laws, and component behavior. Added 1 raster sheet with 4 verified crops placed in both editions: the tunnelling gap, capacitor plates, weighted piston, and sealed vial in a bath.
- Rebuilt the single-column PDF (17 A4 pages, 809,125 bytes) and two-column PDF (12 A4 pages, 807,235 bytes). Checked all 62 question references, 24 practice items, 5 Electronics I prerequisite panels, 4 teaching image crops, and 13 bookmarks per edition. XeLaTeX reported no overfull boxes or missing characters. Rendered both editions and checked compact PDF text order left-to-right by column. Checked numerical practice methods and verified the local source and design links.

### Parent Git ignore rule (2026-12-06)

- Added `2026/12/.gitignore` with a blanket ignore rule for untracked content beneath `2026/12` and an exception for the ignore file itself. Verified the rule against workspace and sibling paths and checked that the existing December deployment script is still tracked.
- Committed only that file in `cc8f5bfc` and pushed to `origin/main`. Verified the remote main tip matched the local commit. This workspace log remains local under the new ignore rule.

### December assets and generated-file ignore rules (2026-12-06)

- Replaced the blanket parent ignore rule with targeted rules for build caches, LaTeX intermediates, and the generated GATE booklet browser preview. Retained the editable review HTML, exam source HTML, scripts, illustrations, and PDFs.
- Verified 257 eligible additions under `2026/12`, including 154 PDFs that open with positive page counts. Restored 32 PDF reference files using matching copies already in the repository.

### FYUG Week 1, Day 1 rebuild from `week1/day1/review.md` (2026-12-07)

- Installed TeX Live (xetex and font packages) via pacman, with Python deps in a scratch venv outside the repo. The builder now falls back to Liberation Serif/Sans when Georgia/Arial are missing.
- Rewrote the readings "Potential steps and tunnelling" (ψ/ψ′ matching, step R and T from probability currents, three-region barrier and exact T, STM section) and "Transistor action and faithful amplification" (NPN structure and regions, α/β definitions, common-emitter walk-through, bias, coupling capacitor, I_CBO leakage derivation). Added practice item 3 to each.
- Added 9 labelled vector figures (`WIDE` in `day1_diagrams.py`, `@ wide` in `readings.md`), one GPT Image STM render and a second GPT Image 2×2 sheet (4 crops), via Codex. Builder gained `@ wide`, level-4 headings, and `needspace`.
- Rebuilt `day1_textbook.pdf` (23 pages) and `day1_textbook_adapt.pdf` (15 pages); both pass the builder's checks (62 question markers, 13 bookmarks, no missing characters). Spot-checked pages 1–7 of each visually.
- Gaps: the other 9 readings have not yet had the review's "introduce each term where it first appears" pass. The new bolded terms have no 3×3 definition cue crops. The `definition-cues.pdf` and two-column pages beyond p. 7 were not re-inspected.

### FYUG Day 1 figures redone with GPT Image (2026-12-07)

- Replaced all 28 code-drawn figures (9 wide + 19 cue/example) with 7 GPT Image 2×2 sheets generated in parallel via Codex (`textbook-designs/fig-sheet-A..G.png`, prompts `p_A..G.txt`). `figlabels.py` maps each figure to a panel and holds typeset LaTeX labels, overlaid with TikZ so fractions, subscripts and primes are real math. `day1_diagrams.py` is no longer used by the builder.
- Panels reviewed visually; sheet G regenerated the step-matching curve and the NPN current arrows. Rebuilt `day1_textbook.pdf` (28 pages) and `day1_textbook_adapt.pdf` (16 pages); 62 questions and 13 bookmarks verified. Equations checked on rendered pages 3–8 and 9–15. Remaining overfull boxes are ≤2.5 pt in the two-column edition.
- Updated `week1/task_createday.md` with the figure workflow (sheets, no image text, overlay labels, exact geometry prompts) and the teach-from-scratch order.
- Gaps: label positions were set from grid previews and spot-checked, not every panel at print size; the other 9 readings still need the first-appearance term pass.

### FYUG Day 1: derivations written out, figures redone in 3D (2026-12-07)

- Rewrote the derivations in `week1/day1/readings.md` as full displayed algebra (ψ′ continuity by integrating across the step, step R and T from probability currents with the R+T=1 check, the complete three-region barrier solution to T=[1+V0² sinh²κd/4E(V0−E)]⁻¹, the I_CBO leakage relation, and the base-loop equation for I_B). Long displays are split with `gathered` so none overflows a two-column column.
- Regenerated sheets A–F in a 3D clay-render physical-object style via Codex GPT Image, reviewed every panel, reset all label coordinates in `figlabels.py` from grid previews (added a white label colour), and dropped sheet G.
- Rebuilt `day1_textbook.pdf` (30 pages) and `day1_textbook_adapt.pdf` (17 pages); 62 questions and 13 bookmarks verified; contact sheets of every page checked for blank pages. The two-column `Needspace` was disabled because it left a blank page in multicols. Overfull boxes remaining ≤2.5 pt.
- `week1/task_createday.md`: added a "Never follow make-review" rule, a derivations-written-out rule, and the 3D figure style. Gaps: label positions are checked on pages 3–12 at print size, not on every figure; the other 9 readings still lack the first-appearance term pass and full derivations.

### FYUG Day 1: all ten remaining readings completed (2026-12-07)

- Rewrote the other ten readings (bias and load lines, amplifier stages, negative feedback, oscillators, thermal equilibrium, ensembles, first law, heat capacities, slopes, adiabatic changes) with each term defined at first use and full displayed derivations: KVL load line and divider, Thevenin base loop, AC load, cascade and loaded gain, RC low cutoff, decibels, closed-loop gain with sensitivity, bandwidth and m = 1/A_f − 1/A, positive feedback and Barkhausen, series capacitance and resonance, three-section RC ladder by Cramer's rule (f0 = 1/(2πRC√6), gain 29), quasistatic weights, Boltzmann factor from a heat bath, W = ∫p dV, C_p − C_V = R, isotherm and adiabat slopes, pV^γ, TV^(γ−1), adiabatic work.
- Added 34 definition cues from four 3×3 GPT Image sheets (`fig-cues-1..4.png`) and regenerated `definition-cues.pdf`; every defined-term paragraph now has a picture. Long displays split so none overflows a column.
- Rebuilt `day1_textbook.pdf` (40 pages) and `day1_textbook_adapt.pdf` (22 pages); 62 questions and 13 bookmarks verified; thumbnails of every page checked for blank pages; overfull boxes ≤2.6 pt.
- No known content gaps. Not committed.

### FYUG Week 1, Day 2 built (2026-12-07)

- Created `week1/day2/` with `index.md`, `task.md`, `readings.md`, `figlabels.py`, `build_textbooks.py`, both editions, and `textbook-designs/`. Day 2 has map ranks 3–4 (Nanoscience), 31–60 (Electronics II) and 31–60 (Thermodynamics): 62 questions from 7 local HTML papers (C 20228, D 10246, D 30587, D 30198, C 20224, C 20658, C 40625).
- Wrote 15 readings with full derivations and 68 original practice items, 4 per Nanoscience question and 1 per other question. I checked every numerical practice answer and PYQ answer in Python and recorded the PYQ answers only in the index.
- Generated 9 GPT Image 2×2 figure sheets and 8 3×3 cue sheets through Codex, in 3D clay style with no text, plus new cover art and layout references. All 105 figure usages map to panels. Labels were placed on grid previews and fixed after a print-size check. Two cue cells were wrong and are unused; those cues reuse other panels.
- Built `day2_textbook.pdf` (61 pages) and `day2_textbook_adapt.pdf` (33 pages) in Source Serif Pro and Fira Sans with a teal, saffron and plum palette. Both have 62 questions, each once, and 16 bookmarks, with no overfull boxes, no missing characters and no blank pages. `definition-cues.pdf` has 13 pages.
- Builder changes from Day 1: it checks the practice count per reading and that every figure has a panel. It clips each picture's bounding box to the image, sets illustration text ragged-right, and converts exam SVGs with `rsvg-convert`; MuPDF garbled their anchored labels.
- Sources: the Mehta cutout §§8.4–12.12 and full-book Ch. 6–7 for Electronics I prerequisites, and Blundell plus Zemansky & Dittman (full book in `TEXTBOOKS/`) for the Thermodynamics wording. Zemansky's §3.6 copper example prints 4.08 J, but its own data give 0.0408 J. The index notes this.
- Gaps: the two-column edition was checked by thumbnails and a few full pages, not page by page. D 30587 Q.17 omits the feedback fraction, so the index cites Mehta Example 11.1 ($m_v=0.01$). Not committed.

### 2026-12-07: Nuclear & Particle Physics PYQ HTML Conversion & Module 1 Index
- **Done**: Converted all **27** PDFs in `./pyq/phy/nuclear and particle physics/` to printable A4 HTML (`277,096` bytes total), verified `27/27` page-count parity via headless Chrome `--print-to-pdf`, removed all `27` source PDFs (`26,827,949` bytes saved → **99.0%** reduction), and built [`./phy/nuclear and particle physics/module1.md`](./phy/nuclear%20and%20particle%20physics/module1.md).
- **Root/Source Findings**:
  - `PHY2MN102 Modern Physics and Nuclear Physics Nov 2024.pdf` (`D 112401`) was actually a misfiled `COP1MN101/COM1MN101: FUNDAMENTALS OF ENTREPRENEURSHIP` paper; transcribed verbatim to `.html` and marked `*None*` in `module1.md`.
  - `PHY3C10 (November 2021, D 11689)` Q.13 prints `Mass of 15N = 15.004890 u` (> `15O = 15.0030654 u`) and bare `m_p = 1.00727647 u`, yielding unphysical $\Delta E_c < 0$; `module1.md` flags the QP typo and solves with Book 1 `p. 93` values (`15.000108 u`, `M_H = 1.007825 u` → $\Delta E_c = 3.537\text{ MeV}$, $R = 3.42\text{ fm}$).
  - Reference Book 3 (`Concepts of Modern Physics`, Beiser `§§11.2–11.3`, `printed pp. 395–398` / `PDF pp. 409–412`) supplies **Larmor frequency** and the **$N$-vs-$Z$ stability plot**, neither present in Book 1 (`Mittal, Verma & Gupta Ch. 1–2`, where cutout `PDF p == printed p` `1:1`).
- **Verification & Remaining Gaps**: `88 == 88` summary-to-detail parity check passed on `module1.md` with all `27` files and `file://` links verified on disk. `module2.md`–`module5.md` not requested/generated yet; changes not committed.

### 2026-12-07: Day 1 and 2 moved to old drafts; smaller Day 2 built
- Moved `week1/day1` and `week1/day2` to `week1/old_drafts/` (user: too many questions to handle). Fixed their relative Markdown links and the Day 1 link in `week1/dayindex.md`.
- Built a new `week1/day2/` as section 2 of 5 of Module 1 for the four indexed courses (user choices: merge duplicate-like questions; section 1 allowed as background, section-1-only questions skipped). Section 2 = Nanoscience Unit 2, Electronics II Unit 2, Thermodynamics Units 3–4 (plus extra §§4.2–4.6), Nuclear Unit 3. Judgement calls are listed in `week1/day2/index.md`.
- **34 merged questions** from **84** paper questions (Nano 6, Electronics 11, Thermo 13, Nuclear 4) and **52** practice items (4 per merged Nano, 1 per other, including Nuclear).
- `day2_textbook.pdf` 49 pages, `day2_textbook_adapt.pdf` 26 pages (old Day 2: 61 and 33). Builder checks pass: each paper question printed once, practice counts, 16 bookmarks, no missing characters; no overfull boxes reported.
- New GPT Image assets: cover, 2 layout references, 4 2×2 sheets, 2 3×3 cue sheets; other panels reused from the old drafts. Transformer and direct-coupled boards were regenerated after a wiring error.
- Added a "Section-sized days" rule to `week1/task_createday.md`.
- Gaps: pages checked by thumbnails and figure crops, not read line by line at print size. Mittal §1.5.2 mislabels M−A as the mass defect (noted in the index). Not committed.

### 2026-12-07: Day 2 circuits redrawn and two-column wrapping fixed
- Replaced the 3D circuit and amplifier pictures with line diagrams (`week1/day2/schematics.py`, circuitikz): RC-, transformer- and direct-coupled amplifiers copying Mehta Figs 9.18, 9.24, 9.28, plus the STM, the cascade block diagram and the small coupling symbols. Direct coupling is now the textbook's three-stage npn–pnp–npn circuit, with its caption and working text updated.
- Two-column edition: text now wraps beside and under smaller pictures, ragged-right with fixed math spacing; thumbnail labels removed. Rewrote `figlabels.py` without the unused entries.
- Rebuilt: single-column 47 pages, two-column 25 pages (were 49 and 26). Builder checks pass. A text/image bounds check finds only the `0` and `L` axis labels sitting just under one picture.
- Gaps: graphs the student may need to sketch (frequency response, binding-energy and packing-fraction curves, potential step and barrier) are still rendered pictures. Not committed.
- Added a "Circuits and two-column layout" rule to `week1/task_createday.md`.

### 2026-12-07: Day 2 cut to two headings per course; rest noted for Day 3
- User rule: two headings per course per day. Day 2 now has 8 readings, **21 merged questions** from **51** paper questions and **39** practice items: Nanoscience unchanged; first two headings each for Electronics II (multistage/coupling capacitor, decibels), Thermodynamics (systems/equation of state, heat/walls/zeroth law) and Nuclear (mass defect/binding energy, binding-energy and density calculation).
- Rebuilt: single-column 31 pages, two-column 16 pages. Builder checks pass; no column ends on a stranded heading. Large pictures in the two-column edition are now 76% of the column width.
- Moved the other 7 readings, with their questions and answer checks, to `week1/day3/carried.md` and `carried-readings.md`. Day 3 is not built. The three coupled-amplifier circuits are in the carried Electronics headings.
- Rules recorded in `week1/task_createday.md` (day size; removed the old line that said circuits come from image sheets); updated the reading count in `week1/dayindex.md`. Not committed.

### 2026-12-08: Week 1, Day 3 built from the carried plan
- Built `week1/day3/` as planned in `day3/carried.md`: the six carried headings (Electronics II gain/response/bandwidth and RC-coupled amplifier; Thermodynamics temperature scale/reservoirs/isobaric and microstates/ensembles; Nuclear binding-energy curve and separation energies), plus two new Nanoscience headings for section 3 (Unit 3): "The quantum confinement effect" (excitons, reduced mass, exciton Bohr radius derived from the Bohr model, Eq. 5.88 with its first term derived, Table 5.2 blue shift) and "Electron confinement: wells, wires and dots" (Kulkarni §1.5, a derived size criterion $L_c=\sqrt{3h^2/8mk_BT}$, energy per class).
- **12 merged questions** from **32** paper questions; **18** practice items (4 per Nanoscience group, 1 per other group). New Nanoscience groups: A7 (C 20228 Q.22 + C 20663 Q.14) and A8 (C 20228 Q.19, a borderline map question, included as the Unit 3 electron-confinement classification). Judgement calls are in `day3/index.md`. All Nanoscience numbers were checked in Python.
- Added a CE-stage Electronics I background box and a binding-energy recap to the carried text. Moved the held Electronics heading (transformer and direct coupling, comparison: E4–E6) to `week1/day4/carried.md` and `carried-readings.md`. Day 4 is not built.
- New GPT Image assets via `codex exec`: cover, 2 layout references, 1 2×2 sheet (`fig-sheet-U`), 1 3×3 cue sheet (`fig-cues-N3`); all panels checked. Other figures reuse Day 2 sheets in place. New design: pine green, amber and slate blue, Libertinus Serif and Inter. Builder gained Markdown tables and a "—" map rank.
- `day3_textbook.pdf` 26 pages, `day3_textbook_adapt.pdf` 13 pages. Builder checks pass: each paper question printed once, practice counts, 9 bookmarks, no missing characters, no overfull boxes. Thumbnails of every page checked in both editions; pages 6, 8 and 11 checked at print size and two label collisions fixed.
- Gaps: not every page read line by line at print size. The single-column edition ends with a short last page (the end of the final reading). Python deps were in a scratch venv outside the repo. Not committed.

### 2026-12-10: Week 1, Day 3 special (Rietveld and Williamson–Hall) built
- User request: a special Day 3 textbook with only two topics, Rietveld refinement and Williamson–Hall analysis for XRD. Built in `week1/day_3-special/` (10 files plus `textbook-designs/` with 16 files). The regular Day 3 and the Day 4 plan are unchanged.
- No PYQ covers either topic (searched all `pyq/phy` HTML and `phy/*/module1.md`), and the local textbooks do not cover them. Each reading has 2 original model questions (essay and problem) and 8 practice items (4 per question, the Nanoscience rule): 4 model questions and 16 practice items in all. Background follows Kulkarni §§7.5.1–7.5.7; method sources are listed in `task.md` but were not opened. Syllabus link: Nanoscience Module IV units 20–21.
- Readings include full derivations: Gaussian $C_0=4\ln2$, least-squares scale factor and normal equations, $\chi^2=(R_{wp}/R_{\rm exp})^2$, weight fractions $W_p=s_p(ZMV)_p/\sum s_i(ZMV)_i$, Scherrer from the $m\pm1$ planes argument, $\beta_\varepsilon=4\varepsilon\tan\theta$, the W–H equation and the least-squares line. All worked examples, model answers and practice answers were checked in Python and recorded in `index.md` only.
- GPT Image via parallel `codex exec`: cover, 2 layout references, 2 2×2 sheets, 2 3×3 cue sheets (18 cue pictures); all panels checked. Ten exact figures drawn in pgfplots/TikZ (`plots.py`), including the Rietveld plot and the W–H plot. Design: burgundy, sand and teal with XCharter and Archivo.
- `day_3-special_textbook.pdf` 19 pages (828,019 bytes), `day_3-special_textbook_adapt.pdf` 11 pages (795,238 bytes), each with 3 bookmarks and each model question printed once; no overfull boxes or missing characters. All pages were checked on contact sheets, with the W–H page at print size; label overlaps, a split worked example and a one-item spillover page were fixed.
- Gaps: pages were not read line by line at print size. The method papers were not opened. Not committed.

### 2026-12-10: Read-only review
- Read this file (215 lines) and the root `CLAUDE.md` (18 lines). `week1/` has no `CLAUDE.md` of its own. No files besides this log were changed and no builds or tests ran.

### 2026-12-10: Week 1 study game (Days 2–3) hosted at /phy/week1
- Built a gamify-duo study game from `week1/day2/readings.md` and `week1/day3/readings.md` (the regular Day 3, not `day_3-special`) in `week1/game/`: `make_content.py` (source of truth) → `content.json` → `index.html` (159,286 bytes). 8 units, 149 concepts, and a 33-question exam bank (24 short, 7 paragraph, 2 essay), one entry per merged PYQ group in the Day 2 and Day 3 indexes. The bank texts were extracted from the local PYQ HTML. Saved-progress key `fyugPhyWeek1Quest.v1`: never change it or any concept id.
- Numerical answers were recomputed in Python against the readings. `validate.js` PASS with 0 warnings, and `smoke_test.py` PASS (Playwright in a scratch venv outside the repo). Light and dark screenshots of the path, lesson result and exam map were checked.
- `../deploy-december.sh` now stages `STUDY-PLAN-V8/week1/game/index.html` as `/phy/week1/`. Deployed to `flow-research-26`. https://flow-research-26.web.app/phy/week1/ returns 200 and is byte-identical to the build, and the other four site paths still return 200. The script's earlier uncommitted Miles changes were kept.
- Gaps: the game's questions have not been reviewed by the user. Day 4 and the Day 3 special are not in the game. Not committed.

### 2026-12-10: Week 1 game: theory reader, derivations and matching
- User request: put the adapt-edition theory, with its images, in the game, opened by tapping a unit title; add duofy-style match the following and step-by-step derivation modes; update the skill.
- New `week1/game/make_theory.py` cuts the 16 readings of `day2_textbook_adapt.pdf` and `day3_textbook_adapt.pdf` column by column, from each bookmark to the next. It writes 61 WebP slices (6,181 KB) to `game/theory/` and a manifest, `game/theory.json`. Contact sheets of the reading boundaries were checked.
- `make_content.py` maps the readings to the 8 units. It adds 20 step-by-step derivations, 19 of which are also offered as "Put in order", and 15 match sets, all written from the readings. Concept ids and the key are unchanged. `validate.js` passed with 0 warnings, and `smoke_test.py` passed in light and dark: theory opens and its images load, a derivation with one wrong pick, put in order, and match. The screenshots were checked.
- `../deploy-december.sh` now also copies `game/theory/`. The site was deployed to flow-research-26. `/phy/week1/` and two of the images are byte-identical to the build. All 12 Unit 8 images load on the live site, and the other four paths return 200.
- Skill (special-ai-skills `5a6abeb`): engine, build, validator, smoke test, content guide, research row R18 and the starter example. The full self-check passed, and the installed copy is synced.
- Gaps: the derivation and match content has not been reviewed by the user. Nothing is committed in SSC-FILES.

### 2026-12-10: Week 1 game images moved to GitHub raw and committed
- User request: save to GitHub, load the images from raw GitHub, commit and publish, keep the site small, and optimise the images.
- `game/make_theory.py` now renders at 2.4x and WebP quality 55: still 61 slices, 3,843 KB (was 6,181 KB). Palette quantisation was tried and rejected because it greyed out the coloured figures. `make_content.py` sets `config.imgBase` to the raw.githubusercontent.com folder of `game/`, so the page loads every image from GitHub.
- `../deploy-december.sh` no longer copies `game/theory/`, and the live `/phy/week1/theory/` paths now return 404. Committed `game/` (67 files) and the deploy script as `e710cdbb` and pushed to `origin/main`. Raw GitHub serves the images as `image/webp`, and a sample matched the local file byte for byte.
- `validate.js` passed and `smoke_test.py` passed. Deployed to flow-research-26: the live page is byte-identical to the build. All 61 images load in all 8 units' theory pages with no page errors, and the other four paths return 200.
- Skill (special-ai-skills `7339d03`): `config.imgBase` in build.py, the image settings in the content guide, and a smoke test that waits for remote images before the screenshot. The self-check passed, and the installed copy is synced.
- Not committed: the GATE-V1 week 2 edits and `week1/day_3-special/`, which this run did not touch.

### 2026-12-10: Week 1 game theory rebuilt as HTML with MathJax
- User request: build the theory from the TeX source instead of PDF images, as HTML with MathJax that works in light and dark themes.
- The `.tex` files are temporary build files. The source is each day's `readings.md` (Markdown with TeX). New `game/make_theory_html.py` imports each day's `build_textbooks.py`, so it reads the questions, figure panels, labels and circuitikz drawings exactly as the PDF builder does. Output: `theory_html.json` (16 readings, 127 KB of HTML) and `game/fig/` (95 WebP panels, 11 SVG circuits, 679 KB). The PDF slices were 3.8 MB.
- Game engine (skill): readings appear on themed cards, and MathJax 4 is loaded when the reader first opens. Long equations wrap at full size. Labels sit over the pictures as HTML. Circuits invert in dark mode. The reader's `.eq` class clashed with the exam map's `.eq` class and shrank equations to 0–47%; every reading class now uses an `r-` prefix. Two more fixes: label math is wrapped in braces so it does not wrap, and side circuits were full width until a CSS rule was fixed.
- Checks: `validate.js` PASS (0 warnings) and `smoke_test.py` PASS, now including a MathJax check. 75 display equations rendered with 0 MathJax errors and no text overflow at 390 px. Light and dark screenshots were checked.
- Committed as `df56e90f` and pushed; deployed to flow-research-26. The live page is byte-identical to the build. All figures in all 8 units load from GitHub raw (SVG as `image/svg+xml`, WebP as `image/webp`) and no label wraps. The other four paths return 200.
- Skill: special-ai-skills `c6b6212`. Self-check PASS, installed copy synced.
- Left in place: the old PDF-slice files (`game/theory/`, `theory.json`, `make_theory.py`), now unused. They were not deleted because removing them needs approval on the computer, and the user was on the phone.

### 2026-12-10: Read-only review
- Read this file (249 lines) and the root `CLAUDE.md` (18 lines). `week1/` has no `CLAUDE.md` of its own. Only this log entry was added. No builds or tests ran.

### 2026-12-10: Week 1 Nuclear Module 1 special book built
- User request: build `nuclear_module1.pdf` in `week1/` by the day-textbook rules, "special". Taken to mean the whole of Nuclear and Particle Physics Module 1 (syllabus Units 1–7) in one book, so the two-headings-per-day limit is not applied. Outputs: `week1/nuclear_module1.pdf` (single column, 62 pages, 1,655,852 bytes) and `week1/nuclear_module1_adapt.pdf` (two columns, 29 pages, 1,602,730 bytes). Sources are in `week1/nuclear_module1/` (36 files, including `textbook-designs/`).
- All **88** mapped PYQs from 23 papers, merged into **39** groups across 17 readings, and **39** practice items (one per group). Readings 4–7 reuse the Day 2/Day 3 Nuclear text. Every derivation is written out (closest approach, $e^2/4\pi\varepsilon_0$, density, parity $P=\pm1$, exchange symmetry and Pauli, $\mu=(q/2m)\ell$, quadrupole expansion, saturation, Yukawa range, charged-sphere $\tfrac35$ and $Z(Z-1)$, asymmetry form, SEMF, mirror-nucleus mass difference, $Z_0$, oscillator capacity, $\vec\ell\cdot\vec s$ splitting).
- Every PYQ, practice and worked-example number was recomputed in Python. Answer checks are only in `nuclear_module1/index.md`. Textbook and QP problems found and noted there: the book's Ca-40 example has a pairing-sign slip (343.59 against the correct 347.9 MeV); the packing-fraction zero at 16 uses the old O scale; Eq. 2.11 needs $M_H$; $a_p$ is given as both 33.5 and 34; the D 11689 Q.13 ¹⁵N mass is a misprint; D 52341 Q.18 prints ²³¹Au. One practice item was moved from ⁵⁶Fe to ⁶²Ni because ⁵⁶Fe is part of D 51329 Q.14.
- GPT Image through parallel `codex exec`: cover, 2 layout references, 5 2×2 sheets and 5 3×3 cue sheets, all checked cell by cell. Panel E3 (a proton–neutron pair) and D3 are unused. Two Day 2 sheets (N1, Q) are reused. 20 exact TikZ/pgfplots figures are in `plots.py`, including the spin–orbit level scheme, whose closures are asserted against the magic numbers. The A = 64 mass parabolas use measured masses, because the book constants put ⁶⁴Cu below ⁶⁴Zn. Design: violet, copper and sea green, IBM Plex Serif/Sans. `definition-cues.pdf` has 7 pages.
- Builder checks pass in both editions: 39 merged / 88 paper questions, each paper marker printed once, practice counts, 18 bookmarks, 0 overfull boxes, no missing characters, no blank pages. Contact sheets of every page were checked in both editions, with about a dozen pages checked at print size. Label overlaps, a duplicated figure and a one-item last page were fixed.
- Gaps: not every page was read line by line at print size. Odd–odd spin rules (Nordheim) are left to the teacher because the textbook lacks them. The Larmor-frequency borderline questions are not included. Python deps were in a scratch venv outside the repo. Not committed.

### 2026-12-10: GATE week 2 create-day rules merged; Nuclear Module 1 book rebuilt with them
- User request: take the rules from the GATE create-day file (`../STUDY-PLAN-GATE-V1/dec/stage1/week2/task_createday.md`, updated 2026-12-10) into the FYUG rules and the book. Rewrote `week1/task_createday.md`: GATE-derived rules are marked *(from GATE week 2)*. Kept the FYUG practice counts, full derivations and the two-headings day size. Added: exam figures redrawn rather than cropped; expression boxes for stem data; worked examples as check questions with a Check answers block before Practice; example-first for abstract rules; first-use definitions; Just look boxes (≤ 6 lines); coloured bold by role; cue size 40–45 / 32–36 mm; one cue per form; a check question under every cue; the Codex image steps.
- Applied to `week1/nuclear_module1/`:
  - 135 check questions: one under each of 58 cues, plus 77 from the 26 examples. All 26 examples are now set-ups without solutions.
  - 17 Check answers blocks.
  - Six Just look boxes.
  - Nine data stems in expression boxes (new `stems.py`, wording as printed). None of the 88 questions has a figure.
  - New cue sheet `fig-cues-K6` (GPT Image via codex, all nine cells checked): even–even, odd-A and odd–odd nuclei, prolate, oblate, j = ℓ ± ½, even and odd parity.
  - The pion example moved from 1.4 to 1.2 fm: 1.4 fm gave the N23 PYQ answer. Reading 14 practice 2 moved from A = 64 to A = 100, because a new check covers A = 64.
- Builder:
  - New checks: answers equal checks, every cue and example has a check, and no "Worked example" is printed.
  - Bold is coloured by role.
  - Two-column fixes for problems that were already there:
    - Runs of wrapped cues had no break point and left half-empty pages.
    - Display formulas opened with an empty line.
    - Items 4–5 of the Reading 1 facts list were merged into item 3.
- Rebuilt: `nuclear_module1.pdf` 68 pages (1,769,919 bytes) and `nuclear_module1_adapt.pdf` 36 pages (1,719,913 bytes).
  - Builder checks pass in both editions: 39/88 questions, each paper marker once, 18 bookmarks.
  - No overfull boxes and no near-empty pages.
  - `definition-cues.pdf` regenerated.
- Checks:
  - Every numerical check answer was recomputed in Python; two answer lines were fixed so their arithmetic is exact.
  - A PDF scan found no PYQ answer values.
  - Contact sheets of all pages were checked in both editions, with about eight pages at print size.
- Gaps: not read line by line at print size. The single-column edition leaves part-pages where runs of cues end a reading. Not committed.

### 2026-12-11: Nuclear Module 1 book shows every question in full, dated by month and year
- User request: replace question paper codes with year and month in small type, and drop "Also asked" in this book because it is full module notes. Added both rules to `week1/task_createday.md` (the month-and-year label for all books; print-in-full for special books only; day books still merge).
- `week1/nuclear_module1/build_textbooks.py`: all 88 paper questions are printed as 83 numbered entries (identical wording once, with each date). The date comes from each paper's HTML title; code, question number and page stay in `index.md`. The cover and contents text no longer speak of merging; the reading subtitle no longer repeats the unit. Practice stays at 39.
- Rebuilt `nuclear_module1.pdf` (68 pages) and `nuclear_module1_adapt.pdf` (35 pages). Builder checks pass (88 date labels, no "Also asked", 18 bookmarks) with no overfull boxes. Pages 3-6 and 3-4 were checked visually, not the whole book. Day 2 and Day 3 books were not rebuilt. Not committed.


### 2026-12-11: Read-only review
- Read this file (291 lines) and the root `CLAUDE.md` (18 lines). Only this log entry was added. No builds or tests ran.

### 2026-12-11: Semester IV Physics syllabi & textbook cutouts (`./sem4-physics/`)
- Created `./sem4-physics/` with 4 B.Sc. Physics Honours Semester IV course folders copied from `../../../SYLLABUS/SEM4/PHY/`:
  - `electrodynamics i` (`ELECTRODYNAMICS_I.pdf`), `mechanics ii` (`PHY3CJ201_MECHANICS_-II.pdf`), `modern physics` (`MODERN_PHYSICS.pdf`), and `science communication` (`SCIENCE_COMMUNICATION.pdf`, Double Major VAC).
  - Note: `01_ED2_Syllabus.pdf` (Sem V Electrodynamics II) and the 3 B.Sc. Applied Physics Honours duplicates (`ELECTRODYNAMICS I.pdf`, `MECHANICS -II.pdf`, `MODERN PHYSICS.pdf`) in `SYLLABUS/SEM4/PHY/` were excluded.
- Copied available textbooks from `../../../TEXTBOOKS/` into each course's `books/` folder (`2` for Electrodynamics I, `6` for Mechanics II, `2` for Modern Physics, `0` for Science Communication).
- Built and verified **12 textbook module PDFs** (4 modules × 3 courses with available textbooks):
  - `electrodynamics i`: Griffiths Ch 1 (`42p`), Ch 2 (`48p`), Ch 5 (`42p`), and Murugeshan 10th Ed. Ch 6 (`6.6–6.8, 6.12–6.17`) + Ch 10 (`10.10–10.11`) (`26p`).
  - `mechanics ii`: Hamill Ch 10 (`10.1–10.9`, `30p`), Ch 11 (`11.1–11.4`, `26p`), Ch 13 (`13.1–13.6`, `16p`), Ch 15 (`15.1–15.6`, `18p`) — scanned PDF, boundaries verified visually via rendered PNGs.
  - `modern physics`: Krane 4th Ed. Ch 2 (`46p`), Ch 3 (`34p`), Ch 4 (`34p`), and Ch 6 (`30p`, corresponding to Indian Adaptation Ch 5 Rutherford–Bohr Model).
- Verification passed **12/12**: positive page counts, in-range TOC bookmarks, `Textbook Cutout (Verified)` metadata, and first/last page rendering.
- **Missing textbooks**: All 4 books for `science communication` (`LaTeX` Wikibooks, `LaTeX in 24 Hours` by Dilip Datta, `Effective Science Communication` by Illingworth & Allen, `Science Communication: A Practical Guide` MIT OCW) are missing from `TEXTBOOKS/`, so no module cutouts were built for it. Optional/practicals-only references also missing: *Electrodynamics Tutorials with Python Simulations* (Kouh & Kouh), Purcell, D C Pandey, H C Verma, Feynman Vol. 2, Morrison, Serway, and Harris.

### 2026-12-11: Repo-wide textbook check for `sem4-physics`
- Searched `../../../2024/`, `../../../2025/`, `../../../2026/`, and `../../../TEXTBOOKS/` for any missing `science communication` books (`LaTeX` Wikibooks, `LaTeX in 24 Hours` by Dilip Datta, `Effective Science Communication` by Illingworth & Allen, MIT OCW `Science Communication`) and optional Physics references (`Kouh`, `Purcell`, `Pandey`, `Verma`, `Feynman Vol. 2`, `Morrison`, `Serway`, `Harris`). None of these are in the repository.
- Confirmed `../../../2025/03/fy4-textbook-cutouts/` also only contains cutouts for the 3 Core in Major courses (`PHY4CJ203_Electrodynamics-I`, `PHY4CJ204_Mechanics-II`, `PHY4CJ205_Modern-Physics`).

### 2026-12-11: Removed `science communication` from `sem4-physics/`
- User confirmed only `electrodynamics i`, `mechanics ii`, and `modern physics` are needed. Removed `./sem4-physics/science communication/`; `./sem4-physics/` now holds the 3 Core in Major courses and all 12 verified textbook module cutouts.

### 2026-12-11: Semester IV Physics PYQs copied & converted (`./pyq-4/`)
- Copied **18** verified PYQ PDFs from `../../../PYQ/Physics/` into `./pyq-4/` across the 3 courses (`6` each in `electrodynamics i`, `mechanics ii`, `modern physics`) along with `conversion.md`.
- Converted all **18** papers to printable A4 HTML following `./pyq-4/conversion.md` (exact `.paper-page` pagination, MathJax v3 `tex-svg.js`, offline-safe HTML/Unicode math, verbatim transcription of the 2 scanned `PHY4B04` papers via rendered PNGs, and inline `<svg>` for `PHY2B02 Mechanics II Nov 2022.html` Q.16).
- Verified **18/18** exact page-count parity via headless Chromium (`--print-to-pdf` with `--virtual-time-budget=3000`), then deleted all **18** source PDFs:
  - Storage reduced from **5,280,517 bytes (5.04 MB)** to **185,153 bytes (180.8 KB)** (**96.5% saved**).

### 2026-12-11: Semester IV Module-1-to-PYQ Curriculum Mapping (`./phy-4/`)
- Created `module1.md` for all 3 Semester IV Physics courses in `./phy-4/` following the `./phy/` methodology (zero future-module leakage from Modules 2–4, explicit borderline scoping, connected unexamined Module 1 topics, and 1-to-1 summary-to-detail parity):
  - `./phy-4/electrodynamics i/module1.md`: **15** Module 1 (`Griffiths Ch. 1 §§1.1–1.4`) entries across 6 `./pyq-4/electrodynamics i/*.html` papers (`15 == 15` parity verified; `1` `file://` link verified).
  - `./phy-4/mechanics ii/module1.md`: **25** Module 1 (`Hamill Ch. 10 §§10.1–10.9`) entries across 6 `./pyq-4/mechanics ii/*.html` papers (`25 == 25` parity verified; `1` `file://` link verified).
  - `./phy-4/modern physics/module1.md`: **20** Module 1 (`Krane Ch. 2 §§2.1–2.9`) entries across 6 `./pyq-4/modern physics/*.html` papers (`20 == 20` parity verified; `1` `file://` link verified).
- Remaining modules (`module2.md`–`module4.md` for Semester IV) not requested/generated.

### 2026-12-11: Read-only review
- Read this file (327 lines) and the root `CLAUDE.md` (18 lines). Only this log entry was added. No builds or tests ran.

### 2026-12-11: Semester IV Week 1, Day 1 textbooks (`phy-study-4/week1/day1/`)
- User request: Day 1 textbooks for the three Semester IV courses, "just like ./week1", with only the first section of each module, and a copy of the Sem VI `task_createday.md`. Taken to mean section 1 of 5 of Module 1 per course: Electrodynamics I Unit 1 (Griffiths §§1.1.1–1.1.4), Mechanics II Units 1–2 (Hamill §§10.1–10.3, equal areas from §10.9), Modern Physics Units 1–2 (Krane §§2.1–2.2).
- Added `phy-study-4/week1/task_createday.md` (adapted Sem VI rules: courses, map and paper paths, 1 practice per merged question, original "Model question" for a heading with no PYQ, prerequisite courses) and `phy-study-4/week1/dayindex.md`.
- Day folder: `index.md`, `readings.md`, `models.py`, `figlabels.py`, `plots.py`, `build_textbooks.py`, `task.md`, both PDFs and `textbook-designs/` (21 files). Six readings, two per course: **13 merged questions** from **20 paper questions** in 9 local HTML papers plus **2 model questions** (Electrodynamics Unit 1 has one PYQ). Inertial-frame and Galilean questions from old PHY2B02 Mechanics papers are placed under Modern Physics. 13 practice items, 79 check questions with answers, full derivations (component dot/cross, BAC–CAB by components, central-force PE, $d\mathbf l/dt=0$, plane motion, polar acceleration, $l^2=-mr_0^3f(r_0)$, equal areas, $T^2\propto r^3$, Galilean transformation, both river times, M–M fringe shift).
- GPT Image via parallel `codex exec`: 3 2×2 sheets, 4 3×3 cue sheets, cover, 2 layout references; every cell checked. 17 exact TikZ figures in `plots.py`. Design: cobalt, coral, ochre, graphite and ivory; Cochineal and Montserrat.
- `day1_textbook.pdf` 32 pages (1,113,197 bytes), `day1_textbook_adapt.pdf` 19 pages (1,088,811 bytes). Builder checks pass in both: 13 merged / 20 paper questions, 20 month-year labels, 2 model labels, no paper codes, 7 bookmarks, no overfull boxes, no missing characters. Every practice and check number recomputed in Python; 52 local Markdown links resolve.
- Checked: contact sheets of every single-column page; about eight pages of both editions at print size (fixed a missing label set, nested math in a Just look box, duplicated "Watch out" headings, the question-date order, crowded parallelepiped and ellipse labels, an unreadable wind triangle).
- Gaps: two-column pages beyond those eight not checked at print size; the single-column edition has part-empty pages where readings end. C 43200 Q.16 keeps the paper's garbled wording (noted in the index). Python deps in a scratch venv outside the repo. Not committed.

### 2026-12-12: Create-day files moved up a level and synced with GATE
- User request: apply the GATE change (one create-day file per plan, Codex on Terra 6.1) here, keep the files in step, and share improvements both ways.
- Moved `week1/task_createday.md` to `task_createday.md`, and `phy-study-4/week1/task_createday.md` to `phy-study-4/task_createday.md`. Fixed the links in both `dayindex.md` files, `week1/nuclear_module1/index.md` and `phy-study-4/week1/day1/index.md`.
- Both now run `codex exec -m gpt-6.1-terra -c model_reasoning_effort="low"`. Added from GATE: per-section checks that never mention the exam question, at most three checks per setup, derive formula results, restate reused symbols, crop with alt text, solution format. Added a "Keep the create-day files in step" section.
- Added to the GATE file from here: never follow make-review, no text in GPT images (LaTeX labels), teach from scratch, solve-from-the-reading check, two-column rules.
- No day textbook was rebuilt and Codex was not run. Not committed.

### 2026-12-20: No check progress in textbooks; Thermodynamics Module 1 special book built
- User request: in the create-day rules, give no check-question progress in a textbook; then build the Thermodynamics Module 1 book.
- Create-day change, applied to all three files kept in step (`task_createday.md`, `phy-study-4/task_createday.md`, `../STUDY-PLAN-GATE-V1/dec/stage1/task_createday.md`): a new "No progress in a textbook" rule (print only "Check n"; no reading total, progress bar or book-wide count), "Use the progress bar and delayed answers" became "Use the delayed answers", and the render check now says no progress bar beside any check. The GATE file adds that progress belongs only to the web reader. The Nuclear builder never printed progress, so no book was rebuilt for this.
- Built `week1/thermodynamics_module1/` (9 files plus `textbook-designs/` with 11): `readings.md` (16 readings, Units 1–8), `index.md` (54 groups, 127 paper questions from 20 papers, answer checks and judgement calls), `figlabels.py`, `plots.py` (18 TikZ/pgfplots figures from $pV=$ const and $pV^\gamma=$ const), `stems.py` (4 expression-box stems), `build_textbooks.py` (adapted from the Nuclear builder: `.q-num-col` cells, dates from titles with admission years, `D 93829-B`/`D132542` codes, tall crops padded sideways), `task.md`.
- 172 check questions (73 cues, every example a check-yourself set-up), 16 Check answers blocks, 54 practice items, Just look boxes, summary cards and full derivations ($C_p-C_V=R$, $pV^\gamma$, $TV^{\gamma-1}$, adiabatic work two ways, isothermal work, slope ratio $\gamma$ for an ideal gas and for any substance, $E_T=p$, $E_{\rm ad}=\gamma p$, Boltzmann factor, exactness test).
- GPT Image via codex (gpt-6.1-terra, low): new `fig-cues-K1` (3×3), `fig-sheet-S1` (2×2), cover and two layout references, all cells checked. 81 pictures in all; the rest reuse old Day 1/Day 2 and Day 2 thermodynamics sheets. Design: crimson, mustard and olive; Erewhon and Chivo.
- Outputs: `week1/thermodynamics_module1.pdf` 63 pages (2,047,282 bytes), `week1/thermodynamics_module1_adapt.pdf` 38 pages (2,007,834 bytes), `definition-cues.pdf` 10 pages. Builder checks pass in both: 54 / 127 questions, 127 month-year labels, no "Also asked", 17 bookmarks, answers = checks per reading, no overfull boxes, no missing characters, no near-empty pages.
- Checks: contact sheets of every page in both editions; about eight pages and all p–V figures at print size. Fixed tall cue crops, a two-line spill-over page, label collisions in the slope and adiabat figures, a wrong Watch out ($nR(T_f-T_i)$ is the isobaric work by the gas). Every numerical check answer recomputed in Python. A PDF scan for PYQ answer values found only the question's own data and coincidences; two coincident values (249 J, 360 K) were changed.
- Judgement calls in the index: D 140214 Q.14 path taken as isothermal (straight line also given); D 22286 Q.27 per mole; D 32383 Q.18 missing "1 atm"; D 53687 Q.19 missing $1/(\gamma-1)$ printed as in the paper; D 12653 Q.17 "lg" printed as "1 g". Borderline multi-module questions excluded.
- Gaps: not read line by line at print size; equipartition is stated, not derived (teacher note). Python deps in a scratch venv outside the repo. Not committed.

### 2026-12-20: Semester IV Week 1, Day 2 built (`phy-study-4/week1/day2/`)
- User request: "Build Day 2 of Physics sem 4". Section 2 of Module 1, two headings per course: Electrodynamics I Unit 2 (Griffiths §§1.2.1–1.2.5: derivatives, gradient, del; divergence and curl), Mechanics II Unit 3 (Kleppner & Kolenkow §9.2 two-body reduction, because Hamill §10.4 keeps the Sun fixed; Hamill §10.4 polar equations of motion), Modern Physics Unit 3 (Krane §§2.3–2.4: postulates and time dilation; length contraction).
- **10 merged questions** from **11 paper questions** in 6 local HTML papers plus **1 model question** (MM8; the polar-equations heading has no PYQ). C 43200 Q.1 (Lorentz contraction, old PHY2B02 paper, map rank "—") is merged with D 143640 Q.2. Judgement calls (D 143638 Q.11 prints $-28y$, unlike Griffiths 1.12; curl-less field taught without Stokes) are in `day2/index.md`.
- Six readings with full derivations (grad from $dT$, stationary points, $\nabla r=\hat{\mathbf r}$, divergence and curl by components, two-body to one-body with $\mu$, polar Newton and Lagrange equations with constant $l$, light-clock time dilation, the along-the-motion clock giving $L=L_0\sqrt{1-u^2/c^2}$, the tilted rod). 96 check questions (36 cues, 20 check-yourself examples), 20 delayed Check answers blocks (each topic's answers at the end of the next topic, the last after Practice), 10 practice items, 9 See it boxes, 6 summary cards, 4 Just look boxes. All numbers recomputed in Python; answers to PYQs are only in the index.
- GPT Image via `codex exec -m gpt-6.1-terra` (low): sheets A–D, fix-up sheet F and single cue G (replacing wrong K3/K4 cells), cue sheets K1–K4, cover and two layout references; every cell checked. 19 TikZ/pgfplots figures in `plots.py` (Figs 1.17–1.19, computed contour map, two-body vectors, polar unit vectors, light clocks Figs 2.8–2.10, Fig. 2.11, tilted rod, Lorentz factor). Design: petrol teal, raspberry, saffron; Spectral and Alegreya Sans.
- Builder (from Day 1): delayed multi-block answer check, See it boxes, `@ card` summary cards, list `start`, hard line breaks, Greek-in-text fallback (`newunicodechar`).
- `day2_textbook.pdf` 36 pages (1,871,247 bytes), `day2_textbook_adapt.pdf` 22 pages (1,860,631 bytes), `definition-cues.pdf` 5 pages. Builder checks pass in both: 10/11 questions, 11 month-year labels, 1 model label, no paper codes, 7 bookmarks, no overfull boxes, no missing characters. Contact sheets of every page in both editions checked; about six pages at print size. Fixed: a duplicated "See it" label, straight quotes printing as closing quotes, a wrong size estimate (a 100 m rocket at 11.2 km/s shrinks by $7\times10^{-8}$ m, not "two atomic diameters"), overlapping figure labels.
- Added `day3/carried.md` (Electrodynamics product rules and second derivatives with D 31828 Q.1, Q.13 and D 12039 Q.13; Modern Physics velocity addition and relativistic Doppler with D 143640 Q.11) and the Day 2 line in `phy-study-4/week1/dayindex.md`. Day 3 is not built.
- Gaps: not read line by line at print size; the pictures carry no overlaid labels (none needed text). Python deps in a scratch venv outside the repo. Not committed.

### 2026-12-20: Thermodynamics Module 1 interactive reader at /physics/thermodynamics/module-1/
- User request: an interactive version of the Thermodynamics Module 1 book on flow-research-26, by the create-day rules; checks may be MCQs, but the practice problems are asked as written, with MCQs that help evaluate the answer shown only after an Evaluate button at the end.
- New `week1/thermodynamics_module1/web/`: `quiz.md` (options for all 172 checks; 2–5 self-check MCQs and a model answer for each of the 54 practice problems, 160 self-checks in all, numbers checked in Python), `make_figures.py` (99 figures rendered with the book builder's own crops, LaTeX labels and TikZ; 18 are vector drawings), `build_reader.py` (GATE Week 2 review renderer patched from here; GATE pages unchanged), `reader_day.js` (GATE Week 3 Day 4 script, graphs removed, two-stage practice added), `reader.css`, `test_reader.js`, `textbook-designs/` (GPT Image `web-phone.png`, `web-desktop.png` via codex gpt-6.1-terra low, and the book's cover art). Output `reader/` (index.html 3.21 MB, manifest, sw.js, own crimson/mustard p–V logo and icons). Storage key `fyug_thermo_m1_v1`, cloud path `fyug_thermo_module1`.
- Page: 16 readings, 90 topics, 127 past-paper questions in 118 entries printed in full with month-year dates and no answer, 73 cues, 23 wide figures, 37 example set-ups, Just look and Method/Watch out/Background boxes, MCQ checks evaluated per topic. Practice: problem + saved answer box → Evaluate opens self-check MCQs → second Evaluate grades them, lists wrong ones in full and opens the model answers.
- `test_reader.js` PASS locally and against the live link, at 390 px / 1366 px, light and dark: every check and self-check answered (one wrong, one blank on purpose), scores, unanswered list, wrong cards, hidden-until-Evaluate states, model answers, answer box kept after reload, retry, 127 dates, maths audit, no sideways scroll, square corners, pin drag/resize, calculator, cue cards. Screenshots checked.
- `../deploy-december.sh`: new block and no-cache headers for the page. Deployed; the live page is byte-identical to the build, the manifest is served as `application/manifest+json`, and the other site paths return 200.
- Create-day rules: new "The web edition" section in `task_createday.md` and `phy-study-4/task_createday.md`; a FYUG note under GATE web rule 5 in `../STUDY-PLAN-GATE-V1/dec/stage1/task_createday.md`.
- Gaps: `web/assets/` holds 19 MB of rendered figure PNGs (inputs to the build only). Python deps in a scratch venv outside the repo. Not committed.

### 2026-12-20: Thermodynamics Module 1 reader fixes (topics showed finished; page zoomed on a phone)
- User report: the page seemed "auto finished" (database key issue suspected) and zoomed in on a phone.
- Cause of "finished": the headless test's keepalive save on page close bypassed `page.route` and wrote the test's answers (430 entries, 13:11) into the shared cloud state `fyug_thermo_module1/universal`, which the phone then synced. Fix: new keys `fyug_thermo_m1_v2`, cloud path `fyug_thermo_module1_v2`, service worker `phys-thermo-m1-v2` (the v1 path still holds the test data and is not used). The test now blocks `*.firebaseio.com` at DNS level; the v2 path was read after a full test and is still empty.
- Zoom: the answer boxes were 13.8 px (iPhone browsers zoom into fields under 16 px) and double-tap zoom was on. Fix: fields 16 px, `touch-action: manipulation`. The phone body text was set to 14.1 px with Source Serif 4 at optical size 20; it read large before. The image viewer now opens sharp copies (`reader/z/`, 99 WebP, 1.9 MB, loaded on tap; figures re-rendered at 400 dpi). The white mark-done square in the open reading head is now an outline.
- New `web/probe_phone.js` (every topic at 390 px: no element wider than the screen, no field under 16 px; both pass) and `web/shots_phone.js` (phone screenshots with real fonts, light and dark; checked). `test_reader.js` gained checks for touch-action, field size, the viewer's sharp copy and the tick box. A local run passed apart from the 13.9 px body text, which was then fixed; the full test then passed against the live link, and the v2 cloud path was still empty afterwards. Deployed; the live page is byte-identical, `z/` is served as `image/webp`, and `deploy-december.sh` copies `z/`.
- Create-day: a "Phone and cloud checks" rule in all three files (FYUG web edition item 6 in both FYUG files; GATE Test and host item 4).

### 2026-12-22: GATE web rules 18–28 added to both FYUG create-day files
- Source: the user's `+createday` notes in `../STUDY-PLAN-GATE-V1/dec/stage1/week4/day1/day1_review.md`.
- Added item 8 of "The web edition" in `task_createday.md` and `phy-study-4/task_createday.md`: note places and sorting, progress forecast, wrapping pins, editable scripts, no source names, tap a term to keep it, answer format in letters, twin questions, keys worked out by code, real tables in checks, no capitals on maths, whole cue pictures, and what "create next day" means.
- The rules were first built and tested in GATE Week 4 Day 2. No FYUG reader was changed. Not committed.

### 2026-12-26: Semester IV Week 1, Day 3 built (`phy-study-4/week1/day3/`)
- Six readings, two per course: product rules and second derivatives; line, surface and volume integrals with the gradient theorem; energy and effective potential energy; solving the radial equation; relativistic velocity addition; relativistic Doppler effect. 8 questions (6 past-paper, 2 model: MM10, PM9), 94 checks, 8 practice questions.
- New: `readings.md`, `index.md`, `task.md`, `build_textbooks.py`, `plots.py` (23 TikZ figures), `figlabels.py`, `models.py`, `textbook-designs/` (13 GPT Image PNGs through Codex with their prompts, `definition-cues.pdf`). Edited `day3/carried.md` and `week1/dayindex.md`; added `week1/day4/carried.md` (divergence theorem and Stokes; nothing carried for Mechanics or Modern Physics).
- `day3_textbook.pdf` 34 pages (1,687,565 bytes), `day3_textbook_adapt.pdf` 19 pages (1,672,125 bytes). Builder checks pass, 7 bookmarks each, no overfull boxes or missing characters in the build output; a text search of both PDFs found none of the textbook authors' names, paper codes or `??`.
- A separate sympy script (kept outside the repo) ran 55 checks with no mismatches. It does not cover all 94 check answers; the others were only read through.
- Page contact sheets of both editions and a sheet of all picture crops were viewed. Fixed: five two-column overflows, a "Just look" label touching its text, a duplicated callout label, overlapping figure labels, a missing E0 label, a missing `amssymb`, a wrong flux picture, clipped pictures. After the last crop and label fixes only those pictures and that graph were re-viewed, not every page.
- Gaps: not read line by line at print size. Some single-column pages hold only an answer block (each reading starts a new page). No web edition. Not committed or pushed.
