# Implication and tautologies

## Previous-year question

Let $x$ and $y$ be two propositions. Which of the following statements **is a tautology /are tautologies**?

- (A) $(\neg x\land y)\implies(y\implies x)$
- (B) $(x\land\neg y)\implies(\neg x\implies y)$
- (C) $(\neg x\land y)\implies(\neg x\implies y)$
- (D) $(x\land\neg y)\implies(y\implies x)$

## Reading

### Propositions and truth values

A **proposition** is a statement with one truth value, true ($T$) or false ($F$). The **negation** $\neg p$ reverses the truth value of $p$. The **conjunction** $p\land q$ is true only if both propositions are true. The inclusive **disjunction** $p\lor q$ is true if either proposition is true, including when both are true.

A **truth assignment** chooses a truth value for each variable in a formula. With two variables there are four assignments. In a **truth table**, list all assignments before filling in columns for compound expressions. Work from the innermost bracketed expressions outward.

### When a conditional is false

In the conditional $p\implies q$, $p$ is the **hypothesis** and $q$ is the **conclusion**. The conditional is false only when its hypothesis is true and its conclusion is false. Its truth values agree on every row with those of $\neg p\lor q$. Formulas that agree for every assignment are **logically equivalent**.

| $p$ | $q$ | $p\land q$ | $p\implies q$ |
| :---: | :---: | :---: | :---: |
| T | T | T | T |
| T | F | F | F |
| F | T | F | T |
| F | F | F | T |

**Worked example.** For $p=F$ and $q=T$, the inner conditional $p\implies q$ is true. In $(p\implies q)\implies p$, the outer hypothesis is therefore true and the conclusion $p$ is false. This row makes the whole expression false.

### Test every assignment or search for a counterexample

A **tautology** is true under every assignment. A **contradiction** is false under every assignment. A **contingency** is true under some assignments and false under others. A **counterexample** to a claim of tautology is any assignment that makes the formula false.

If a formula has the form $A\implies B$, a counterexample must make $A$ true and $B$ false. Start by imposing the conditions that make $A$ true, then check whether they can also make $B$ false.

**Worked example.** In $(p\land q)\implies p$, a true hypothesis forces $p=T$, so that row gives a true conclusion. Rows with a false hypothesis also give a true conditional. Hence the formula is a tautology.

The same approach works when the conclusion is itself a conditional. Evaluate that inner conditional using its own hypothesis and conclusion, and then apply the rule to the outer one.

## Practice

- Make a full truth table for $p\implies(p\lor q)$. Classify the formula.
- Make a truth table for $(p\implies q)\implies p$. Classify it and give a counterexample if it has one.
- Find an assignment that makes $(p\lor q)\implies(p\land q)$ false.
- Classify $(p\land q)\implies(q\lor r)$. Explain whether a counterexample can exist.
