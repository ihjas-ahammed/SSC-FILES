#!/bin/bash
V=/home/ihjas/Documents/GitHub/SSC-FILES/2026/11/STUDY-PLAN-GATE-V3; W=/home/ihjas/Documents/GitHub/SSC-FILES/2026/11/gate-notes-2026-11-17
cd $W/work
P="I need notes ASD-STE100

only as Markdown

lose nothing - but rewrite using ASD

Rules: Simplified Technical English. Short sentences (maximum about 20 words). One idea per sentence. Simple words. Active voice. No idioms. Define each technical term before you use it. Keep every formula, example, figure description, exercise and solution step. Use LaTeX with \$ and \$\$. Start with a top-level heading with the topic title. Output only the Markdown."
run(){ slug=$1; shift; [ -s $W/$slug.md ] && return; aistudio ask -p "$P" -m gemini-4-hydrogen -a ihjas.one@gmail.com -o $W/$slug.md "$@" 2> $W/work/$slug.log || echo "FAIL $slug" >> $W/work/fails.txt; }
run db-m1-design-issues -f $V/cuts/DB/u04.pdf
run db-m1-entity-relationship-diagram -f $V/cuts/DB/u05.pdf
run db-m1-weak-entity-sets -f $V/cuts/DB/u06.pdf
run la-m2-ch2-final-exercises-problem-set-2-7 -f $V/cuts/LA/u16.pdf
run la-m2-permutations-and-cofactors -f $V/cuts/LA/u20.pdf
run la-m3-projections -f $V/cuts/LA/u25.pdf
run la-m3-least-squares-approximations -f $V/cuts/LA/u26.pdf
run la-m3-positive-definite-matrices-quadratic-forms -f $V/cuts/LA/u28.pdf
run ga-m1-number-system-divisibility-rules -f $V/cuts/GA/u01.pdf
run ga-m1-hcf-and-lcm -f $V/cuts/GA/u03.pdf
run ga-m1-percentage-proportional-fractions -f $V/cuts/GA/u04.pdf
PQ="I need a short PYQ practice note in ASD-STE100 (Simplified Technical English), only as Markdown. The two images are GATE DA 2024 Q.47 and Q.48 (Linear Algebra, Module 1). For each question: copy the question exactly, state the key idea, give a full step-by-step solution in short sentences (max about 20 words each, one idea per sentence, active voice, no idioms, define terms first), give the final answer, and list one common trap. End with a 5-line summary of what the two questions test. Use LaTeX with \$ and \$\$. Start with a top-level heading."
[ -s $W/la-m1-pyq-test.md ] || aistudio ask -p "$PQ" -m gemini-4-hydrogen -a ihjas.one@gmail.com -f q47.png -f q48.png -o $W/la-m1-pyq-test.md 2> la-m1-pyq-test.log || echo "FAIL pyq" >> fails.txt
echo DONE > done.txt
