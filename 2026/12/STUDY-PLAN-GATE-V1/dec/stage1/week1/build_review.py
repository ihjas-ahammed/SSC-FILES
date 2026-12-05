"""Build the Week 1 Weekend Review Textbook (1-column and 2-column A4 PDFs)
from scratch using the dedicated sources in review_sources/.
"""
import argparse
from html import escape
from pathlib import Path
import re
import subprocess
import tempfile

import markdown
import pymupdf

WEEK = Path(__file__).resolve().parent
SRC = WEEK / "review_sources"

# Expected flagged problem numbers per reading (matches make_review.md & day*/review.md)
FLAGGED = {
    "1.1": {2}, "1.2": {7}, "1.3": {3}, "1.4": {1, 3, 4},
    "2.1": {1, 2, 3, 4}, "2.2": {1, 4}, "2.3": {5}, "2.4": {3, 4},
    "3.1": {4}, "3.2": {3, 4}, "3.3": {4}, "3.4": {1, 2, 3, 4},
    "4.1": set(), "4.2": {1, 2, 3, 4}, "4.3": set(), "4.4": {1, 2, 3, 4},
    "5.1": {2, 3}, "5.2": {2, 3}, "5.3": set(), "5.4": {1, 2, 3, 4},
}
NO_EXTRA_EXAMPLES = {"4.1", "4.3", "5.2", "5.3"}

# Map each bolded definition term in Concept Review to its cue asset in review_sources/term-cues/
CUE_TERMS = {
    "domain": ("domain.jpg", "Number line showing domain starting at zero"),
    "vertical shift": ("vertical-shift.jpg", "Lower dashed parabola shifted vertically upward"),
    "reflection": ("reflection.jpg", "Curve mirrored across the horizontal axis"),
    "weight vector": ("weight-vector.svg", "Weight vector normal to the separating line pointing into + region"),
    "decision boundary": ("decision-boundary.jpg", "Straight boundary separating two classes"),
    "likelihood function": ("likelihood-function.jpg", "Candidate bell curves scored over fixed data points"),
    "joint probability": ("joint-probability.jpg", "Highlighted joint cell inside a two-way table"),
    "marginal probability": ("marginal-probability.jpg", "Highlighted row/column total along table edge"),
    "posterior": ("posterior.svg", "Prior multiplied by likelihood normalized to sum to 1"),
    "state": ("state.jpg", "Puzzle configuration snapshot representing a state"),
    "frontier": ("frontier.jpg", "Boundary ring of unexpanded candidate nodes"),
    "heuristic": ("heuristic.jpg", "Straight-line estimate compared to true winding path"),
    "admissible": ("admissible.jpg", "Estimate bar sitting below the true-cost ceiling"),
    "pointwise maximum": ("pointwise-maximum.jpg", "Upper envelope tracing the larger of two curves"),
    "intensity": ("intensity.jpg", "Three ascending thermometer bars showing rising degree"),
    "permutation": ("permutation.jpg", "Three distinct shapes placed into ordered slots 1, 2, 3"),
    "alias": ("alias.jpg", "Two variable tags pointing to the same list object"),
    "Bernoulli trial": ("bernoulli-trial.jpg", "Single trial branching into success p and failure 1-p"),
    "binomial distribution": ("binomial-distribution.jpg", "Discrete histogram across counts 0 to 4"),
    "affine transformation": ("affine-transformation.jpg", "Line through origin shifted upward by intercept b"),
    "distance tie": ("distance-tie.jpg", "Circle around query touching two equidistant points"),
    "Entropy": ("entropy.jpg", "Mixed 50-50 jar beside a pure zero-uncertainty jar"),
    "Conditional entropy": ("conditional-entropy.jpg", "Parent set split into two child buckets"),
    "Information gain": ("information-gain.jpg", "Reduction from parent bar to weighted child bar"),
    "conditional": ("conditional.jpg", "Truth table showing only T->F fails"),
    "tautology": ("tautology.jpg", "All four rows marked true"),
    "contradiction": ("contradiction.jpg", "All four rows marked false"),
    "Breadth-first search": ("breadth-first-search.jpg", "Tree explored level by level top to bottom"),
    "Depth-first search": ("depth-first-search.jpg", "Tree explored down the leftmost branch first"),
    "goal test": ("goal-test.jpg", "Magnifying glass checking a node against the goal flag"),
    "disjoint events": ("disjoint-events.jpg", "Two non-overlapping event circles in sample space"),
    "indicator": ("indicator.jpg", "Toggle returning 1 inside event A and 0 outside"),
    "covariance": ("covariance.jpg", "Scatter points trending together around mean crosshairs"),
    "weighted mean": ("weighted-mean.jpg", "Balance beam with stacked frequency weights"),
    "Universal quantifier": ("universal-quantifier.jpg", "Lens covering every domain item marked true"),
    "contrapositive": ("contrapositive.jpg", "Forward rule mirrored to negated reversed arrow"),
}

# Build case-exact regex matching <strong>Term</strong> for cue attachment
CUE_LOOKUP = {k: v for k, v in CUE_TERMS.items()}


def inline_svg(rel_path, cls="diagram-svg"):
    svg = (SRC / rel_path).read_text().strip()
    return f'<div class="{cls}">{svg}</div>'


def render_md(text, attach_cues=False, used_cues=None):
    """Convert Markdown + LaTeX + fenced code + diagram placeholders to HTML."""
    formulae = []

    def protect_math(m):
        block, inline = m.groups()
        idx = len(formulae)
        tex = escape((block or inline).strip(), quote=True)
        tag = "div" if block is not None else "span"
        cls = "math-display" if block is not None else "math-inline"
        formulae.append(f'<{tag} class="{cls}" data-tex="{tex}"></{tag}>')
        return f'<{tag} data-math-ph="{idx}"></{tag}>'

    text = re.sub(r"\$\$([\s\S]+?)\$\$|\$([^$\n]+)\$", protect_math, text)

    # Protect fenced code blocks before markdown conversion
    codes = []

    def protect_code(m):
        idx = len(codes)
        codes.append(f'<pre><code>{escape(m[1].strip())}</code></pre>')
        return f'<div data-code-ph="{idx}"></div>'

    text = re.sub(r"```(?:python)?\n(.*?)\n```", protect_code, text, flags=re.S)

    html = markdown.markdown(text.strip(), extensions=["tables"])
    html = re.sub(r'<(div|span) data-math-ph="(\d+)"></\1>', lambda m: formulae[int(m[2])], html)
    html = re.sub(r'<div data-code-ph="(\d+)"></div>', lambda m: codes[int(m[1])], html)

    # Replace standard markdown diagram images (worked examples, blended solutions, etc.)
    def replace_md_img(m):
        attrs = m.group(1)
        src_m = re.search(r'src="([^"]+)"', attrs)
        alt_m = re.search(r'alt="([^"]*)"', attrs)
        if not src_m:
            return m.group(0)
        src = src_m.group(1)
        alt = alt_m.group(1) if alt_m else ""
        if not src.startswith("review_sources/"):
            return m.group(0)
        full = WEEK / src
        assert full.exists(), f"Missing image asset: {src}"
        fname = Path(src).name
        fig_cls = "we-fig" if fname.startswith("ex_") else ("sol-fig" if fname.startswith("sol_") else "teach-fig")
        if src.endswith(".svg"):
            rel = src.removeprefix("review_sources/")
            return f'<figure class="{fig_cls}">{inline_svg(rel, "diagram-svg")}</figure>'
        return f'<figure class="{fig_cls}"><img src="{escape(src, quote=True)}" alt="{escape(alt, quote=True)}"></figure>'

    html = re.sub(r'<p>\s*<img\s+([^>]+?)\s*/?>\s*</p>', replace_md_img, html)

    # Pair each Worked Example with its immediately following worked-example figure
    html = re.sub(
        r'(<p><strong>Worked example[\s\S]*?)(<figure class="we-fig">[\s\S]*?</figure>)',
        lambda m: f'<div class="worked-ex"><div class="we-body">{m.group(1)}</div>{m.group(2)}</div>',
        html,
    )

    # Replace diagram tokens
    if "{{SKETCH_GRID}}" in html:
        grid = '<div class="sketch-grid">' + "".join(
            inline_svg(f"diagrams/sketch-{i}.svg", "sketch-cell") for i in range(1, 11)
        ) + "</div>"
        html = html.replace("<p>{{SKETCH_GRID}}</p>", grid).replace("{{SKETCH_GRID}}", grid)

    if "{{Q63_PLOT}}" in html:
        fig = f'<figure class="exam-fig">{inline_svg("diagrams/q63_plot.svg")}</figure>'
        html = html.replace("<p>{{Q63_PLOT}}</p>", fig).replace("{{Q63_PLOT}}", fig)

    if "{{Q10_CHART}}" in html:
        fig = f'<figure class="exam-fig">{inline_svg("diagrams/q10_chart.svg")}</figure>'
        html = html.replace("<p>{{Q10_CHART}}</p>", fig).replace("{{Q10_CHART}}", fig)

    if "{{TEACHING_ASTAR}}" in html:
        fig = '<figure class="teach-fig"><img src="review_sources/diagrams/teaching_astar.jpg" alt="A* search frontier diagram"></figure>'
        html = html.replace("<p>{{TEACHING_ASTAR}}</p>", fig).replace("{{TEACHING_ASTAR}}", fig)

    if "{{TEACHING_KNN}}" in html:
        fig = f'<figure class="teach-fig">{inline_svg("diagrams/teaching_knn.svg")}</figure>'
        html = html.replace("<p>{{TEACHING_KNN}}</p>", fig).replace("{{TEACHING_KNN}}", fig)

    if "{{TEACHING_BFSDFS}}" in html:
        fig = '<figure class="teach-fig"><img src="review_sources/diagrams/teaching_bfsdfs.jpg" alt="BFS vs DFS goal-test tree"></figure>'
        html = html.replace("<p>{{TEACHING_BFSDFS}}</p>", fig).replace("{{TEACHING_BFSDFS}}", fig)

    if "{{TEACHING_COINS}}" in html:
        fig = '<figure class="teach-fig"><img src="review_sources/diagrams/teaching_coins.jpg" alt="Four-toss outcome overlap diagram"></figure>'
        html = html.replace("<p>{{TEACHING_COINS}}</p>", fig).replace("{{TEACHING_COINS}}", fig)

    if attach_cues:
        def attach_block(m):
            tag, inner = m.group(1), m.group(2)
            strongs = re.findall(r"<strong>([^<]+)</strong>", inner)
            imgs = []
            seen_here = set()
            for s in strongs:
                if s in CUE_LOOKUP and s not in seen_here:
                    fname, alt = CUE_LOOKUP[s]
                    if fname.endswith(".svg"):
                        svg = (SRC / "term-cues" / fname).read_text().strip()
                        imgs.append(f'<span class="cue-svg" title="{escape(s)}">{svg}</span>')
                    else:
                        imgs.append(f'<img src="review_sources/term-cues/{fname}" alt="{escape(alt)}">')
                    seen_here.add(s)
                    if used_cues is not None:
                        used_cues.add(s)
            if not imgs:
                return m.group(0)
            return f'<{tag}><span class="term-def"><span class="term-cues">{"".join(imgs)}</span><span>{inner}</span></span></{tag}>'

        html = re.sub(r"<(p|li)>(.*?)</\1>", attach_block, html, flags=re.S)

    return html


def parse_practice(practice_md):
    blocks = re.split(r"(?m)^### Q", practice_md.strip())[1:]
    items = []
    for idx, blk in enumerate(blocks, 1):
        num_line, rest = blk.split("\n", 1)
        assert int(num_line.strip()) == idx, f"Expected Q{idx}, got Q{num_line}"
        prompt_part, after_prompt = rest.split("**Solution.**", 1)
        prompt_md = prompt_part.replace("**Prompt.**", "", 1).strip()
        sol_part, try_part = after_prompt.split("**Try independently:**", 1)
        sol_md = sol_part.strip()
        follow_lines = [ln.strip() for ln in try_part.strip().splitlines() if ln.strip().startswith("- ")]
        items.append((idx, prompt_md, sol_md, follow_lines))
    return items


def compose():
    toc_days = []
    chapters_html = []
    checks_html = []
    used_cues = set()
    totals = {"readings": 0, "examples": 0, "originals": 0, "flagged": 0, "followups": 0}
    outline_tree = []

    for day in range(1, 6):
        raw = (SRC / f"day{day}.md").read_text()
        secs = re.split(r"(?m)^# ", raw.strip())
        secs = [s for s in secs if s.strip()]
        assert len(secs) == 4, f"Day {day} has {len(secs)} sections"

        day_links = []
        day_outline = []
        for idx_in_day, sec in enumerate(secs, 1):
            first_line, body = sec.split("\n", 1)
            sec_id, title = first_line.strip().split(" ", 1)
            assert sec_id == f"{day}.{idx_in_day}", sec_id

            meta_m = re.search(r"> \*\*Discipline:\*\* (.*?) · \*\*Source:\*\* (.*)", body)
            assert meta_m, f"Missing meta in {sec_id}"
            discipline, source_exam = meta_m.group(1).strip(), meta_m.group(2).strip()

            _, rest = body.split("## Exam Question & Solution\n", 1)
            exam_part, rest = rest.split("\n## Similar GATE-Style Question\n", 1)
            sim_part, rest = rest.split("\n## Concept Review\n", 1)
            concept_part, practice_part = rest.split("\n## Practice Review\n", 1)

            exam_q_md, exam_sol_md = exam_part.split("\n**Worked solution.**", 1)
            sim_q_md, sim_ans_md = sim_part.split("\n**Answer check:**", 1)

            # Verify 4 worked examples on requested topics
            worked_count = len(re.findall(r"\*\*Worked example \d+", concept_part))
            if sec_id not in NO_EXTRA_EXAMPLES:
                assert worked_count == 4, f"{sec_id} has {worked_count} worked examples (expected 4)"
            totals["examples"] += worked_count

            practice_items = parse_practice(practice_part)
            anchor = f"sec-{sec_id.replace('.', '-')}"
            day_links.append(f'<li><a href="#{anchor}"><span class="toc-id">{sec_id}</span> {escape(title)} <small>({escape(source_exam)})</small></a></li>')
            day_outline.append((sec_id, title, anchor))

            # Build reading HTML
            exam_html = render_md(exam_q_md.strip())
            # Style short MCQ options cleanly (only when list begins with (A))
            exam_html = re.sub(r"<ul>(\s*<li>(?:\s*<strong>)?\(A\))", r'<ul class="options">\1', exam_html, count=1)
            sol_html = render_md("**Worked solution.** " + exam_sol_md.strip())
            sim_html = re.sub(r"<ul>(\s*<li>(?:\s*<strong>)?\(A\))", r'<ul class="options">\1', render_md(sim_q_md.strip()), count=1)
            concept_html = render_md(concept_part.strip(), attach_cues=True, used_cues=used_cues)

            prac_blocks = []
            check_lines = [f'<p class="chk-gate"><b>Similar GATE-Style:</b> {render_md(sim_ans_md.strip()).removeprefix("<p>").removesuffix("</p>")}</p>']
            for qnum, p_md, s_md, follow_lines in practice_items:
                expected_follow = 4 if qnum in FLAGGED[sec_id] else 1
                assert len(follow_lines) == expected_follow, f"{sec_id} Q{qnum}: got {len(follow_lines)}, expected {expected_follow}"
                totals["originals"] += 1
                totals["flagged"] += int(expected_follow == 4)
                totals["followups"] += len(follow_lines)

                p_html = render_md(p_md)
                s_html = render_md("**Solution.** " + s_md)
                try_html_list = []
                chk_items = []
                for j, fl in enumerate(follow_lines, 1):
                    # Format: - **n.j** ask || ans
                    fl_body = fl[2:].strip()
                    ask_md, ans_md = fl_body.split(" || ", 1)
                    try_html_list.append(f'<li class="try-item">{render_md(ask_md).removeprefix("<p>").removesuffix("</p>")}</li>')
                    m_id = re.match(r"\*\*(\d+\.\d+)\*\*\s*(.*)", ask_md)
                    ident = m_id.group(1) if m_id else f"{qnum}.{j}"
                    ans_html = render_md(ans_md).removeprefix("<p>").removesuffix("</p>")
                    chk_items.append(f'<span><b>{ident}</b> {ans_html}</span>')
                check_lines.append(f'<p class="chk-row">{" · ".join(chk_items)}</p>')
                prac_blocks.append(
                    f'<div class="prac-item">'
                    f'<h3>Q{qnum}</h3>{p_html}'
                    f'<div class="prac-sol">{s_html}</div>'
                    f'<div class="try-box"><h4>Try independently</h4><ul class="try-list">{"".join(try_html_list)}</ul></div>'
                    f'</div>'
                )

            checks_html.append(
                f'<div class="check-card">'
                f'<h3>{sec_id} {escape(title)}</h3>'
                f'{"".join(check_lines)}'
                f'</div>'
            )

            day_break = ' day-start' if idx_in_day == 1 else ''
            chapters_html.append(f"""
            <article id="{anchor}" class="chapter{day_break}">
              <div class="chap-lead">
                <header class="chap-head">
                  <div class="eyebrow"><span class="badge">DAY {day:02d} · {sec_id}</span> {escape(discipline)} · {escape(source_exam)}</div>
                  <h1>{escape(title)}</h1>
                </header>
              </div>
              <div class="chap-body">
                <section class="exam-box">
                  <h2>Exam Question · {escape(source_exam)}</h2>
                  {exam_html}
                </section>
                <section class="sol-box">
                  {sol_html}
                </section>
                <section class="sim-box">
                  <h3>Similar GATE-Style Question <span class="tag">Check at back</span></h3>
                  {sim_html}
                </section>
                <section class="concept-box">
                  <h2>Concept Review</h2>
                  {concept_html}
                </section>
                <section class="practice-box">
                  <h2>Practice Review</h2>
                  {"".join(prac_blocks)}
                </section>
              </div>
            </article>""")
            totals["readings"] += 1

        toc_days.append(f'<div class="toc-day"><h3>Day {day}</h3><ul>{"".join(day_links)}</ul></div>')
        outline_tree.append((day, day_outline))

    missing_cues = set(CUE_TERMS.keys()) - used_cues
    assert not missing_cues, f"Unused cues: {missing_cues}"
    all_chaps_html = "".join(chapters_html)
    worked_ex_wrapped = all_chaps_html.count('<div class="worked-ex">')
    sol_figs_count = all_chaps_html.count('<figure class="sol-fig">')
    assert worked_ex_wrapped == totals["examples"] == 64, (
        f"Expected 64 wrapped worked examples with images, got wrapped={worked_ex_wrapped}, examples={totals['examples']}"
    )
    print(
        "Verified counts:", totals,
        "| Cues attached:", len(used_cues),
        "| Worked-ex figures:", worked_ex_wrapped,
        "| Blended solution figures:", sol_figs_count,
        flush=True,
    )

    toc_html = (
        '<section id="contents" class="contents">'
        '<header class="chap-head"><div class="eyebrow"><span class="badge">WEEK 1</span> STUDY MAP</div><h1>Contents</h1></header>'
        f'<div class="toc-grid">{"".join(toc_days)}</div>'
        '<p class="toc-back"><a href="#answers">→ Independent Practice &amp; Similar GATE-Style Answer Checks</a></p>'
        '</section>'
    )
    answers_html = (
        '<article id="answers" class="chapter day-start">'
        '<header class="chap-head"><div class="eyebrow"><span class="badge">BACK MATTER</span> SOLUTIONS CHECK</div>'
        '<h1>Answer Checks</h1></header>'
        f'<div class="checks-wrap">{"".join(checks_html)}</div>'
        '</article>'
    )
    return toc_html + all_chaps_html + answers_html, outline_tree


CSS = """
@page {
  size: A4;
  margin: 13mm 13mm 14mm;
  @top-left {
    content: "GATE DA  /  WEEK 1 WEEKEND REVIEW";
    font: 700 7.5pt Arial, sans-serif;
    letter-spacing: 0.08em;
    color: #2e6f5e;
    border-bottom: 0.35mm solid #c85a32;
    padding-bottom: 1.8mm;
    margin-bottom: 2.5mm;
  }
  @top-right {
    content: "DAYS 1–5";
    font: 700 7.5pt Arial, sans-serif;
    letter-spacing: 0.08em;
    color: #122620;
    border-bottom: 0.35mm solid #c85a32;
    padding-bottom: 1.8mm;
    margin-bottom: 2.5mm;
  }
  @bottom-right {
    content: counter(page);
    font: 700 8pt Arial, sans-serif;
    color: #122620;
  }
}
@page cover {
  size: 210mm 297mm;
  margin: 0;
  background: #122620;
  @top-left { content: none; }
  @top-right { content: none; }
  @bottom-right { content: none; }
}
* { box-sizing: border-box; }
html { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
body {
  margin: 0;
  color: #1c2d27;
  background: #ffffff;
  font: 10.8pt/1.48 Georgia, "DejaVu Serif", serif;
  overflow-x: clip;
}
strong, b { color: #0b1915; font-weight: 700; }

/* Cover */
.cover {
  page: cover;
  width: 210mm;
  height: 296.8mm;
  margin: 0;
  padding: 20mm 18mm;
  overflow: hidden;
  break-after: page;
  background: #122620 url("review_sources/textbook-designs/cover.jpg") center/cover no-repeat;
  color: #faf7f0;
}
.cover .series { font: 700 9.5pt Arial, sans-serif; letter-spacing: 0.15em; color: #d4a24c; }
.cover .rule { width: 38mm; height: 0.7mm; background: #c85a32; margin: 4.5mm 0; }
.cover h1 { font: 700 38pt/1.05 Georgia, serif; color: #faf7f0; margin: 0; letter-spacing: -0.02em; }
.cover .sub { font: 12.5pt/1.35 Arial, sans-serif; color: #d9e5df; margin: 4.5mm 0 0; }
.cover .edition {
  display: inline-block;
  margin-top: 4.5mm;
  padding: 1.3mm 3.2mm;
  border: 0.35mm solid #d4a24c;
  border-radius: 1mm;
  font: 700 8.2pt Arial, sans-serif;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: #f6e7c4;
  background: rgba(18, 38, 32, 0.78);
}

/* Contents */
.contents { break-before: page; }
.toc-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 3.5mm 6mm; margin-top: 2mm; }
.toc-day h3 { margin: 2mm 0 1mm; font: 700 11.4pt Arial, sans-serif; color: #c85a32; border-bottom: 0.3mm solid #d6ddd8; padding-bottom: 0.7mm; }
.toc-day ul { list-style: none; padding: 0; margin: 0; }
.toc-day li { margin: 1mm 0; font-size: 9.8pt; line-height: 1.3; }
.toc-day small { color: #4c615b; font-family: Arial, sans-serif; font-size: 8.6pt; }
.toc-id { font: 700 9.2pt Arial, sans-serif; color: #2e6f5e; margin-right: 1.5mm; }
.toc-back { margin-top: 4.5mm; font: 700 10.2pt Arial, sans-serif; }
a { color: #122620; text-decoration: none; }

/* Chapters */
.chapter { margin-top: 5.5mm; }
.chapter.day-start { break-before: page; margin-top: 0; }
.chap-lead { break-after: avoid; break-inside: avoid; }
.chap-head { break-after: avoid; break-inside: avoid; border-bottom: 0.45mm solid #c85a32; padding-bottom: 1.8mm; margin-bottom: 2.8mm; }
.eyebrow { font: 700 8.6pt Arial, sans-serif; letter-spacing: 0.06em; text-transform: uppercase; color: #2e6f5e; }
.badge { display: inline-block; background: #122620; color: #faf7f0; padding: 0.7mm 1.8mm; border-radius: 1mm; margin-right: 2mm; }
.chap-head h1 { font: 700 20pt/1.12 Georgia, serif; color: #122620; margin: 1.2mm 0 0; }

h2 { font: 700 12.4pt/1.22 Georgia, serif; color: #122620; margin: 3.6mm 0 1.5mm; break-after: avoid; }
h3 { font: 700 10.8pt/1.22 Arial, sans-serif; color: #2e6f5e; margin: 2.8mm 0 1.1mm; break-after: avoid; }
h4 { font: 700 9.2pt/1.2 Arial, sans-serif; color: #c85a32; margin: 2mm 0 0.8mm; text-transform: uppercase; letter-spacing: 0.04em; break-after: avoid; }
p { margin: 0 0 1.9mm; orphans: 2; widows: 2; }
ul, ol { margin: 0.9mm 0 1.9mm; padding-left: 5.2mm; }
li { margin: 0 0 1.2mm; }

/* Callout Boxes */
.exam-box { background: #faf1dc; border-left: 0.9mm solid #c85a32; padding: 2.5mm 3.2mm; margin: 0 0 2.4mm; border-radius: 0.8mm; break-inside: avoid; }
.exam-box h2 { margin-top: 0; font-size: 11.2pt; color: #122620; }
.sol-box { background: #ebf3ef; border-left: 0.9mm solid #2e6f5e; padding: 2.4mm 3.2mm; margin: 0 0 2.4mm; border-radius: 0.8mm; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.sim-box { background: #fcfaf5; border: 0.35mm solid #b9c7c1; padding: 2.4mm 3.2mm; margin: 0 0 2.5mm; border-radius: 0.8mm; break-inside: avoid; }
.sim-box h3 { margin-top: 0; color: #122620; font-size: 10.5pt; }
.tag { float: right; font: 700 8pt Arial, sans-serif; color: #c85a32; background: #faf1dc; padding: 0.4mm 1.5mm; border-radius: 0.8mm; }
.options { list-style: none; padding-left: 0; margin: 1.3mm 0 0; display: flex; flex-wrap: wrap; gap: 0.9mm 5.5mm; }
.options li { margin: 0; }

/* Concept & Cues */
.term-def { display: grid; grid-template-columns: auto minmax(0, 1fr); gap: 3.4mm; align-items: start; margin: 1.6mm 0; break-inside: avoid; max-width: 100%; }
.term-def > span:last-child { min-width: 0; overflow-wrap: break-word; }
.term-cues { display: flex; gap: 1.2mm; align-items: center; }
.term-cues img, .cue-svg svg { display: block; width: 24mm; height: 24mm; object-fit: contain; border-radius: 1mm; border: 0.25mm solid #d6ddd8; background: #ffffff; }

/* Worked Example Paired Panels */
.worked-ex {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 68mm;
  gap: 3.5mm;
  align-items: center;
  background: #fcfaf5;
  border: 0.25mm solid #d6ddd8;
  border-left: 0.7mm solid #d4a24c;
  border-radius: 0.8mm;
  padding: 2mm 2.6mm;
  margin: 2mm 0;
  break-inside: avoid;
}
.we-body { min-width: 0; overflow-wrap: break-word; }
.we-body p:last-child, .we-body .math-display:last-child { margin-bottom: 0; }
.we-fig { margin: 0; text-align: center; }
.we-fig svg { width: 100%; max-width: 68mm; height: auto; display: block; margin: auto; }
.we-fig img { width: 100%; max-width: 68mm; max-height: 52mm; object-fit: contain; display: block; margin: auto; border-radius: 0.6mm; }

/* Figures, Blended Solutions & Sketches */
figure { margin: 1.8mm auto; text-align: center; break-inside: avoid; }
.teach-fig img { max-width: 92%; max-height: 48mm; object-fit: contain; display: block; margin: auto; }
.exam-fig svg { max-width: 64mm; height: auto; display: block; margin: auto; }
.teach-fig svg { max-width: 72mm; height: auto; display: block; margin: auto; }
.sol-fig { margin: 2mm auto; text-align: center; break-inside: avoid; }
.sol-fig svg { max-width: 94mm; height: auto; display: block; margin: auto; }
.sol-fig img { max-width: 94mm; max-height: 48mm; object-fit: contain; display: block; margin: auto; }
.sketch-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 1.6mm; margin: 1.8mm 0; break-inside: avoid; }
.sketch-cell svg { width: 100%; height: auto; display: block; }

/* Tables & Code */
table { width: 100%; border-collapse: collapse; margin: 1.6mm 0 2.2mm; font: 9.4pt/1.28 Arial, sans-serif; break-inside: avoid; }
th, td { padding: 0.8mm 1.5mm; border-bottom: 0.2mm solid #d6ddd8; text-align: left; }
th { background: #ebf3ef; color: #122620; }
pre { background: #f2f5f3; border-left: 0.5mm solid #2e6f5e; padding: 1.6mm 2.2mm; white-space: pre-wrap; font: 9pt/1.34 monospace; margin: 1.1mm 0 1.6mm; break-inside: avoid; }
code { font: 9.1pt monospace; background: #f2f5f3; padding: 0 0.5mm; box-decoration-break: clone; -webkit-box-decoration-break: clone; overflow-wrap: anywhere; }
pre code { display: block; background: transparent; padding: 0; font: inherit; overflow-wrap: normal; white-space: pre-wrap; }

/* Practice */
.practice-box { background: #f8f5ec; border-top: 0.45mm solid #c85a32; padding: 2.2mm 3mm 1.8mm; margin-top: 2.8mm; }
.practice-box > h2 { margin-top: 0; color: #122620; }
.prac-item { border-bottom: 0.25mm dashed #c9d2ce; padding-bottom: 2.4mm; margin-bottom: 2.6mm; }
.prac-item:last-child { border-bottom: none; margin-bottom: 0; }
.prac-item h3 { margin: 0 0 0.9mm; color: #c85a32; }
.prac-sol { background: #ffffff; border-left: 0.6mm solid #2e6f5e; padding: 2mm 2.6mm; margin: 1.3mm 0; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.try-box { margin-top: 1.3mm; }
.try-list { list-style: none; padding-left: 0; margin: 0.7mm 0 0; }
.try-item { margin: 1mm 0; font-size: 9.9pt; line-height: 1.4; break-inside: avoid; }

/* Back Answer Checks */
#answers .chap-head { margin-bottom: 2mm; padding-bottom: 1.4mm; }
#answers .chap-head h1 { font-size: 18pt; }
.checks-wrap { column-count: 2; column-gap: 5.5mm; }
.check-card { break-inside: avoid; background: #fcfaf5; border: 0.25mm solid #d6ddd8; padding: 1.4mm 2mm; margin-bottom: 1.7mm; font-size: 8.7pt; line-height: 1.28; }
.check-card h3 { margin: 0 0 0.45mm; font-size: 9.2pt; color: #122620; border-bottom: 0.2mm solid #d6ddd8; padding-bottom: 0.3mm; }
.chk-gate { margin: 0 0 0.45mm; color: #2e6f5e; }
.chk-row { margin: 0.28mm 0; }

/* KaTeX */
.math-display { margin: 1.3mm 0; break-inside: avoid; max-width: 100%; }
.katex { font-size: 1em !important; }
.katex-display { margin: 0.9mm 0 !important; }

/* Two-Column Adaptive Edition */
body.two { font-size: 9.8pt; line-height: 1.42; }
body.two .chap-head h1 { font-size: 18.8pt; }
body.two h2 { font-size: 11.4pt; }
body.two h3 { font-size: 10pt; }
body.two h4 { font-size: 8.7pt; }
body.two .exam-box h2 { font-size: 10.4pt; }
body.two .sim-box h3 { font-size: 9.8pt; }
body.two .chap-body { column-count: 2; column-gap: 6mm; column-rule: 0.22mm solid #d6ddd8; overflow-x: clip; }
body.two .exam-box, body.two .sol-box, body.two .sim-box { padding: 1.9mm 2.4mm; }
body.two .prac-sol { padding: 1.6mm 2.2mm; }
body.two .worked-ex { display: block; padding: 1.8mm 2.2mm; margin: 1.8mm 0; }
body.two .we-fig { margin: 1.4mm auto 0.2mm; }
body.two .we-fig svg { max-width: 72mm; }
body.two .we-fig img { max-width: 72mm; max-height: 52mm; }
body.two .sol-fig svg, body.two .sol-fig img { max-width: 76mm; }
body.two .term-def { gap: 2.8mm; }
body.two .term-cues img, body.two .cue-svg svg { width: 20mm; height: 20mm; }
body.two .sketch-grid { grid-template-columns: repeat(2, 1fr); }
body.two .try-item { font-size: 9.2pt; line-height: 1.36; }
body.two table { font-size: 8.5pt; line-height: 1.25; }
body.two th, body.two td { padding: 0.55mm 0.95mm; }
body.two pre { font-size: 8.4pt; line-height: 1.3; }
body.two code { font-size: 8.5pt; }
body.two .teach-fig img { max-height: 38mm; }
body.two .exam-fig svg { max-width: 54mm; }
body.two .teach-fig svg { max-width: 68mm; }
.exam-box, .sol-box, .sim-box, .prac-sol, .concept-box, .practice-box { max-width: 100%; overflow-wrap: break-word; }
.exam-box p:last-child, .sol-box p:last-child, .sim-box p:last-child, .prac-sol p:last-child { margin-bottom: 0; }
"""

RENDER_JS = """
const { chromium } = require(process.argv[1]);
(async () => {
  const browser = await chromium.launch({
    executablePath: process.argv[2], headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage'],
  });
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on('pageerror', err => errors.push(err.message));
    await page.emulateMedia({ media: 'print' });
    await page.goto(process.argv[3]);
    const layoutInfo = await page.evaluate(async () => {
      for (const el of document.querySelectorAll('[data-tex]')) {
        katex.render(el.dataset.tex, el, {
          displayMode: el.classList.contains('math-display'),
          throwOnError: true, output: 'html',
        });
      }
      await document.fonts.ready;
      for (const img of document.images) await img.decode();

      const isTwo = document.body.classList.contains('two');
      function getAvailWidth(el, ignoreCell) {
        if (!ignoreCell) {
          const cell = el.closest('td, th');
          if (cell) {
            const cs = getComputedStyle(cell);
            return Math.max(50, cell.clientWidth - (parseFloat(cs.paddingLeft)||0) - (parseFloat(cs.paddingRight)||0) - 2);
          }
        }
        const chapBody = el.closest('.chap-body');
        const checksWrap = el.closest('.checks-wrap');
        const baseEl = chapBody || checksWrap || el.closest('.contents, .chapter');
        if (!baseEl) return el.parentElement ? el.parentElement.clientWidth : 680;
        let colW = baseEl.clientWidth;
        if ((isTwo && chapBody) || checksWrap) {
          const gap = parseFloat(getComputedStyle(baseEl).columnGap) || 0;
          colW = (baseEl.clientWidth - gap) / 2;
        }
        let chrome = 0;
        let cur = el.parentElement;
        while (cur && cur !== baseEl) {
          const cs = getComputedStyle(cur);
          chrome += (parseFloat(cs.paddingLeft)||0) + (parseFloat(cs.paddingRight)||0)
                  + (parseFloat(cs.borderLeftWidth)||0) + (parseFloat(cs.borderRightWidth)||0)
                  + (parseFloat(cs.marginLeft)||0) + (parseFloat(cs.marginRight)||0);
          cur = cur.parentElement;
        }
        const termDef = el.closest('.term-def');
        if (termDef) {
          const cues = termDef.querySelector('.term-cues');
          const g = parseFloat(getComputedStyle(termDef).columnGap || getComputedStyle(termDef).gap) || 0;
          if (cues) chrome += cues.getBoundingClientRect().width + g;
        }
        if (!isTwo) {
          const workedEx = el.closest('.worked-ex');
          if (workedEx) {
            const weFig = workedEx.querySelector('.we-fig');
            const g = parseFloat(getComputedStyle(workedEx).columnGap || getComputedStyle(workedEx).gap) || 0;
            if (weFig) chrome += weFig.getBoundingClientRect().width + g;
          }
        }
        return Math.max(70, colW - chrome - 2);
      }

      for (const t of document.querySelectorAll('table')) {
        const availW = getAvailWidth(t, true);
        const tw = Math.max(t.scrollWidth, t.getBoundingClientRect().width);
        if (tw > availW + 1 && availW > 50) {
          const curPx = parseFloat(getComputedStyle(t).fontSize) || 10;
          t.style.fontSize = Math.max(7.2, curPx * 0.94 * availW / tw) + 'px';
        }
      }

      for (const d of document.querySelectorAll('.math-display')) {
        const kh = d.querySelector('.katex-html');
        if (!kh) continue;
        const availW = getAvailWidth(d, false);
        let mw = Math.max(kh.getBoundingClientRect().width, kh.scrollWidth, d.scrollWidth);
        if (mw > availW && availW > 40) {
          let pct = Math.max(52, Math.floor(94 * availW / mw));
          d.style.fontSize = pct + '%';
          mw = Math.max(kh.getBoundingClientRect().width, kh.scrollWidth, d.scrollWidth);
          if (mw > availW) {
            d.style.fontSize = Math.max(46, Math.floor(pct * 95 * availW / mw / 100)) + '%';
          }
        }
      }

      for (const m of document.querySelectorAll('.math-inline')) {
        const kh = m.querySelector('.katex-html');
        if (!kh) continue;
        const availW = getAvailWidth(m, false);
        const kw = Math.max(kh.getBoundingClientRect().width, kh.scrollWidth);
        if (kw > availW && availW > 40) {
          m.style.fontSize = Math.max(54, Math.floor(94 * availW / kw)) + '%';
        }
      }

      for (const t of document.querySelectorAll('table')) {
        const availW = getAvailWidth(t, true);
        const tw = Math.max(t.scrollWidth, t.getBoundingClientRect().width);
        if (tw > availW + 1 && availW > 50) {
          const curPx = parseFloat(getComputedStyle(t).fontSize) || 10;
          t.style.fontSize = Math.max(6.8, curPx * 0.93 * availW / tw) + 'px';
        }
      }

      let overflows = 0;
      const samples = [];
      for (const cb of document.querySelectorAll('.chap-body')) {
        const gap = isTwo ? (parseFloat(getComputedStyle(cb).columnGap) || 0) : 0;
        const colW = isTwo ? (cb.clientWidth - gap) / 2 : cb.clientWidth;
        for (const el of cb.querySelectorAll('table, pre, svg, .katex-html, .exam-box, .sol-box, .sim-box')) {
          const r = el.getBoundingClientRect();
          if (r.width > colW + 2 || el.scrollWidth > colW + 2) {
            overflows++;
            if (samples.length < 5) samples.push(el.tagName + '.' + el.className + ':' + Math.round(r.width) + '/' + Math.round(el.scrollWidth) + '>' + Math.round(colW));
          }
        }
      }
      return { docW: Math.round(document.documentElement.scrollWidth), overflows, samples };
    });
    if (errors.length) throw new Error(errors.join('\\n'));
    console.log(await page.locator('[data-tex]').count(), 'KaTeX expressions rendered | layout:', JSON.stringify(layoutInfo));
    await page.pdf({
      path: process.argv[4], printBackground: true, preferCSSPageSize: true,
      outline: true, tagged: true,
    });
  } finally {
    await browser.close();
  }
})().catch(err => { console.error(err); process.exitCode = 1; });
"""


def add_navigation_and_save(src_pdf, dst_pdf, outline_tree):
    with pymupdf.open(src_pdf) as doc:
        targets = {}
        for page in doc:
            for lnk in page.get_links():
                if "nameddest" in lnk and lnk.get("page", -1) >= 0:
                    targets[lnk["nameddest"]] = lnk["page"] + 1
        outline = [[1, "Contents", targets.get("contents", 2)]]
        for day, readings in outline_tree:
            first_anchor = readings[0][2]
            outline.append([1, f"Day {day}", targets.get(first_anchor, 2)])
            for sec_id, title, anchor in readings:
                outline.append([2, f"{sec_id} {title}", targets.get(anchor, 2)])
        outline.append([1, "Answer Checks", targets.get("answers", len(doc))])
        doc.set_toc(outline)
        doc.save(dst_pdf, garbage=4, deflate=True, clean=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--katex", type=Path, required=True)
    parser.add_argument("--playwright", type=Path, required=True)
    parser.add_argument("--chrome", default="/usr/bin/google-chrome-stable")
    args = parser.parse_args()

    body_html, outline_tree = compose()
    katex_uri = args.katex.resolve().as_uri()
    with tempfile.TemporaryDirectory(prefix="wk1-review-") as tmpdir:
        tmp = Path(tmpdir)
        for adapt in (False, True):
            cls = "two" if adapt else "single"
            out_name = "review_textbook_adapt.pdf" if adapt else "review_textbook.pdf"
            edition_label = "Adaptive Two-Column Edition" if adapt else "Single-Column Review Edition"
            html_file = tmp / f"{cls}.html"
            raw_pdf = tmp / f"raw_{out_name}"
            html_file.write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>GATE DA · Week 1 Weekend Review</title>
<base href="{WEEK.as_uri()}/">
<link rel="stylesheet" href="{katex_uri}/katex.min.css">
<script src="{katex_uri}/katex.min.js"></script>
<style>{CSS}</style>
</head>
<body class="{cls}">
  <section class="cover">
    <div class="series">GATE DATA SCIENCE &amp; ARTIFICIAL INTELLIGENCE</div>
    <div class="rule"></div>
    <h1>Weekend<br>Review</h1>
    <p class="sub">Week 1 · Days 1–5 · Worked Solutions &amp; Targeted Practice</p>
    <div class="edition">{edition_label}</div>
  </section>
  {body_html}
</body>
</html>""")
            subprocess.run(
                ["node", "-e", RENDER_JS, str(args.playwright.resolve()), args.chrome, html_file.as_uri(), str(raw_pdf)],
                check=True,
            )
            add_navigation_and_save(raw_pdf, WEEK / out_name, outline_tree)

    for fname in ("review_textbook.pdf", "review_textbook_adapt.pdf"):
        fp = WEEK / fname
        with pymupdf.open(fp) as d:
            print(f"{fname}: {len(d)} pages, {fp.stat().st_size / 1024:.1f} KB ({fp.stat().st_size / 1024 / 1024:.2f} MB)")


if __name__ == "__main__":
    main()
