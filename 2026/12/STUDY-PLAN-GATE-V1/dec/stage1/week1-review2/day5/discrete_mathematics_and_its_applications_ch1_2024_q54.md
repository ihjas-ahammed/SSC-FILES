# Quantifiers, implications, and exceptions

## Previous-year question

Let $game(ball,rugby)$ be true if the ball is used in rugby and false otherwise.

Let $shape(ball,round)$ be true if the ball is round and false otherwise.

Consider the following logical sentences:

$$
\begin{aligned}
s1:\;&\forall ball\;\neg game(ball,rugby)\implies shape(ball,round)\\
s2:\;&\forall ball\;\neg shape(ball,round)\implies game(ball,rugby)\\
s3:\;&\forall ball\;game(ball,rugby)\implies \neg shape(ball,round)\\
s4:\;&\forall ball\;shape(ball,round)\implies \neg game(ball,rugby)
\end{aligned}
$$

Which of the following choices is/are logical representations of the assertion, “All balls are round except balls used in rugby”?

- (A) $s1\land s3$
- (B) $s1\land s2$
- (C) $s2\land s3$
- (D) $s3\land s4$

## Reading

### Predicates and their domain

![Visual example of domain](assets/term-cues/domain.png) The **domain** is the set of objects being discussed.

![The even-number test accepts the die showing two and rejects the die showing three](assets/term-cues/predicate.png) A **predicate** is a condition that becomes true or false when its arguments are specified.

For instance, $P(x)$ could mean “device $x$ is online”, and $L(x,y)$ could mean “device $x$ is located in room $y$”. The expression $L(x,\text{lab})$ asks about a particular room while leaving the device variable free.

![Visual example of universal quantifier](assets/term-cues/universal-quantifier.png) The **universal quantifier** $\forall x$ means “for every $x$ in the domain”.

![Visual example of existential quantifier](assets/term-cues/existential-quantifier.png) The **existential quantifier** $\exists x$ means “for at least one $x$ in the domain”.

Put parentheses around the entire formula covered by a quantifier. For example, $\forall x(L(x,\text{lab})\implies P(x))$ says every lab device is online. To show that this is false, one lab device offline is enough. Negating an existential claim gives a universal negation. For example, “Some devices are online” is false exactly when every device is offline.

### Translate “if” and “only if”

![The doorway is highlighted as the hypothesis in “If someone enters, then they have a pass”](assets/term-cues/hypothesis.png) ![The pass is highlighted as the conclusion of the implication about entering the workshop](assets/term-cues/conclusion.png) In $P\implies Q$, the condition $P$ is the **hypothesis** and $Q$ is the **conclusion**.

“$P$ only if $Q$” means that $Q$ must hold whenever $P$ holds. The implication fails precisely when $P$ is true and $Q$ is false. The symbol $\neg P$ means “not $P$”, and $P\land Q$ means both conditions hold.

![Entering implies having a pass, so having no pass implies no entry](assets/term-cues/contrapositive.png) The **contrapositive** of $P\implies Q$ is $\neg Q\implies\neg P$. Both formulas fail on the same assignment, so they are logically equivalent.

![The arrow from the doorway to the pass is reversed to point from the pass to the doorway](assets/term-cues/converse.png) The **converse** is $Q\implies P$. It is a different requirement in general.

**Worked example.** Suppose reaching the workshop requires a pass. “If someone enters, then they have a pass” is equivalent to “if they have no pass, then they do not enter”. A pass holder can still decide to stay outside, so reversing the direction needs another premise.

### Separate the rule from the exception

Start by writing the condition that identifies the exception group. Apply the main rule to objects outside that group. Then read carefully to see what is claimed about objects inside it. Exempting a group from a rule leaves that group's status unspecified. Stating that the group fails the rule adds a second implication.

**Worked example.** “All devices outside the lab are online” says $\forall x(\neg L(x,\text{lab})\implies P(x))$. If the policy also says every lab device is offline, write $\forall x(L(x,\text{lab})\implies\neg P(x))$. The two statements together set the status of devices in both groups. Replacing either implication by its contrapositive preserves the meaning of the combined statement.

## Practice

- With the domain all people, write “Every comedian is funny” using predicates and a quantifier. Give its contrapositive and describe a counterexample to the original sentence.
- Translate “Some library books are digital” and negate the resulting statement.
- Write separate formulas for “Every exhibit outside the annex is open” and “Every annex exhibit is closed”. State whether either formula by itself specifies both groups.
- In the pass example, write the converse and give a possible situation in which the original is true and the converse is false.
