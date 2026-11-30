# GATE DA 2027 study plan, V2

Single-file, offline, mobile-first site. Plan parameters come from the spec (start Monday 2026-11-16, 120 min/day cap, Sunday 60).

## Rebuild
    python3 build.py [--retier] [--v1 PATH] [--mathjax PATH] [--out PATH]
- Needs `python3` and `node` (node only reads V1's ES-module data files via `src/dump_v1.mjs`). V1 is read-only, found at `../STUDY-PLAN-GATE-V1` (relative to this folder).
- MathJax 3 `tex-svg.js` is inlined. If `--mathjax` / `$MATHJAX_JS` / `vendor/tex-svg.js` is absent, build.py runs `npm install mathjax@3` into `$TMPDIR/gate-v2-mathjax`.
- Output: `study-plan-gate-v2.html`. Book links are relative (`../STUDY-PLAN-GATE-V1/...`), so keep the two folders side by side.

## Data inputs (all from V1)
`src/app/js/data/{subjects,unit-pages,pyq-gate}.js` (units, hours, modules, pages, PYQ sets), `pathway.md` (High-Yield Focus Areas), `map_2024.md`..`map_2026.md` (topics asked).
- Tiers: `data/tiers.json` (course -> unit -> tier, score, reason, title). Reused on rebuild; hand-edit freely. `--retier` regenerates (overwrites edits). Score = marks of matching 2024-2026 questions + 2 per year asked + 4 for a pathway focus match (exercise units take half their chapter's mean, +3 if the chapter is a focus chapter). Per course, units are taken in score order into tier A until their minutes at pace fill the budget (strict cutoff). The budget excludes the done-test: slots x (minutes - 15) for learn Block A, slots x (minutes - 10) for GA Block B; other scored units are B; unscored units are C (never scheduled, shown in Progress as "not planned"). `PREREQ` in build.py promotes an obvious same-chapter prerequisite with its A unit (reason "prerequisite").
- Pace is fixed, not fitted: unit minutes = V1 hours x 60 / 1.25 x pace, min 10. Pace 0.4 for LA and PS, 0.6 for the rest. GA's budget is its Block B GA minutes. Queue per course: A in book order, then B. build.py prints the table (units, A/B/C, A hours at V1 time and at pace, budget) and warns if edited tiers overflow the budget.
- Topic PYQ sets use 2024 and 2025 questions only; 2026 is Mock 1, 2024 sample is Mock 2, 2025 is Mock 3. V1's General Aptitude "PYQ-n" entries carry no paper/question number, so they are shown as "Practice question n" without a PDF link.

## Behaviour notes
- Schedule is recomputed on every render from stored progress and today. Only blocks marked done consume queue units; missed days leave units at the queue front. Past days show done/half/missed; future days are a projection that assumes the plan is followed.
- Mon/Wed/Fri Block B: next unsolved PYQ set of the course whose module was most recently fully covered by earlier days; else the oldest covered set. If no module is covered yet (first days), the slot is General Aptitude (my interpretation).
- Restart day (3 missed days in a row, today only): only Block B (45 min) is shown, plus one line (`restart-line`) saying the normal day resumes tomorrow. No Block A card is rendered.
- PYQ sets longer than the block are split at question boundaries so listed marks x 3 min fit the block; the remainder is the next piece of that set. A part under 60% sends the whole set to redo.
- Sunday: Block A = the self-test (40), Block B = marking (20) with score /20 and wrong topics. Mock days: Block A = sitting (90), Block B = marking (30) with score and marks lost per course.
- PYQ score below 60% -> set goes to "redo"; missed/redo sets are taken by buffer days (highest marks first); if more sets wait than buffer/redo slots remain, the lowest-marks courses' sets are dropped.

## Test hooks
- `?today=YYYY-MM-DD`, `window.__setToday('YYYY-MM-DD')` (re-renders), `window.__exportJSON()`, `window.__sim()` (computed schedule).
- `data-testid`: `today-screen`, `block-a`, `block-b`, `block-done` (inside each block), `block-timer`, `day-total` (attr `data-minutes`), `tab-today|week|calendar|progress|tests|settings`, `export-btn`, `import-input`, `reset-btn`, `exam-date`, `cal-day-YYYY-MM-DD` with `data-status` = `done|half|missed|planned`, `day-detail`, `cal-exam`, `restart-note`, `restart-line`, `not-planned-<COURSE>`, `starts-in`.
- Block `data-status`: `done|missed|planned|later`. Storage key: `study_plan_gate_v2`.

## Block content rules
- Learn Block A: units fill (slot - 15) min; the last 15 min is the done-test (row "Done-test · 15 min"). GA block: (slot - 10) min of work + 10 min done-test (the 8-question set).
- No units under 10 min: a unit is not started with under 10 min left, a split leaves parts of at least 10 min (a later, smaller unit may fill the gap). Leftover under 10 min is shown as "Recall: re-derive today's key results".
- Spare time fill order for learn blocks: course A units, waiting list (marks per hour), PYQ sets marked redo, the course's tier B, an early start on the next course's queue; if everything is finished, a review of the course's revision bullets. GA blocks: A/B units, waiting list, redo sets, then mixed GA practice (3 min a question) from the GA practice sets.
- Mock weeks (10-11) and revision week (12) are fixed by date and never depend on earlier progress. The 3-missed-days restart applies only in weeks 1-9; the restart Block B is the next unsolved PYQ set, else a GA block.
- Bottom padding of the page clears the fixed tab bar on every tab.
