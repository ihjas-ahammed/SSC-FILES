# Week 2 review book: what was built and how

Built 2026-12-15 under the rules of [make_review_default.md](../week2/make_review_default.md) and the [create-day file](../task_createday.md). Week 2 had four days (Days 1–4), so the book covers four days, not five.

## Output

| File | What it is |
| --- | --- |
| `week2_review.pdf` / `.tex` | Single column, 74 pages, 10.8 pt body, cues 42 mm |
| `week2_review_adapt.pdf` / `.tex` | Two columns, 48 pages, 9.8 pt body, cues 33 mm, left column filled first |
| `review_material.html` | Interactive phone edition with the same text (SSC-V7 design, light and dark), one self-contained file of 3.2 MB that works offline |

Rebuild: `python3 make_crops.py` (only after new sheets), `python3 make_figs.py`, then `python3 build_review.py` (or `build_review.py single` / `adapt`).

HTML edition: `python3 build_review_html.py`, then check it with `NODE_PATH=~/.cache/review-html/node_modules node test_review_html.js` (headless Chrome at phone size, light and dark, offline; it fails on any script error and writes screenshots to `build/html-shots/`).

## Interactive edition (`review_material.html`)

It is built from the same `review_sources/*.md` through `build_review.py`'s parser, so the text matches the PDF. It uses the SSC-V7 (`cp3.html`) design and mechanics: a Part ▸ Section ▸ Topic accordion, light and dark themes, a progress ring with section ticks, stars, OMR bubbles and 3-D flip cards.

| PDF box | In the HTML |
| --- | --- |
| Previous-year question | Tap an option (or type a number); it is graded against the answer in the worked solution, then a button opens the solution |
| Worked solution, solution, answer | Closed until tapped; the 👁 button or *Settings ▸ Solutions ▸ Shown* opens them all |
| Similar GATE question, check | Graded on tap (MCQ, MSQ or number); the answer opens below |
| Try it | *Show answer*, then *Got it* or *Missed*; missed ones go to the Saved tab |
| Cue | Picture beside the text; all 33 cues also make the *Cue cards* deck (Leitner boxes 1–3) |
| Python code | *Run* loads Python (Pyodide, about 10 MB, first time only) |
| Answers part | Not needed: each answer sits under its question |

Loading: maths is rendered to SVG at build time (`tex2svg.js`, MathJax 3.2.2 in node, one shared glyph cache), pictures are embedded as WebP, and a section's HTML is put on the page only when it is opened. Nothing needs the network except the optional web fonts and Python. Progress (ticks, answers, stars, cards, last place read) stays in the browser's localStorage.

## Part A · Week 2, one section per reading

Every reading has the GATE question, theorems used, a worked solution, one similar genuine GATE question (answer at the back), and every original practice problem solved with one new problem. Flagged problems get four new problems.

| Reading | GATE question | Flagged in review.md | More explanation added | Similar GATE question |
| --- | --- | --- | --- | --- |
| 1.1 A* search | DA 2025 Q.44 | none | — | DA 2024 sample Q.27 (p. 13–14) |
| 1.2 Span and closure | DA 2024 Q.47 | P4 | — | CS 2014 Set 3 Q.5 (p. 54) |
| 1.3 Solution counts | DA 2024 Q.48 | P4, P5 | — | DA 2024 sample Q.39 (p. 20) |
| 1.4 Python default list | DA 2026 Q.16 | P4, P5 | — | CS 2023 Q.34 (p. 33) |
| 2.1 Separating lines | DA 2024 Q.53 | P4 | Weighted average and convex hull: 4 worked examples, cues 1-1, 1-2 | DA 2024 sample Q.13 (p. 7) |
| 2.2 Projections | DA 2024 Q.49 | none | Nullspace of a projection: 4 worked examples, cues 1-3, 1-4 | DA 2024 sample Q.38 (p. 20) |
| 2.3 Three averages | DA 2025 Q.20 | P4 | — (Just look derivations) | DA 2024 sample Q.33 (p. 17–18) |
| 2.4 Centre measures | DA 2026 Q.7 | P4 | Median, odd and even (cues 1-8, 1-9) | CS 2024 Set 1 Q.3 (p. 2) |
| 3.1 Uninformed search | DA 2026 Q.13 | P2 | Where O(b^d) and O(bℓ) come from: 4 worked examples, cues 1-5…1-7 | CS 2016 Set 2 Q.11 (p. 6) |
| 3.2 Analogy | DA 2025 Q.1 | none | — | CS 2025 Set 2 Q.2 (p. 2) |
| 3.3 Venn regions | DA 2025 Q.4 | P2, P4 | — | DA 2024 sample Q.47 (p. 24) |
| 3.4 Closures | DA 2026 Q.50 | none | — | CS 2016 Set 1 Q.35 (p. 14) |
| 4.1 Limits | DA 2025 Q.32 | none | — | DA 2024 sample Q.5 (p. 3) |
| 4.2 All-ones vector | DA 2025 Q.13 | P1 | — | DA 2024 sample Q.48 (p. 24) |
| 4.3 Equivalence | DA 2025 Q.15 | none | — | DA 2024 sample Q.2 (p. 1) |
| 4.4 Bayes | DA 2025 Q.31 | none | — | CS 2018 Q.44 (p. 19) |

The DA 2024 sample paper has no answer key: those answers were worked by hand and are given with reasons at the back.

## Part B · Week 1 repair (from `week1_test_report.html`)

Test: 34 right of 62 answered, 38 blank, nothing answered after Q91.

| Section | Week 1 readings | Test items to redo | Content |
| --- | --- | --- | --- |
| B1 Python tracing | 2.4, 4.3 | Q36–40, Q71–73 | 7 cues (sheet cues-2), 5 worked examples with trace tables, 6 practice |
| B2 Implication | 4.2 | Q64, 65, 67–69 | 4 cues, row-hunt method, 4 worked examples, 4 practice |
| B3 Quantifiers | 5.4 | Q94–100 | 3 cues, 5 worked examples (incl. ∀∃ vs ∃∀ with cue 3-8), 4 practice |
| B4 Counting | 3.1, 5.1 | Q41–44, Q82–85 | 4 cues, exact coin-row and series–parallel diagrams, 4 worked examples, 4 practice |
| B5 k-NN | 3.3 | Q50–53 | sorted-distance method, 4 worked examples, 4 practice |
| B6 Entropy | 3.4 | Q55–59 | value table and curve, 4 worked examples, 4 practice |
| B7 Search traces | 2.1, 4.4 | Q22, 24–27, 75–80 | admissible combinations, early/late goal test, reached set, 4 worked examples, 4 practice |
| B8 Short repairs | 1.1, 1.2, 1.3, 1.4, 2.2, 2.3, 4.1, 5.2, 5.3 | listed per card | rule + worked example + 2 practice per card; pacing card |

## Part C · Spaced practice

Schedule from 15 December 2026: 16 Dec (Set S1), 18 Dec (Week 1 retest of the 66 wrong or blank items), 22 Dec (Set S2), 29 Dec (S1 + S2 mixed), 12 Jan 2027 (one flagged problem per Week 2 reading and one B item per section). S1 has one item per Week 2 reading; S2 has one item per Week 1 strength.

## Images

| Asset | Source | Used |
| --- | --- | --- |
| `textbook-designs/cover.png` | Codex (prompt in `textbook.md`) | cover of both editions |
| `interior-single.png`, `interior-two-column.png` | Codex | layout references |
| `cues-1` … `cues-4` (3×3) | Codex, prompts `p_cues-N.txt` | definition cues; crops in `cues/` |
| `teach-A` … `teach-E` (2×2) | Codex, prompts `p_teach-X.txt` | worked-example panels; crops in `teach/` |
| `teach-F` (fix-up) | Codex | F-1 replaces A-1 (the seesaw tilted), F-2 replaces E-2 (plus sign instead of a cross) |
| `teach-E-1` | — | not used: the coin rows framed a one-head row; replaced by the exact `diagrams/coin-rows.pdf` |
| `diagrams/*.pdf` | `make_figs.py` (TikZ) | exam redraws (Q44 graph, sample Q27, Q53 sets; Q4 Venn copied from Day 3) and exact teaching diagrams |

All prompts are also collected in `image-prompts.txt` for an external session.

## Source files

`review_sources/front.md`, `w2d1.md` … `w2d4.md`, `w1-repair.md`, `spaced.md`. Dialect: `:::exam`, `:::try`, `:::theorem`, `:::look`, `:::solution`, `:::example`, `:::check`, `:::cue`, `:::prob`, `:::sol`, `:::new`, `:::ans` (moved to the back), `![alt](path){side}` or `{w=0.6}`. The header of `build_review.py` documents it.
