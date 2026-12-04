# Stage 1 Curriculum Mapping Methodology (`dec/stage1/`)

This guide documents the exact rules, inputs, generation workflow, output format, validation checks, and remaining chapters needed to complete Stage 1 chapter-by-chapter GATE DA (2024, 2025, 2026) coverage files under `dec/stage1/<book_key>/chapter{N}.md`.

---

## 1. Ground Rules & Source Constraints

1. **Allowed Ground-Truth Sources Only:**
   * Textbook chapter/section/subsection TOCs: `books/*/index_*.md` (3-level hierarchy, exact numbering and titles).
   * Official GATE DA question papers:
     * `PYQ/DA2024.pdf` (65 questions: Q.1–Q.65)
     * `PYQ/DA2025.pdf` (65 questions: Q.1–Q.65)
     * `PYQ/DA2026.pdf` (65 questions: Q.1–Q.65)
   * Textbook PDFs inside `books/*/` when verifying theorem/topic depth of a specific section before locking a borderline question in or out.
   * **Do NOT read** pre-existing secondary markdown summaries (`map_*.md`, `pathway.md`, `textbook_comparison.md`) to avoid circular leakage.
   * For image/diagram/math-heavy PYQs, render PDF pages as PNG contact sheets (via `pymupdf`) and inspect visually rather than relying on plain text extraction or slow OCR.

2. **Wave Dependency Rule (Cross-Book Stage 1 Semantics):**
   When analyzing `chapter{N}.md` for **Book B – Chapter N**:
   * **`TARGET CHAPTER INDEX`:** `Book B – Chapter N` exact section keys and titles from its `index_*.md`.
   * **`EXISTING DEPENDENCIES`:**
     * `Book B – Chapters 1..(N-1)`
     * `Chapters 1..N` across the other **17** indexed GATE DA books (same wave `<= N` allowed; never `> N`).
   * **Hard Assertions:**
     * **No Future-Chapter Leakage:** Any dependency `(dep_book, dep_ch)` must satisfy `dep_ch <= N`. Same-book dependencies must satisfy `dep_ch < N` (prerequisites from Chapter `N` itself belong in primary bullets, not `Existing Dependency`).
     * **Direct Chapter Relevance:** Only include a question in `Book B – Chapter N` if solving it genuinely uses concepts/methods from `Book B – Chapter N` (either self-contained, with prior chapters of `Book B`, or co-solved with wave `<= N` dependencies from the other books).
     * **Check All 65 Questions per Year:** Inspect General Aptitude (Q.1–Q.10), Core DA, ML, AI, DBMS, DSA, and cross-subject questions.
     * **Duplication Allowed:** The same GATE DA question may appear in multiple books/chapters in the same or different waves when both provide valid coverage or co-solve pieces of it. Each question entry must list its own full self-contained topic/dependency bullets.
     * **Exact Section Keys & Titles:** Every primary and dependency bullet must use exact `Section No. Exact Section Title` verbatim from `books/*/index_*.md` (stripping trailing page tags like ``(`pp. 12–14`)``).
     * **Borderline Questions:** Do NOT put strictly borderline questions in the main year bullets (`* **YYYY:** ...`); place a single short italicized note below the year bullets explaining the boundary condition.

3. **Special Book Notes Established in Ch. 1–9:**
   * `database_system_concepts`: PDF scan skips Chapter 8 (*Object-Based and XML Databases*, jumping from Ch. 7 p. 311 to Ch. 25 p. 312, then Ch. 9 p. 341). Keep `chapter8.md` as an explicit `*None*` placeholder noting the PDF omission so chapter numbering aligns uniformly.
   * `pattern_recognition_and_machine_learning`: 13 chapters present in PDF/index; Chapter 12 is omitted in the scan (chapters present: `1–11, 13–14`).
   * `a_modern_approach_to_verbal_and_non_verbal_reasoning`: Continuously reindexed as Chapters `1–47` under `### Chapter N.` headings inside Parts I–II.
   * `word_power_made_easy`: Chapters `1–19` under `### Chapter N.` headings inside Parts 1–3, plus an Appendix/Back Matter section.

---

## 2. Exact Output Format (`dec/stage1/<book_key>/chapter{N}.md`)

### Case A — Chapter Covers >= 1 Question

```markdown
### Questions Covered Solely by [<Book Title> – Chapter <N>: <Exact Chapter Title>]
*(Using existing dependencies: <Short Book> – Chapters 1–<N-1> + Chapters 1–<N> across the other 17 indexed GATE DA books)*

* **2024:** **Q.X**, **Q.Y**
* **2025:** *None*
* **2026:** **Q.Z**

*(Optional 1-line italicized borderline note)*

---

### Topics & Dependencies (One by One, Duplication Allowed)

#### 1. GATE DA <YEAR> – Q.<NUM>
*(<1-line problem summary>)*

* **<SecNo> <Exact Section Title>** *(<1-line explanation of how this section solves the question>)*
* *(Existing Dependency — <Short Book> – Ch. <dep_ch>)* **<SecNo> <Exact Section Title>** *(<how this prerequisite is used>)*
* *(General Math/CS Dependency)* <Only if general arithmetic/algebra/Big-O is needed>
```

* If there are no external dependencies and no general dependency bullet, include:
  `* *(Self-contained in <Short Book> – Ch. <N>)* No external textbook dependencies required.`

### Case B — Chapter Covers 0 Questions

```markdown
### Questions Covered Solely by [<Book Title> – Chapter <N>: <Exact Chapter Title>]
*(Using existing dependencies: <Short Book> – Chapters 1–<N-1> + Chapters 1–<N> across the other 17 indexed GATE DA books)*

* **2024:** *None*
* **2025:** *None*
* **2026:** *None*

---

### Topics & Dependencies (One by One, Duplication Allowed)

None

> <Brief note explaining what Chapter N covers and which chapters/topics GATE DA 2024–2026 tested instead.>
```

---

## 3. Recommended Batch Generator + Automated Audit Workflow

The fastest, error-free way to author waves (`Ch. 10–12`, `Ch. 13–16`, etc.) is using a Python generator script (following `/tmp/gen_stage1.py`, `/tmp/gen_stage1_456.py`, `/tmp/gen_stage1_789.py` pattern):

1. **Parse verbatim section maps directly from `books/*/index_*.md`:**
   * Match chapter headings: `^#{2,3}\s+Chapter\s+(\d+)\.\s*(.+)$`
   * Capture subsections inside the target chapter range via:
     * `^\s*-\s+\*\*(\d+(?:\.\d+){1,3})\*\*\s+(.+)$` (bold section number, e.g., `**8.6.2** Mean and Variance`)
     * `^\s*-\s+\*\*(\d+(?:\.\d+){1,3})\s+(.+?)\*\*(?:\s|$)` (combined bold number+title)
     * `^\s*-\s+\*\*((?:Chapter|Exercises?|Problems?|Guide|Supplementary|Try)[^*]*?)\*\*(?:\s|$)` (unnumbered sections)
   * Strip trailing ``(`pp. ...`)`` page references.
2. **Author structured entries** `(year, qnum, prims, deps, general_dep)` + `Q_SUM[(year, qnum)]` summaries in waves (e.g., 3–4 chapters at a time across active books).
3. **Enforce hard validation assertions before writing `.md` files:**
   * `(yr, qnum) in Q_SUM`
   * Every primary key `(book_key, sec_num)` resolves in `BOOKS[book_key]["secs"]` and its leading chapter number equals `ch_num`.
   * Every dependency `(dbook, dch, dsec, _)` resolves in `BOOKS[dbook]["secs"]`, has `dch <= ch_num`, and `dch < ch_num` if `dbook == book_key`.
   * Zero scratch notes (`Wait:`, `TODO`, `TBD`, `??`) or invalid escape sequences.
4. **Run post-generation verification** across all `dec/stage1/*/*.md` files to confirm expected headers, cumulative unique coverage out of `195` (`65 × 3`), and remaining uncovered questions.

---

## 4. Progress Snapshot After Chapters 1–9

* **Generated so far:** `162` files (`Ch. 1–9` × `18` books) under `dec/stage1/`.
* **Cumulative unique PYQ coverage (`Ch. 1–9`):** **169 / 195**
  * **2024:** `55 / 65` — Remaining (10): `Q.2, Q.5, Q.6, Q.8, Q.9, Q.10, Q.14, Q.21, Q.42, Q.55`
  * **2025:** `56 / 65` — Remaining (9): `Q.2, Q.3, Q.6, Q.8, Q.18, Q.26, Q.30, Q.58, Q.65`
  * **2026:** `58 / 65` — Remaining (7): `Q.3, Q.6, Q.10, Q.23, Q.32, Q.40, Q.41`

---

## 5. Indexed Books & Chapters Remaining (`Ch. 10+`)

| Book Key (`dec/stage1/<key>/`) | Index File | Total Indexed Chaps | Done | Chapters Left (`> 9`) |
| :--- | :--- | :---: | :---: | :--- |
| `introduction_to_linear_algebra` | `books/linear_algebra/index_introduction_to_linear_algebra.md` | 10 | 1–9 | **1** (`10`) |
| `a_first_course_in_probability` | `books/probability_and_statistics/index_a_first_course_in_probability.md` | 10 | 1–9 | **1** (`10`) |
| `convex_optimization` | `books/calculus_and_optimization/index_convex_optimization.md` | 11 (+3 App.) | 1–9 | **2** (`10–11`) |
| `mathematics_for_machine_learning` | `books/machine_learning/index_mathematics_for_machine_learning.md` | 12 | 1–9 | **3** (`10–12`) |
| `data_mining_concepts_and_techniques` | `books/database_management_and_warehousing/index_data_mining_concepts_and_techniques.md` | 13 | 1–9 | **4** (`10–13`) |
| `discrete_mathematics_and_its_applications` | `books/general_aptitude/index_discrete_mathematics_and_its_applications.md` | 13 | 1–9 | **4** (`10–13`) |
| `machine_learning_mitchell` | `books/machine_learning/index_machine_learning_mitchell.md` | 13 | 1–9 | **4** (`10–13`) |
| `pattern_recognition_and_machine_learning` | `books/machine_learning/index_pattern_recognition_and_machine_learning.md` | 13 (Ch. 12 omitted) | 1–9 | **4** (`10–11, 13–14`) |
| `mathematical_statistics_and_data_analysis` | `books/probability_and_statistics/index_mathematical_statistics_and_data_analysis.md` | 14 | 1–9 | **5** (`10–14`) |
| `data_structures_and_algorithms_in_python` | `books/programming_data_structures_and_algorithms/index_data_structures_and_algorithms_in_python.md` | 15 | 1–9 | **6** (`10–15`) |
| `thomas_calculus` | `books/calculus_and_optimization/index_thomas_calculus.md` | 16 | 1–9 | **7** (`10–16`) |
| `introduction_to_probability_and_statistics_for_engineers_and_scientists` | `books/probability_and_statistics/index_introduction_to_probability_and_statistics_for_engineers_and_scientists.md` | 16 | 1–9 | **7** (`10–16`) |
| `word_power_made_easy` | `books/general_aptitude/index_word_power_made_easy.md` | 19 (+1 App.) | 1–9 | **10** (`10–19`) |
| `database_system_concepts` | `books/database_management_and_warehousing/index_database_system_concepts.md` | 24 (Ch. 8 omitted) | 1–9 | **16** (`10–25`) |
| `artificial_intelligence_a_modern_approach` | `books/artificial_intelligence/index_artificial_intelligence_a_modern_approach.md` | 28 (+2 App.) | 1–9 | **19** (`10–28`) |
| `introduction_to_algorithms` | `books/programming_data_structures_and_algorithms/index_introduction_to_algorithms.md` | 35 (+4 App.) | 1–9 | **26** (`10–35`) |
| `quantitative_aptitude_for_competitive_examinations` | `books/general_aptitude/index_quantitative_aptitude_for_competitive_examinations.md` | 40 | 1–9 | **31** (`10–40`) |
| `a_modern_approach_to_verbal_and_non_verbal_reasoning` | `books/general_aptitude/index_a_modern_approach_to_verbal_and_non_verbal_reasoning.md` | 47 | 1–9 | **38** (`10–47`) |
