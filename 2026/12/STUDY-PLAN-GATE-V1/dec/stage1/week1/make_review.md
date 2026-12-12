# Week 1 weekend review textbook

Built from scratch against [make_review_default.md](make_review_default.md), [task_createday.md](../task_createday.md), and the five daily reviews in Days 1–5 without reusing daily reading manuscripts or daily assets. Each reading includes a worked GATE solution (with blended step-by-step visual diagrams where helpful), a newly created similar GATE-style question (with checks at the back), textbook-grounded concept explanations addressing all review requests, 4 progressive worked examples per requested topic—every worked example paired with an illustrated 2×2 teaching panel or exact vector plot—36 left-aligned visual definition cues (`24 mm` single-column, `20 mm` two-column), and worked solutions plus independent follow-ups for all 86 original practice items (1 follow-up for unflagged items, 4 for the 39 flagged items).

Typography uses readable print sizes (`10.8 pt` single-column body, `9.8 pt` two-column body, `8.7 pt` back-matter answer checks), yielding `review_textbook.pdf` (73 pages) and `review_textbook_adapt.pdf` (54 pages).

| Day and reading | Explanation to add | Original practice problems needing four follow-ups |
| --- | --- | --- |
| 1.1 Increasing and decreasing | Sketch from toolkit graphs: domains, shifts, reflections, scaling, asymptotes, and cusps. | Sketching set (Q2) |
| 1.2 Dot products and vector length | Work from feature vector to score, weight vector, bias, boundary, and perceptron update. | Q7 |
| 1.3 Sample mean | Explain likelihood from scratch, why Gaussian MLE gives sample mean, and derive online update. | Q3 |
| 1.4 Bayes’ theorem | Explain joint/marginal probability, sum/product rules, prior, likelihood, posterior, and two-headed coin. | Q1, Q3, Q4 |
| 2.1 Admissible heuristics | Visualize state, frontier, heuristic, admissibility, pointwise max, and bound comparisons. | Q1–Q4 |
| 2.2 Word intensity and analogy | Provide a full Vocabulary Reference table before worked examples and drills. | Q1, Q4 |
| 2.3 Counting without repetition | Screen digit sets by divisibility by 3, then handle permutations and leading zeros. | Q5 |
| 2.4 How Python lists grow | Review mutation, aliasing, slicing, and in-place vs. copy reversal. | Q3, Q4 |
| 3.1 Counting equally likely outcomes | Derive the binomial distribution from Bernoulli trials, independence, and combinations. | Q4 |
| 3.2 Squared distance to class means | Derive $w$ and $b$, explain why affine scores carry that name, and number all practice items. | Q3, Q4 |
| 3.3 Nearest neighbours and majority votes | Visualize distance rings, ranking by $d^2$, changing $k$, and distance vs. vote ties. | Q4 |
| 3.4 Information gain from a split | Work through entropy, weighted conditional entropy, information gain, and extremes. | Q1–Q4 |
| 4.1 Geometric series | Concise recap + GATE solution + similar GATE-style question + practice solutions. | — |
| 4.2 Implication and tautologies | Explain the single false row of $p\implies q$, vacuous truth, and proving/refuting tautologies. | Q1–Q4 |
| 4.3 Python sets and loops | Concise recap + GATE solution + similar GATE-style question + practice solutions. | — |
| 4.4 Breadth-first and depth-first search | Diagram and trace generation-time vs. selection-time goal tests and reached-state checks. | Q1–Q4 |
| 5.1 Events that can occur together | Include a big-picture 4-toss outcome overlap diagram alongside visual cues. | Q2, Q3 |
| 5.2 Indicators and covariance | Use non-redundant visual cues for indicators, expectations, and covariance. | Q2, Q3 |
| 5.3 Frequencies to an average | Concise recap with 100% standalone practice prompts (no cross-question dependencies). | — |
| 5.4 Quantifiers, implications, and exceptions | Example-based review of quantifiers, negation, contrapositive, converse, and exception groups. | Q1–Q4 |

[Day 1 review](day1/review.md) · [Day 2 review](day2/review.md) · [Day 3 review](day3/review.md) · [Day 4 review](day4/review.md) · [Day 5 review](day5/review.md)

## Rebuild the editions

The five freshly written review sources are in [review_sources](review_sources/) alongside the visual cues (`term-cues/`), vector diagrams (`diagrams/`), and cover/layout references (`textbook-designs/`).

```bash
python3 build_review.py --katex /tmp/gate-day5-deps/node_modules/katex/dist --playwright /tmp/gate-day5-deps/node_modules/playwright-core
```
