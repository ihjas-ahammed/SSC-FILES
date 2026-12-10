# Name each region by the shapes that hold it

## Previous-year question

In the given figure, the numbers associated with the rectangle, triangle, and ellipse are 1, 2, and 3, respectively. Which one among the given options is the most appropriate combination of P, Q, and R ?

![GATE DA 2025 Q.4 figure: a rectangle, a triangle and an ellipse overlap. The regions carry the labels 1, 2, 3, 4, P, Q and R.](assets/exam-q4.png)

- (A) P = 6; Q = 5; R = 3
- (B) P = 5; Q = 6; R = 3
- (C) P = 3; Q = 6; R = 6
- (D) P = 5; Q = 3; R = 6

## Reading

### Outcomes and events

An experiment is a situation in which the outcome occurs randomly. The **sample space** is the set of all possible outcomes of the experiment. We write it as $\Omega$, and we write one outcome as $\omega$.

![A tray that holds every possible token of one draw.](assets/term-cues/sample-space.jpg)

> [check 1]
> You toss one coin twice. What is the sample space?
> (a) $\{H, T\}$  (b) $\{HH, TT\}$  (c) $\{HH, HT, TH, TT\}$  (d) $\{2\}$

A commuter passes through three traffic lights. At each light she either stops, $s$, or continues, $c$. The sample space is

$$\Omega=\{ccc,\ ccs,\ css,\ csc,\ sss,\ ssc,\ scc,\ scs\}.$$

Here $csc$ means that she continues through the first light, stops at the second light and continues through the third light.

A set $A$ is a **subset** of a set $B$ if every element of $A$ is also an element of $B$. We write $A\subseteq B$. For example, $\{ccc, sss\}\subseteq\Omega$.

![A small loop lies completely inside a large loop.](assets/term-cues/subset.jpg)

> [check 2]
> Is $\{ccc, xyz\}$ a subset of the commuter sample space?
> (a) yes  (b) no

An **event** is a subset of the sample space. The event that the commuter stops at the first light is $A=\{sss,\ ssc,\ scc,\ scs\}$. The event that she stops at the third light is $B=\{sss,\ scs,\ ccs,\ css\}$.

![Some tokens in a tray sit inside a loop of string.](assets/term-cues/event.jpg)

> [check 3]
> Which set is the event “she stops at the second light”?
> (a) $\{css, sss, ssc, csc\}$  (b) $\{ccc, ccs\}$  (c) $\{sss\}$  (d) $\{s\}$

The **probability** $P(A)$ of an event is a number from 0 to 1 that measures how likely $A$ is. When all outcomes are equally likely, $P(A)$ is the number of outcomes in $A$ divided by the number of outcomes in $\Omega$.

![Three of ten tokens sit in a loop, and a tube beside the tray is filled to under one third.](assets/term-cues/probability.jpg)

> [check 4]
> All eight commuter outcomes are equally likely. What is $P(A)$, the probability that she stops at the first light?
> (a) $\tfrac18$  (b) $\tfrac38$  (c) $\tfrac12$  (d) 4

### Union, intersection and complement

The **union** $A\cup B$ is the event that $A$ occurs or $B$ occurs or both occur. It contains the outcomes that are in $A$ or in $B$ or in both.

![Two overlapping loops with both loops filled.](assets/term-cues/union.jpg)

> [check 5]
> How many outcomes are in $A\cup B$ for the commuter events $A$ and $B$?
> (a) 2  (b) 4  (c) 6  (d) 8

The **intersection** $A\cap B$ is the event that both $A$ and $B$ occur. It contains the outcomes that are common to $A$ and $B$.

![Two overlapping loops with only the shared lens filled.](assets/term-cues/intersection.jpg)

> [check 6]
> Which set is $A\cap B$ for the commuter events?
> (a) $\{sss, scs\}$  (b) $\{sss\}$  (c) $\{ssc, scc\}$  (d) $\varnothing$

The **complement** $A^{c}$ is the event that $A$ does not occur. It contains every outcome of the sample space that is not in $A$.

![A tray filled everywhere except inside one loop.](assets/term-cues/complement.jpg)

> [check 7]
> $A$ is “she stops at the first light”. What does $A^{c}$ say?
> (a) she stops at every light  (b) she continues at the first light  (c) she stops at the third light  (d) nothing happens

The **empty set** $\varnothing$ is the set with no elements.

![An empty open box with nothing inside.](assets/term-cues/empty-set.jpg)

> [check 8]
> What is $A\cap A^{c}$?
> (a) $A$  (b) $\Omega$  (c) $\varnothing$  (d) $A^{c}$

Two events $A$ and $C$ are **disjoint** if they have no outcomes in common, that is, $A\cap C=\varnothing$. For example, let $C=\{ccc\}$, the event that she continues through all three lights. Then $A\cap C=\varnothing$.

![Two loops apart from each other, with no overlap.](assets/term-cues/disjoint.jpg)

> [check 9]
> Are $A$ (stops at the first light) and $B$ (stops at the third light) disjoint?
> (a) yes  (b) no

### Draw the sets: Venn diagrams

A **Venn diagram** draws each set as a closed shape. A point inside a shape is an element of that set. Overlaps show intersections. A large rectangle often stands for the whole sample space.

![Two overlapping loops inside a rectangle tray.](assets/term-cues/venn-diagram.jpg)

> [check 10]
> In a Venn diagram, a point lies inside shape $A$ and outside shape $B$. Which set holds it?
> (a) $A\cap B$  (b) $A\cap B^{c}$  (c) $A^{c}\cap B$  (d) $\varnothing$

The edges of the shapes cut the diagram into **regions**. A region is a piece of the diagram that no edge crosses. All points in one region are inside the same shapes.

![A board cut by crossing loops into separate coloured pieces.](assets/term-cues/region.jpg)

> [check 11]
> Two points lie in the same region. Shape 1 contains the first point. Does shape 1 contain the second point?
> (a) yes, always  (b) no, never  (c) it depends

==Form 1: two shapes give four regions.== Each point is inside $A$ or not, and inside $B$ or not. The four regions are $A\cap B^{c}$, $A\cap B$, $A^{c}\cap B$ and $A^{c}\cap B^{c}$.

![Two overlapping loops in a tray, with four pieces in four colours.](assets/term-cues/two-shape-regions.jpg)

> [check 12]
> In which region of $A$ and $B$ is the commuter outcome $ssc$?
> (a) $A\cap B^{c}$  (b) $A\cap B$  (c) $A^{c}\cap B$  (d) $A^{c}\cap B^{c}$

==Form 2: three shapes give at most eight regions.== For each shape, ask “Is the point inside this shape?” The list of yes answers names the region.

![Three overlapping circles in a tray, with eight pieces in eight colours.](assets/term-cues/three-shape-regions.jpg)

> [check 13]
> A point is inside shapes 1 and 3 and outside shape 2. How many of the three inside questions get the answer yes?
> (a) 0  (b) 1  (c) 2  (d) 3

> [look] Why three shapes give at most $2^{3}$ regions
> $$\begin{aligned}\text{inside shape 1?} &\ \text{yes or no} &&2\text{ answers}\\ \text{inside shapes 1, 2?} &\ 2\times 2=4\text{ lists} &&\text{two shapes}\\ \text{inside shapes 1, 2, 3?} &\ 2\times2\times2=8\text{ lists} &&\text{outside included}\end{aligned}$$

The regions are disjoint, so probabilities add over them. This gives the addition law:

$$P(A\cup B)=P(A)+P(B)-P(A\cap B).$$

> [look] The addition law from the regions
> $$\begin{aligned}P(A\cup B) &= P(A\cap B^{c})+P(A\cap B)+P(A^{c}\cap B) &&\text{three regions}\\ P(A)+P(B) &= P(A\cap B^{c})+\mathbf{2}\,P(A\cap B)+P(A^{c}\cap B) &&\text{lens counted twice}\\ P(A\cup B) &= P(A)+P(B)-P(A\cap B) &&\text{remove one lens}\end{aligned}$$

> [check 14]
> $P(A)=\tfrac12$, $P(B)=\tfrac12$ and $P(A\cap B)=\tfrac14$. What is $P(A\cup B)$?
> (a) $\tfrac14$  (b) $\tfrac12$  (c) $\tfrac34$  (d) 1

![A token lies in the part of the figure that is inside the rectangle, the triangle and the ellipse.](assets/teach-inside.jpg)

!!Watch out.!! In the GATE figure, the rectangle is one of the three sets. No shape stands for the whole sample space. Ask the inside question for the rectangle, the triangle and the ellipse.

### Try it: a code number for each region

![Three circles with the numbers 1, 2 and 4; the eight regions carry the letters a to h.](assets/setup-codes.png)

Three circles carry the numbers 1, 2 and 4. Give each region the sum of the numbers of the circles that contain it. The letters a to h name the regions.

> [check 15]
> Region e is inside circles 1 and 4 only. What is its number?
> (a) 4  (b) 5  (c) 6  (d) 7

> [check 16]
> Which region gets the number 6?
> (a) c  (b) d  (c) f  (d) g

> [check 17]
> Region h is outside all three circles. What is its number?
> (a) 0  (b) 1  (c) 7  (d) 8

> [check 18]
> Change the circle numbers to 1, 2 and 3. Region c (inside 1 and 2 only) gets $1+2=3$. Which other region also gets 3?
> (a) a  (b) b  (c) d  (d) g

==Test the rule.== A figure that already shows some region labels lets you test the rule. Find a labelled region that lies inside two shapes. If its label equals the sum of the two shape numbers, the sum rule is the rule of the figure.

> [check 19]
> In a figure, the shapes carry 1, 2 and 3. A region inside shapes 2 and 3 only shows the label 5. Does this agree with the sum rule?
> (a) yes  (b) no

## Check answers

1. **(c)** List every result of the two tosses: $HH, HT, TH, TT$.
2. **(b)** $xyz$ is not an outcome of $\Omega$.
3. **(a)** The middle letter is $s$ in $css$, $sss$, $ssc$ and $csc$.
4. **(c)** $A$ has 4 of the 8 outcomes: $\tfrac48=\tfrac12$.
5. **(c)** $A\cup B=\{sss, ssc, scc, scs, ccs, css\}$.
6. **(a)** $sss$ and $scs$ start and end with $s$.
7. **(b)** $A^{c}=\{ccc, ccs, css, csc\}$.
8. **(c)** No outcome is both in $A$ and not in $A$.
9. **(b)** They share $sss$ and $scs$.
10. **(b)** Inside $A$, outside $B$.
11. **(a)** All points in one region are inside the same shapes.
12. **(a)** $ssc$ stops at the first light but not at the third light.

    ![The eight commuter outcomes placed in the four regions of two overlapping circles.](assets/worked-commuter.png)

13. **(c)** Two yes answers: shape 1 and shape 3.
14. **(c)** $\tfrac12+\tfrac12-\tfrac14=\tfrac34$.
15. **(b)** $1+4=5$.
16. **(c)** $6=2+4$, so the region is inside circles 2 and 4 only.
17. **(a)** No circle contains it, so the sum is 0.
18. **(c)** Region d is inside circle 3 only, and its sum is also 3. With 1, 2 and 4 every region gets a different sum, from 0 to 7. With 1, 2 and 3 a label no longer names one region, but a region still gives one label.

    ![The three circles with every region showing its sum, 0 to 7.](assets/worked-codes.png)

19. **(a)** $2+3=5$.

## Practice

1. Let $\Omega=\{1,2,3,4,5,6,7,8,9,10\}$. Let $A$ be the event “the number is even” and $B$ the event “the number is a multiple of 3”. List $A\cup B$, $A\cap B$, $A^{c}$ and $A\cap B^{c}$.
2. Two events $A$ and $B$ overlap inside a rectangle for $\Omega$. Write a set expression for each of the four regions. Let $C$ be the event that $A$ occurs or $B$ occurs, but not both. Which regions make up $C$? Write $C$ with unions, intersections and complements.
3. Three overlapping circles carry the numbers 1, 3 and 5, and each region has the sum of the numbers of the circles that contain it. (a) Which number is in the region inside circles 1 and 5 only? (b) Which circles contain the region with the number 8? (c) List the numbers of all eight regions. Do two regions share a number? (d) Change the number 5 to 4. Name two different regions that get the same number.
4. In a class of 40 students, 22 study Python, 18 study statistics and 7 study both. Draw a Venn diagram with two overlapping circles. How many students study only Python? How many study only statistics? How many study neither?
