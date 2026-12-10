# GPT Image prompts for Week 2, Day 3

Every image here was made with GPT Image through Codex, one background job per sheet:

```
codex exec --skip-git-repo-check -s workspace-write -C <day folder> - < textbook-designs/p_X.txt
```

The full prompt for each image is in the matching `p_*.txt` file. Each prompt tells Codex the exact save path.

## Shared style

Layered paper-cut craft illustration: shapes cut from thick matte coloured card, stacked in layers with soft drop shadows, photographed flat from above on warm cream paper. Palette: deep plum, forest green, coral, mustard yellow and slate blue-grey, with cream and white. Bold, simple shapes with crisp edges, so each picture reads at about 35 mm wide. No text, letters, numerals or symbols anywhere: labels are added afterwards.

## Sheets

| File | Prompt | Layout | Contents |
| --- | --- | --- | --- |
| `cues-1.png` | `p_cues-1.txt` | 3×3 | (path cost, unused), state, search tree, frontier, uninformed search, heuristic function, informed search, breadth-first search, FIFO queue |
| `cues-2.png` | `p_cues-2.txt` | 3×3 | depth-first search, stack, depth-limited search, A* search, analogy, synonym, antonym, word and intensity, distractor |
| `cues-3.png` | `p_cues-3.txt` | 3×3 | sample space, event, union, intersection, complement, empty set, disjoint, Venn diagram, region |
| `cues-4.png` | `p_cues-4.txt` | 3×3 | alias, mutable, namespace, local scope, name resolution, first-class object, nested function, closure; cell 9 blank |
| `cues-5.png` | `p_cues-5.txt` | single | path cost, a clearer redo of `cues-1.png` cell 1 |
| `cues-6.png` | `p_cues-6.txt` | 3×3 | remake: best-first, uniform-cost, greedy best-first, limit above / reaches the goal, branching factor, sound-alike and relation distractors, subset |
| `cues-7.png` | `p_cues-7.txt` | 3×3 | remake: probability, regions of two / three shapes, list made in each call, one shared list, order of growth; cell 7 unused, 8–9 blank |
| `teach-A.png` | `p_teach-A.txt` | 2×2 | uninformed fork, informed signposts, analogy arches, same strength or higher degree |
| `teach-B.png` | `p_teach-B.txt` | 2×2 | token inside three shapes, workshop with two robots, robot fills its own basket, frontier grid |
| `cover.png` | `p_cover.txt` | portrait | overlapping rectangle, triangle and ellipse, branching tree, sorted token boxes; top 42 percent blank |
| `interior-single.png` | `p_single.txt` | portrait | single-column layout reference |
| `interior-two-column.png` | `p_double.txt` | portrait | two-column layout reference |
