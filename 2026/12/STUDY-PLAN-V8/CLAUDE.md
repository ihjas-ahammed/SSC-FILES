# STUDY-PLAN-V8 Session & Process Log

> **MANDATORY AGENT RULE:** Update this `./CLAUDE.md` file after **every run** with a concise record of completed actions, file/folder counts, verified tool/test results, and any remaining work or unverified gaps. Do not delete or rewrite history inaccurately; keep entries factual and current.
> Note: Parent repository rules in `../../../CLAUDE.md` also apply (single `main` branch only; never create branches; never delete unrelated files/stashes).

## Workspace Scope
- Directory: `C:\Users\user\Documents\GitHub\SSC-FILES\2026\12\STUDY-PLAN-V8`
- Target curriculum: University of Calicut CU-FYUGP Semester VI B.Sc. Physics (Honours) — 6 courses:
  1. `electrical and photovoltaic devices`
  2. `electronics ii`
  3. `nanoscience and technology`
  4. `nuclear and particle physics`
  5. `optoelectronics and semiconductor devices`
  6. `thermodynamics`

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
