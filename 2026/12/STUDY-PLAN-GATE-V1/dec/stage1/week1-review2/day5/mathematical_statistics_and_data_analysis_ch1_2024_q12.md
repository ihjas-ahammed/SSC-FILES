# Events that can occur together

## Previous-year question

Three fair coins are tossed independently. $T$ is the event that two or more tosses result in heads. $S$ is the event that two or more tosses result in tails.

What is the probability of the event $T\cap S$?

- (A) $0$
- (B) $0.5$
- (C) $0.25$
- (D) $1$

## Reading

### Describe the outcomes first

![Visual example of sample space](assets/term-cues/sample-space.png) The **sample space** $\Omega$ is the set of all possible outcomes of a random experiment.

![Visual example of event](assets/term-cues/event.png) An **event** is a subset of that space. An event occurs when the observed outcome belongs to it.

For two ordered coin tosses, $H$ means heads and $T$ means tails in the outcome labels, so $\Omega=\{HH,HT,TH,TT\}$. The order distinguishes $HT$ from $TH$. An event name can stand for a whole subset. In the exam question, for example, the capital $T$ names an event.

A fair coin gives each face probability $1/2$. With independent tosses, knowing other toss results leaves each face probability unchanged, so the probability of a particular ordered sequence is the product of its single-toss probabilities. For two independent fair tosses all four sequences have probability $1/4$.

### Intersection, union, and complement

- ![Visual example of intersection](assets/term-cues/intersection.png) $A\cap B$ is the **intersection**. It contains those outcomes that belong to both $A$ and $B$.
- ![Visual example of union](assets/term-cues/union.png) $A\cup B$ is the **union**. It contains the outcomes that belong to either event, including outcomes in both.
- ![Visual example of complement](assets/term-cues/complement.png) $A^c$ is the **complement**. It contains all outcomes in $\Omega$ outside $A$.

**Worked example.** In the two-toss sample space, the event $A$ that the first toss is heads is $\{HH,HT\}$. The event $B$ that the second toss is heads is $\{HH,TH\}$. Their intersection is $\{HH\}$ and their union is $\{HH,HT,TH\}$. The union includes three distinct outcomes because $HH$ appears in both events.

### Recognise disjoint events

![Visual example of empty set](assets/term-cues/empty-set.png) The **empty set** $\varnothing$ contains no outcomes.

![Visual example of disjoint](assets/term-cues/disjoint.png) ![Visual example of mutually exclusive](assets/term-cues/mutually-exclusive.png) Two events are **disjoint** or **mutually exclusive** when their intersection is empty, as in the diagram.

The regions labelled $A$ and $B$ show which outcomes belong to each event.

![Two separate event regions labelled A and B, with no overlap](assets/disjoint-events.jpg)

Probability assigns $P(\Omega)=1$ and $P(\varnothing)=0$. It adds the probabilities of disjoint events. If $N$ outcomes are equally likely, a subset of $m$ outcomes has probability $m/N$. Disjointness concerns whether two events can occur together. Independence concerns whether learning one event changes the probability of the other.

When events are defined by counts, check whether both count requirements can hold in a single outcome. A short count argument can show that an intersection is empty without listing every sequence.

## Practice

- Roll a six-sided die. List the sample space, the event $A$ of an even result and the event $B$ of a result greater than three. Find $A\cap B$, $A\cup B$, and $A^c$.
- In three independent fair coin tosses, find the probability that the first two tosses are heads and the last toss is tails.
- In four independent fair coin tosses, $A$ is “at least two heads” and $B$ is “at least two tails”. Describe $A\cap B$ by counts and find its probability.
- For one fair die, compare “even” with “odd”, and compare “even” with “at least three”. Decide which pair is disjoint and which pair is independent.
