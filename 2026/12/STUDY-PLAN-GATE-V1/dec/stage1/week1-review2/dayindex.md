# Process Guide: Creating a Daily Study Index (`dec/stage1/week<W>/day<D>/index.md`)

Use this workflow to build `day2/index.md`, `day3/index.md`, ... cleanly from [dec/stage1.md](file:///home/ihjas/Documents/GitHub/SSC-FILES/CURRENT/STUDY-PLAN-GATE-V1/dec/stage1.md) and the official textbook/PYQ PDFs.

---

## Step 1 — Gather Next Unassigned Candidates Across the 8 Disciplines

1. Scan existing `dec/stage1/week*/day*/index.md` files to collect all `(Year, Q.Num)` questions already scheduled on earlier days *(e.g., Day 1 used: Calculus `2025 Q.7`, Linear Algebra `2025 Q.22`, DBMS `2024 Q.34`, Machine Learning `2024 Q.58`)*.
2. From `dec/stage1.md`, take the next unassigned question (`#1`, `#2`, ...) from each of the **8 disciplines**:
   * Artificial Intelligence
   * Calculus & Optimization
   * Database Management & Warehousing
   * General Aptitude
   * Linear Algebra
   * Machine Learning
   * Probability & Statistics
   * Programming, Data Structures & Algorithms
3. Read the **actual problem statement** of each candidate directly from `PYQ/DA2024.pdf`, `PYQ/DA2025.pdf`, or `PYQ/DA2026.pdf` via `pymupdf` (render PNG contact sheets if diagrams/complex equations are present). Do not rely solely on 1-line summaries.

---

## Step 2 — Choose 4 Conceptually Similar Questions (from 4 Disciplines)

Compare all 8 candidate problems and pick **4 from 4 distinct disciplines** that reinforce one another on the same day. Look for one of these natural groupings:
* **Shared Mathematical Idea:** e.g., inequalities/monotonicity, norms & inner products, matrix rank/invertibility, Bayesian updating, conditional expectation, counting principles.
* **Comparable Chapter Depth:** prefer questions unlocked around the same chapter wave (e.g., all `Ch. 1–2` or all `Ch. 2–3`) rather than mixing `Ch. 1` and `Ch. 8` unless conceptually paired.
* **Cross-Dependency Links:** prefer pairs where Question A's dependency book/chapter directly connects to Question B's domain (for instance, *Data Mining Ch. 2* mean updating linking to *PRML Ch. 2* + *Ross Ch. 2*).

Document briefly **why the 4 were chosen together** and why the remaining 4 candidates were deferred to later days.

---

## Step 3 — Verify Source Concept & Problem-Set Pages Directly in the PDFs

For each of the 4 chosen questions (and every prerequisite textbook listed under its **Dependencies & Pages** in `dec/stage1.md`):

1. **Concept Pages:** Confirm exact `PDF pp. X–Y` from `books/*/index_*.md` and open those pages via `pymupdf` to record:
   * Both **PDF page numbers** (`PDF pp.`) and **printed textbook page numbers** (`Book pp.`).
   * Specific theorems, equations (e.g., `Eq. (2.126)`), or worked examples directly relevant to the GATE question.
2. **Problem-Set / Exercise Pages:**
   * Prefer **section-level problem sets** (e.g., `Problem Set 1.2`, `Exercises 1.1`, `Exercises 1.4`) when the book organizes exercises per section; otherwise use the chapter's `Problems` / `Exercises` pages.
   * Spot-check the exercise pages in the PDF to note **specific problem numbers** targeting the same concept (e.g., `Exercises 37–46 ("Increasing and Decreasing Functions") on PDF p. 31`).
   * If a book omits printed exercises in the PDF (e.g., *Russell & Norvig AIMA 4th ed.*), note that explicitly.
3. **PYQ Verification:** Confirm the exact `PDF p.` of each question inside `PYQ/DA2024..2026.pdf` and verify the final answer. If a figure inside a PYQ is regenerated or redrawn, compare it against the rendered original, preserve every detail needed to answer the question, and record its provenance in the day index or source map.

---

## Step 4 — Write `dec/stage1/week<W>/day<D>/index.md`

Follow this exact structure:

```markdown
# Week <W> — Day <D> (`dec/stage1/week<W>/day<D>/index.md`)

**Theme:** *<Short cohesive theme for these 4 questions (`Ch. X–Y`)>*

**Selected Set:** **4 questions** from **4 closely related disciplines** — chosen after inspecting unassigned candidate entries in `dec/stage1.md` and `PYQ/DA2024..2026.pdf`.

---

## Why These 4 Questions Were Selected Together

* **Selected 4:** <Discipline — PYQ — Book Ch. — 1-line link for each of the 4>
* **Why these 4 form a cohesive block:** <Explain conceptual overlap, shared chapter depth, and cross-dependencies vs. why the other 4 disciplines were deferred>

---

## Day <D> Study Checklist & Page Map

*(All `PDF pp.` match `books/*/index_*.md`; `Book pp.` are the printed page numbers on those PDF pages.)*

| # | Discipline | GATE PYQ | Primary Source (Book & Ch.) | Concept Pages to Study | Practice / Problem Set Pages |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | ... | **YYYY Q.N** | *Book* — Ch. C *(+ deps)* | `PDF pp.` *(Book pp.)* | **Set Name** — `PDF pp.` *(Book pp.; targeted #)* |

---

## Question-by-Question Study Guide

### 1. GATE DA <YEAR> – Q.<NUM> *(<Discipline>)*
* **Problem:** <Accurate problem summary + final answer>
* **Primary Source Pages to Study (*<Book> — Chapter <C>: <Title>*):**
  * **<SecNo> <Exact Section Title>** — `PDF pp.` *(Book pp.)*: <Specific definitions/equations/examples to read>
* **Problem Set Pages:**
  * **<Exercise Set Name>** — `PDF pp.` *(Book pp., question count)*; focus on <specific relevant problem numbers>
* **Dependencies:** <List each prerequisite book/chapter/section with `PDF pp.`, `Book pp.`, specific equations/examples, and relevant problem-set pages; or `*None — self-contained...*`>
```

---

## Step 5 — Optional Paired `task.md` (`dec/stage1/week<W>/day<D>/task.md`)

If extracting clean per-question reading files `<textbook_name>_ch<C>_<year>_q<no>.md` in the same day folder:
* List exact relative PDF paths from `books/*/*.pdf` and exact 1-indexed `PDF pp.` ranges for the PYQ, primary concept sections, dependencies, and targeted exercises.
* Include strict filtering rules: fix broken math symbols into LaTeX (`$...$` / `$$...$$`), retain dependencies needed for understanding, and strip off-topic sections/exercises.
