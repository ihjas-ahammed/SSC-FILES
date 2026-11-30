# GATE DA 2027 plan, V2

Starts Monday 2026-11-16. Hard limit: 120 minutes of study a day. Written 2026-11-12.

## 1. Evidence used
From the Miles profile (`profile.md`):
- GATE-syllabus study in the last 8 weeks: 0 to 9.8 h a week; three weeks had none. On a day with GATE study the median is 90 minutes. The best weeks had GATE study on 4 to 5 days of 7.
- Total study (mostly university physics) ran 2.6 to 5.8 h a day, so the 2 hours must be kept apart from coursework.
- Planned minutes are rarely met (5 of 21 daily targets; weekly GATE target 500 min, actual 30). Plans have been too large.
- Study is done on 81% of days. Sunday, Saturday and Monday are missed most.
- Energy is highest at 06–08 h and lowest at 09–11 h. GATE sessions most often start at 06:00 and 09:00. Median sleep 6.25 h.
- Already studied: probability (47 h, to 2026-10-15), linear algebra (32 h in all, 13 h in the week before the start), real analysis (done), supervised ML with Python/NumPy/Pandas (23 h, Jan–Mar 2026).
- No record of DSA, DBMS, AI or aptitude study.

## 2. Assumptions
- Exam date: the DA paper's day is not published. The official GATE 2027 days are 6, 7, 13, 14, 20, 21 February 2027. The plan is complete by **Friday 2027-02-05** (earliest day). The website keeps the exam date as a setting (default 2027-02-06). If the real day is later, the extra days repeat the week-12 revision pattern.
- Total work in the V1 data is about 306 h. The plan below holds about 125 h. The plan therefore covers the high-yield units only (section 5); the units left out are listed on the site's Progress screen as "not planned".

## 3. Capacity
| Weeks | Dates | Mon–Sat | Block A | Block B | Sunday |
|---|---|---|---|---|---|
| 1–2 | 16 Nov – 29 Nov | 90 min | 60 | 30 | 60 min |
| 3–4 | 30 Nov – 13 Dec | 105 min | 65 | 40 | 60 min |
| 5–12 | 14 Dec – 5 Feb | 120 min | 75 | 45 | 60 min |

- Start at 90 minutes because that is the observed median; reach the cap in week 5.
- Sunday is the lighter day and the weekly review: 40-minute self-test (20 questions) and 20 minutes marking and logging. No new material.
- At most two blocks a day. Suggested times: Block A 06:00–07:15 (highest energy), Block B 14:00–14:45. The day never goes over 120 minutes; there is no "extra session".

## 4. Calendar (dates are fixed; the content inside a slot is a queue)
Block A slots, Monday to Saturday:

| Week | Dates | Block A course (days) | Phase |
|---|---|---|---|
| 1 | 16–21 Nov | Linear Algebra (6) | Learn |
| 2 | 23–28 Nov | Probability and Statistics (6) | Learn |
| 3 | 30 Nov – 5 Dec | Calculus and Optimization (5), Database (1) | Learn |
| 4 | 7–12 Dec | Database (5), **buffer** Sat 12 Dec | Learn |
| 5 | 14–19 Dec | Database (3), Programming/DSA (3) | Learn |
| 6 | 21–26 Dec | Programming/DSA (6) | Learn |
| 7 | 28 Dec – 2 Jan | Programming/DSA (1), Machine Learning (4), **buffer** Sat 2 Jan | Learn |
| 8 | 4–9 Jan | Machine Learning (4), Artificial Intelligence (2) | Learn |
| 9 | 11–16 Jan | Artificial Intelligence (3), **buffer** Thu–Sat 14–16 Jan | Learn, catch-up |
| 10 | 18–23 Jan | Mock 1 and error revision | Mock |
| 11 | 25–30 Jan | Mock 2, Mock 3 and error revision | Mock |
| 12 | 1–5 Feb | Revision | Revise |

Block A hours: LA 6.0, PS 6.0, CO 5.4, DB 10.3, PDSA 12.5, ML 10.0, AI 6.3 (57 h), plus 5 buffer days. The last 15 minutes of each learn block are the done-test, so reading time is LA 4.5, PS 4.5, CO 4.2, DB 8.0, PDSA 10.0, ML 8.0, AI 5.0 h.

Why this order and these sizes:
- Linear algebra first: it is in progress now. Probability second: highest marks (51 of 300) and already studied, so six days is a review with problems, not a first reading. Both are cut short because of prior hours.
- Database before DSA: 39 marks, rising (9, 12, 18), rule-based, no prior study needed.
- DSA gets the most days: 48 marks and no prior record.
- ML after the three maths courses; shortened a little because supervised learning is done.
- AI last and small: 21 marks, self-contained.
- General Aptitude (45 marks) has no dependency, so it runs in Block B all through.

Block B slots, weeks 1–9:
- Tue, Thu, Sat: General Aptitude, one unit set plus its PYQ set.
- Mon, Wed, Fri: PYQ set by topic. Take the next unsolved set (`GATE_PYQ[course][module]`, 2024 and 2025 questions only) of the most recent course whose module has been covered in Block A; if none is ready, the oldest unsolved set of an earlier course. This gives a maths set on a DSA day and the reverse.
- Buffer day: Block B is the missed PYQ set with the highest marks, else General Aptitude.

Mock weeks (10–11). GATE DA 2026 is not used in topic practice; it is Mock 1.
- A 3-hour paper is taken in two timed sittings of 90 minutes (Q.1–32, Q.33–65) on two days, each followed by 30 minutes of marking.
- Week 10: Mon–Tue Mock 1 (DA 2026). Wed–Sat: Block A = the weakest course by mock marks lost; Block B = redo every wrong question.
- Week 11: Mon–Tue Mock 2 (DA 2024 sample paper). Wed: error revision. Thu–Fri Mock 3 (DA 2025, re-timed). Sat: error revision.

Revision week (12): Mon PS + LA, Tue PDSA + GA, Wed DB + ML, Thu CO + AI, Fri 5 Feb 60 minutes of formula sheets only. Each block: read the course's revision bullets, then redo the questions marked wrong.

## 5. What goes into a block
Every unit in the V1 data gets a score: asked in 2024–2026 (`map_2024.md` to `map_2026.md`, weighted by marks and years) and named in a "High-Yield Focus Area" of `pathway.md`. Three tiers (stored in `data/tiers.json`, editable by hand):
- **A**: the highest scores, cut per course so that tier A fits the course's reading time. Scheduled.
- **B**: some evidence, below the cut. Scheduled only when A is finished and slots remain.
- **C**: no evidence. Not planned.

Pace (fixed, not fitted): a unit's minutes = its V1 minutes × 0.4 for Linear Algebra and Probability (already studied; review pace), × 0.6 for the other courses. Minimum 10 minutes a unit.

| Course | Marks /300 | Units | A | B | C | A hours at pace | Reading time |
|---|---|---|---|---|---|---|---|
| Linear Algebra | 33 | 41 | 17 | 4 | 20 | 4.3 | 4.5 |
| Calculus and Optimization | 26 | 31 | 11 | 8 | 12 | 3.9 | 4.2 |
| Probability and Statistics | 51 | 29 | 18 | 3 | 8 | 4.5 | 4.5 |
| Programming, DSA | 48 | 94 | 20 | 20 | 54 | 9.7 | 10.0 |
| Database | 39 | 80 | 16 | 21 | 43 | 7.7 | 8.0 |
| Machine Learning | 37 | 64 | 16 | 19 | 29 | 7.7 | 8.0 |
| Artificial Intelligence | 21 | 44 | 10 | 12 | 22 | 4.8 | 5.0 |
| General Aptitude (Block B) | 45 | 29 | 19 | 0 | 10 | 9.2 | 11.5 |

Filling a Block A slot: units from the front of the course queue (A in book order, then B) until the slot minus 15 minutes is full; then the done-test. No unit is started with under 10 minutes left; a short remainder is recall time. A PYQ set longer than its block is split at a question. When a course's queue is empty the slot takes, in order: the waiting list, PYQ sets marked "redo", the next course's queue. Each block shows: course, unit titles, book and page (with the PDF link), and the done-test.

Done-tests (a block is not done without one):
- Learn block (last 15 minutes of the block): "Close the book. Write the block's key results from memory (5 lines), then solve 3 end-of-section problems; 2 of 3 correct."
- PYQ block: "Solve the N questions of this set, timed at 3 minutes a mark. Done at 60% of the marks or more." The score is logged; below 60% the set is marked "redo" and goes to the next buffer day or error-revision slot.
- General Aptitude block (last 10 minutes): "8 questions, 6 correct."
- Mock sitting: marks logged by course.

## 6. Recovery rule (no debt)
- Slots stay on their dates. Content is a queue. If a day is missed, nothing is added to later days: the missed Block A units stay at the front of that course's queue and are done in the course's next slot. The effect is that the lowest-value units at the tail (tier B, then the last A units) fall off when the course's slots end.
- Left-over tier A units of a finished course go to a waiting list ordered by marks per hour (the course's marks out of 300 ÷ its remaining A minutes). Buffer days take from the top of this list.
- A missed Block B PYQ set moves to the next buffer day. If more sets are waiting than buffer slots, the sets of the lowest-marks courses are dropped. A missed General Aptitude block is dropped (the next one continues the queue).
- A missed Sunday test is not made up; the week is logged as "no test".
- Three missed days in a row (weeks 1–9 only): the site shows a restart day of Block B only (45 min), then the normal day. The restart day repeats until its block is done. Mock and revision weeks are fixed by date and do not depend on earlier progress.
- A day is "missed" when the date has passed and neither block is marked done. One block done counts as a half day and only the other block's content returns to its queue.

## 7. Checkpoints
- Sunday self-test: 20 questions in 40 minutes: 12 from the week's Block A course(s), 4 from earlier courses, 4 General Aptitude. Sources: the PYQ sets and the CS, MA, EC, EE papers in `PYQ/`. Score out of 20 is logged with the wrong topics.
- Go/no-go, applied on Sunday:
  - 14 or more: go on.
  - 10 to 13: go on; the next buffer day's Block A is this course's wrong topics.
  - Under 10: go on with the calendar, but the next week's Mon, Wed, Fri Block B become re-practice of this course. Block A never slips.
- Course-end rule: when a course's slots end with tier A units left, they go to the waiting list (section 6). No course is extended.
- Mock target: Mock 1 at least 40 of 100, Mock 3 at least 55. Below target, error revision goes to the two courses with the most marks lost, not to new topics.

## 8. Files
- Site: `study-plan-gate-v2.html` (one file, works offline). Rebuild: `python3 build.py` (see `README.md`). Tiers: `data/tiers.json` (`--retier` regenerates).
- Progress is in the browser's localStorage (`study_plan_gate_v2`); use Settings → Export to keep a copy or move to another device.
- Sources reused from `../STUDY-PLAN-GATE-V1/` (units, hours, page maps, PYQ sets, PDFs). The book and PYQ links open those PDFs by relative path, so they work when both folders sit side by side.
