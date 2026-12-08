# GPT Image prompts for Week 2, Day 2

Every image here was made with GPT Image through Codex, one background job per sheet:

```
codex exec --skip-git-repo-check -s workspace-write -C <day folder> - < textbook-designs/p_X.txt
```

The full prompt for each image is in the matching `p_*.txt` file. Each prompt tells Codex the exact save path.

## Shared style

Premium soft 3D clay-render, like small physical models on a cool-white table under soft studio light. Palette: deep navy, deep teal, warm saffron, brick red, brushed steel and ivory. Lines are chunky rods, points are glossy beads, planes are tiles or tinted glass. No text, letters, numerals or symbols anywhere: labels are added afterwards.

## Sheets

| File | Prompt | Layout | Contents |
| --- | --- | --- | --- |
| `cues-1.png` | `p_cues-1.txt` | 3×3 | hyperplane, normal vector, halfspace, linearly separable, convex combination, convex set, convex hull, separating hyperplane |
| `cues-2.png` | `p_cues-2.txt` | 3×3 | basis, dimension, orthogonal, projection, projection matrix, (idempotent, unused), nullspace, orthogonal complement, rank |
| `cues-3.png` | `p_cues-3.txt` | 3×3 | random variable, expectation, variance, standard deviation, covariance, Gaussian, standard normal, affine transformation |
| `cues-4.png` | `p_cues-4.txt` | 3×3 | mean, median, mode (also used for unimodal), multimodal, multiset |
| `cues-5.png` | `p_cues-5.txt` | 3×3 | feature (cell 2), class (cell 3); cell 1 is a stray copy and unused |
| `cues-6.png` | `p_cues-6.txt` | 3×3 | idempotent (cell 5), a clearer redo |
| `teach-A.png` | `p_teach-A.txt` | 2×2 | first draft of the four Calculus and Linear Algebra scenes; superseded |
| `teach-A2.png` | `p_teach-A2.txt` | 2×2 | halfspace sides, crossing segments, room corner projection, projection onto a line |
| `teach-B.png` | `p_teach-B.txt` | 2×2 | rising and falling bead lines, bell with posts, sorted blocks |
| `cover.png` | `p_cover.txt` | portrait | glass wall between spheres and cubes, arrow with shadow, bell, sorted blocks; top 42 percent blank |
| `interior-single.png` | `p_single.txt` | portrait | single-column layout reference |
| `interior-two-column.png` | `p_double.txt` | portrait | two-column layout reference |
