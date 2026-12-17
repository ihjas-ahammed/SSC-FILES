# Week 3, Day 1 review

Taken from the study transcript `week3_day1.txt` (17 December 2026). Speech-to-text heard check numbers as "60th", "70th" and similar; they are written here as the checks they mean.

# How many tables does the diagram need?

Missed checks: 16 and 17 (participation read from the wrong side: "club total, teacher partial" instead of club partial, teacher total), 23 (Rule 4: where *bname* goes), 25 (counted only the entity tables and forgot the Rule 3 relationship tables), 34 (3NF split). Check 2 ("how many values does one car have for these attributes?") read as ambiguous: it can be heard as "how many values can *model* take over all cars".

+createday: give every numbered rule of a procedure its own small worked example right under the rule (a before/after: the diagram piece, then the table it makes). "In the future, I would like there to have examples when they introduce rules like this." Rule 2 only made sense after the P7 phone example; Rules 3 and 4 had no example at all.
+createday: a definition that is a condition (3NF, superkey, candidate key) needs a real example with rows of data, shown in the reading. A check question then uses a second, different example. "The check questions actually make it small by ignoring the real examples." The 3NF checks had no table with rows, so the dependency *dept → dphone* could not be seen.
+createday: put a short **rules summary card** at the end of a topic that teaches numbered rules, and repeat it at the head of Practice, so the student does not forget them before the problems ("next time we will have a smart summary").
+createday: a "Just look" box must start from the beginning and show every step; the 3NF box ("Tables from the rules are in 3NF") jumped straight to the conclusion and was not understood. If the idea is a definition and not algebra, show it on a small table instead of symbols.
+createday: teach every drawing convention before a figure or problem uses it. The shop diagram and Practice 1–2 needed arrows for the "one" side of a many-to-one set, but the reading never said what an arrow means, so the student could not draw many-to-one or many-to-many.
+createday: when a property is read from one side (participation *of E*, cardinality *from A to B*), say in the definition which side to look at, and add a check with a picture where the two sides give different answers. Name the usual mistake (looking at the other set).
+createday: define every term a check uses before the check: *descriptive attribute* (check 22 added *grade* with no meaning given) and *many to one* as its own form, not only as one sentence inside "one to many".
+createday: a check question must ask exactly one thing in words that cannot be read two ways.

Problems: Q1 (part c, "show each final table is in 3NF", not understood). Q2 and Q4 went well; Q3 had no doubts.

# Nothing left over means every one is covered

"A ⊆ B exactly when A − B is empty" was new and clear. The link from sets to relations (rows are a set, no duplicates, order does not matter; Π turns a column into a set; union compatibility) read well. The first topic (plain sets) was skimmed because it was already known.

+createday: when an exam stem uses symbols (Π, ∪, −, φ), list each symbol with its meaning in the reading before its first use, so the stem can be read without guessing.

Problems: none flagged. Practice 4 ("prove") was done with examples from the checks; that was enough.

# Squeeze the gap to zero

Before the reading, the student tried the exam question with derivatives (dy/dx ≤ x − y as a differential equation). The reading's partition route was new. The telescoping sum and the many-term triangle inequality were new and clear. The "Just look: Add the bounds of the n steps" box was flagged at first and then cleared on a second look (condition (2) explains the third line). The limit and sandwich part was easy after Real Analysis.

+createday: never use a word in a figure label or a check that the reading has not defined. Checks 8–9 used *hop* and *hop change* with no definition ("I don't even know what is hop").

Problems: none flagged.

# Right angles make independence automatic

The theory was skipped for lack of time; only the GATE question and the practice were done. Practice 1(d) asks to change the second vector of $(1,1),(2,-2)$ so that the pair becomes orthonormal; that is impossible, because the first vector $(1,1)$ is not a unit vector. The student found this.

+createday: solve every practice part before printing it, and check that a "make it so" or "find one" part is possible with the data given.

Problems: all four (take the whole reading for review, with the cos θ / sin θ turned pair, equation (2)).

# Whole day

The session was faster than earlier days. The database reading was the hardest because the relational model was new. The calculus reading was easy because of Real Analysis.
