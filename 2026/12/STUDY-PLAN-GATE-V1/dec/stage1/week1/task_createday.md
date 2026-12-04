# Create a daily GATE DA textbook

Start with [the study-index workflow](dayindex.md), the [Stage 1 list](../stage1.md), and the indexes already published in this week and earlier weeks. Use one day folder for all deliverables.

## Schedule the questions in rounds

- Days 1–2 work through rank 1 in each discipline, Days 3–4 through rank 2, Days 5–6 through rank 3, and so on. A rank refers to a discipline’s numbered list in the Stage 1 plan. The GATE question number identifies the question in its paper.
- On the odd day of a round, check the next eligible question in all eight disciplines. Choose four distinct disciplines with the strongest real connection in reasoning, subject matter, or chapter depth.
- On the following even day, take the complementary four disciplines from that round. Use the next eligible entry for each. Explain an honest common theme without replacing questions to force a theme.
- Check previous day indexes for the exact year and question number before assigning anything. If a question is cross-listed or already scheduled, skip that occurrence and use the next unscheduled entry in that discipline. Record the reason in the index. Preserve the four-discipline complement on the even day.
- Plan only the requested day. Record selection rationale, exam year and PDF page, concept sections, textbook PDF and printed pages where present, and the relevant exercise numbers in `dayN/index.md`. If producing a per-day source map, put exact paths and page ranges in `dayN/task.md`.

## Prepare the four readings

1. Open the local official GATE paper and transcribe the entire question, including all options, code, equations and any figure. Figures inside the question may be cropped, regenerated with GPT Image, or redrawn. Compare any replacement with the rendered original before using it, and verify the answer privately for the index.
2. Read the relevant textbook and supporting pages individually. Extract text by page, use OCR for scanned pages, and compare ambiguous symbols, wording, or formatting against the rendered source. Check a related exercise set for each topic. Where the supplied text lacks suitable exercises, use a short original practice set and identify that choice in the index.
3. Write four self-contained Markdown notes in the day folder. Use topic headings, keep the relevant textbook wording in selected excerpts, and integrate supporting explanations in reading order. Repair the line breaks and equations, use LaTeX delimiters for math, and preserve code as code. Keep book names, source page numbers, and exercise identifiers in the index or source map, outside the reading notes. Use figures that teach a specific concept.
4. Present each reading as **Previous-year question**, **Reading**, and **Practice**. Keep textbook worked examples that teach a method. Keep the GATE worked solution and answer key outside both student PDFs.

## Review the reading after drafting

Use earlier day reviews as teaching feedback for the newly scheduled questions. Keep review-file production separate. Place a labelled figure beside each complex concept that depends on a graph, geometry, or changing state, and tie its labels to a worked example.

1. Read the completed day straight through from each GATE stem to the last practice item. Mark any term, symbol, figure label, algorithm step, or piece of notation that the reading uses before teaching it. Check the additions themselves for further unexplained terms.
2. Reopen the supplied textbooks, including earlier sections and other listed supporting books. Bring in the shortest relevant definition or example, preserving textbook wording where it reads clearly. Introduce it in the main reading before its first explanatory use. Keep the exam wording, options, code and equations as printed. Put source page references and figure provenance in the day index or source map.
3. For an algorithm, explain what problem it solves, what information it keeps, and how it takes a step before introducing a specific property. For example, before admissibility, introduce states, path cost, frontier, expansion, best-first selection, and the A* score. For a formula, define each symbol and what it measures. For a figure, explain the terms it labels.
4. Confirm that someone starting with the day’s notes can follow each explanation and attempt each exercise. Add a brief plain-language bridge for necessary context when the supplied pages lack a standalone definition. Fold the material into topic headings. Rebuild both editions after any additions.

## Design and build

1. Use **GPT Image for a fresh cover and original interior design every new day**. The visual identity should change in palette, typography, or composition. Generate one single-column and one two-column layout reference for the same day. Use that day’s cover for both editions. Save final references in `textbook-designs/`.
2. Extract and check relevant book figures when they exist. Use GPT Image in **2×2 sheets** for sets of teaching figures, with generous centre gutters for cropping. Specify the relationships and exact labels in the prompt. Crop and embed the checked panels at the worked examples in both editions. Save the prompts and figure provenance. A single exam figure can be regenerated on its own. Compare the result with the official paper or the teaching example, including labels, values, axes, scales, ticks, arrows, coordinates, marker styles and counts. Regenerate teaching panels with material errors. If a generated exam figure differs in any material detail, use a precise redraw or the source crop. Record whether each asset is an official crop, a verified redraw, or an original teaching illustration.
3. Reproduce the reference designs in typeset pages using the verified Markdown as content. Preserve readable equations, monospaced code, and correctly scaled figures. Create `dayN_textbook.pdf` and `dayN_textbook_adapt.pdf`. Use a LaTeX compiler if available and keep editable source when producing it. The Day 1 fallback used ReportLab for page composition and MathJax for LaTeX equations.
4. Render both PDFs page by page. Check the cover, gutters, text size, reading order, figure legibility, and breaks around headings, code, tables, and exercises. Fix large gaps and short spillover pages. Pair a figure with the small block it explains when that saves room at a readable size. Let longer lessons flow onto the following page where needed. Compare the four stems, options and figures with the exam pages, and confirm the PDFs contain all four readings and no GATE worked-solution section.
5. Inspect the PDF streams for size. Recompress the cover and color illustrations at their native dimensions where possible. Keep the text and formula streams lossless. Reopen the final copies, check page counts and bookmarks, and report the sizes.
