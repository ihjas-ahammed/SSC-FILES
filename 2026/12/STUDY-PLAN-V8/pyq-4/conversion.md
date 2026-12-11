# Calicut University PYQ PDF → Printable HTML Conversion Guide

This guide documents the exact standard used to convert University of Calicut question paper PDFs (CBCSS, CUCBCSS, PG, and CUFYUGP) into lightweight, semantic, A4-printable HTML files that visually reproduce the original exam papers and round-trip cleanly back to PDF via `html2pdf` (browser print / headless Chromium `--print-to-pdf` / `html2pdf.js`).

## 1. Design Principles

1. **Exact A4 Page Fidelity**: Each original PDF page is wrapped in `<section class="paper-page">`. Screen preview shows paper cards on a neutral background; `@media print` sets `@page { size: A4; margin: 13mm 16mm 14mm 16mm; }` and applies `break-after: page` between `.paper-page` blocks so printed PDFs preserve the original pagination (`(Pages : N)`, `Turn over`, running page numbers, and QP codes).
2. **No Raster Scans**: Scanned pages are transcribed verbatim (never paraphrased or renumbered). Equations use Unicode/HTML + **MathJax v3 (`tex-svg.js`)**; all circuits, logic gates, graphs, waveforms, and geometric/crystal diagrams are hand-coded as crisp **inline `<svg>`**; tables and Karnaugh maps use semantic HTML `<table>`.
3. **Offline-Resilient Math**: Simple expressions (`x²`, `H₂O`, `α`, `β`, `ΔS`, `10⁻²³`, `Ω`, `Å`) use native HTML `<sup>`/`<sub>` and Unicode symbols so the file remains readable offline, while fractions, integrals, limits, matrices, and complex formulas use MathJax delimiters `\( ... \)` and `\[ ... \]`.
4. **Zero Modification of Content**: Preserve original spellings, typos/quirks (optional `[sic]` avoided unless unclear), question numbering, mark distributions (`(Ceiling 20)`, `(5 × 4 = 20 marks)`), admission notes, and instructions verbatim. Omit printer/barcode footer stamps (random 6-digit + 4-digit print batch numbers at bottom-left of scanned sheets).

---

## 2. Canonical HTML + CSS Template

Use this skeleton for every paper:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title><!-- e.g. PHY6B10/APH 6B 10 — THERMODYNAMICS (March 2025) --></title>
  <script>
    window.MathJax = {
      tex: { inlineMath: [['\\(', '\\)']], displayMath: [['\\[', '\\]']] },
      svg: { fontCache: 'global' }
    };
  </script>
  <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
  <style>
    @page {
      size: A4;
      margin: 13mm 16mm 14mm 16mm;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      padding: 16px;
      background: #e9ecef;
      color: #000;
      font-family: "Times New Roman", Times, "Liberation Serif", Georgia, serif;
      font-size: 10.5pt;
      line-height: 1.38;
    }
    .paper-page {
      width: 210mm;
      min-height: 297mm;
      margin: 0 auto 18px auto;
      padding: 13mm 16mm 14mm 16mm;
      background: #fff;
      box-shadow: 0 2px 10px rgba(0,0,0,0.12);
      display: flex;
      flex-direction: column;
    }
    .page-body { flex: 1; }
    .top-bar {
      display: grid;
      grid-template-columns: 1fr auto 1fr;
      align-items: start;
      font-size: 10pt;
      margin-bottom: 6px;
    }
    .qp-code { font-weight: bold; }
    .pages-count { text-align: center; }
    .candidate-box {
      justify-self: end;
      text-align: left;
      line-height: 1.45;
    }
    .fyugp-top {
      display: flex;
      justify-content: space-between;
      font-size: 10pt;
      margin-bottom: 4px;
    }
    .fyugp-cand {
      text-align: right;
      font-size: 10pt;
      line-height: 1.4;
      margin-bottom: 6px;
    }
    .exam-header {
      text-align: center;
      margin: 4px 0 8px 0;
    }
    .exam-header .title { font-weight: bold; font-size: 11pt; }
    .exam-header .sub { font-size: 10.5pt; }
    .exam-header .course { font-weight: bold; font-size: 10.5pt; margin-top: 2px; }
    .meta-row {
      display: flex;
      justify-content: space-between;
      font-size: 10pt;
      margin: 6px 0;
    }
    .symbols-note {
      text-align: center;
      font-style: italic;
      font-size: 9.8pt;
      margin: 4px 0 6px 0;
    }
    .cont-header {
      display: grid;
      grid-template-columns: 1fr auto 1fr;
      font-size: 10pt;
      margin-bottom: 10px;
    }
    .cont-header .pno { grid-column: 2; text-align: center; }
    .cont-header .qpc { grid-column: 3; text-align: right; font-weight: bold; }
    .sec-head {
      text-align: center;
      font-weight: bold;
      font-size: 10.5pt;
      margin: 10px 0 2px 0;
    }
    .sec-inst {
      text-align: center;
      font-style: italic;
      font-size: 9.8pt;
      margin: 0 0 8px 0;
    }
    .q-row {
      display: grid;
      grid-template-columns: 28px 1fr;
      column-gap: 6px;
      margin: 0 0 6px 0;
      align-items: start;
      break-inside: avoid;
    }
    .q-num { font-weight: normal; }
    .q-text { text-align: justify; }
    .sub-list { margin: 3px 0 0 18px; }
    .sub-item { margin: 2px 0; }
    .opts-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 2px 16px;
      margin-top: 3px;
    }
    .marks-end {
      text-align: right;
      font-size: 10pt;
      margin: 4px 0 8px 0;
    }
    .turn-over {
      text-align: right;
      font-weight: bold;
      font-style: italic;
      font-size: 10pt;
      margin-top: 8px;
    }
    .blank {
      display: inline-block;
      min-width: 72px;
      border-bottom: 1px solid #000;
      vertical-align: baseline;
    }
    .diagram-wrap {
      margin: 8px 0 6px 0;
      text-align: center;
    }
    table.exam-tbl {
      border-collapse: collapse;
      margin: 6px auto;
      font-size: 9.8pt;
    }
    table.exam-tbl th, table.exam-tbl td {
      border: 1px solid #000;
      padding: 3px 8px;
      text-align: center;
    }
    @media print {
      body {
        margin: 0;
        padding: 0;
        background: #fff;
      }
      .paper-page {
        width: auto;
        min-height: 0;
        margin: 0;
        padding: 0;
        box-shadow: none;
        break-after: page;
        page-break-after: always;
      }
      .paper-page:last-child {
        break-after: auto;
        page-break-after: auto;
      }
    }
  </style>
</head>
<body>
  <section class="paper-page">
    <div class="page-body">
      <!-- Page 1 Header + Questions -->
    </div>
    <div class="turn-over">Turn over</div>
  </section>

  <section class="paper-page">
    <div class="page-body">
      <div class="cont-header">
        <span class="pno">2</span>
        <span class="qpc"><!-- QP CODE --></span>
      </div>
      <!-- Page 2 Questions -->
    </div>
  </section>
</body>
</html>
```

---

## 3. Inline SVG Guidelines (Circuits, Logic Gates, Graphs)

Keep inline SVGs monochrome (`stroke="#000"`, `fill="none"` or `#fff`/`#000`), crisp `stroke-width="1.3"`, and explicit `viewBox` + `width`/`height` attributes:
- **Op-Amp triangle**: `<polygon points="60,20 60,90 125,55" fill="none" stroke="#000" stroke-width="1.4"/>` with `−` / `+` labels inside.
- **Resistor zigzag**: Clean path `M 0,0 l 5,-5 l 6,10 l 6,-10 l 6,10 l 6,-10 l 5,5`.
- **Logic gates (AND, OR, NOT, NAND, NOR, XOR)** and **Flip-Flop blocks**: Use clean SVG rectangles/arcs/bubbles with crisp labels inside (`"Times New Roman", serif`).
- **PV / TS / Lattice diagrams**: Axes with arrowheads (`<marker id="arrow">`), smooth `<path>` curves, and text labels for states `(P, V)` / `(T, S)` / planes `(hkl)`.
- Place every `<svg>` inside `<div class="diagram-wrap">...</div>` below the question text.

---

## 4. Verification & `html2pdf` Round-Trip Command

Before deleting any source `.pdf`:

1. Render PDF from the generated `.html` using headless Chrome or Edge (passing an isolated `--user-data-dir` so headless execution does not conflict with any running browser profile, and `--virtual-time-budget=3000` so MathJax finishes SVG rendering):
   ```powershell
   & "C:\Program Files\Google\Chrome\Application\chrome.exe" `
     --headless --disable-gpu --no-pdf-header-footer `
     --user-data-dir="$env:TEMP\chrome_html2pdf" `
     --virtual-time-budget=3000 `
     --print-to-pdf="output.pdf" `
     "file:///C:/path/to/paper.html"
   ```
   *(Microsoft Edge at `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe` accepts the exact same flags.)*
2. Verify `output.pdf` exists, has size > 0, expected page count (`fitz.open("output.pdf")`), and clean layout.
3. Delete the original source `.pdf` only after verification succeeds.

*(Note: For client-side JS conversion, standard `window.print()` -> Save as PDF or `html2pdf.js` targeting `document.body` renders identical A4 pagination because `.paper-page` already encodes A4 dimensions and `break-after: page`.)*
