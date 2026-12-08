# Name each region by the shapes that hold it

## Previous-year question

In the given figure, the numbers associated with the rectangle, triangle, and ellipse are 1, 2, and 3, respectively. Which one among the given options is the most appropriate combination of P, Q, and R ?

![GATE DA 2025 Q.4 figure: a rectangle, a triangle and an ellipse overlap. The regions carry the labels 1, 2, 3, 4, P, Q and R.](assets/official-q4.png)

- (A) P = 6; Q = 5; R = 3
- (B) P = 5; Q = 6; R = 3
- (C) P = 3; Q = 6; R = 6
- (D) P = 5; Q = 3; R = 6

## Reading

### Outcomes and events

An experiment is a situation in which the outcome occurs randomly. The **sample space** is the set of all possible outcomes of the experiment. We write it as $\Omega$, and we write one outcome as $\omega$.

![A tray that holds every possible token of one draw.](assets/term-cues/sample-space.jpg)

==Example.== A commuter passes through three traffic lights. At each light she either stops, $s$, or continues, $c$. The sample space is

$$\Omega=\{ccc,\ ccs,\ css,\ csc,\ sss,\ ssc,\ scc,\ scs\}.$$

Here $csc$ means that she continues through the first light, stops at the second light and continues through the third light.

An **event** is a subset of the sample space. The event that the commuter stops at the first light is $A=\{sss,\ ssc,\ scc,\ scs\}$. The event that she stops at the third light is $B=\{sss,\ scs,\ ccs,\ css\}$.

![Some tokens in a tray sit inside a loop of string.](assets/term-cues/event.jpg)

### Union, intersection and complement

The **union** $A\cup B$ is the event that $A$ occurs or $B$ occurs or both occur. It contains the outcomes that are in $A$ or in $B$ or in both:

$$A\cup B=\{sss,\ ssc,\ scc,\ scs,\ ccs,\ css\}.$$

![Two overlapping loops with both loops filled.](assets/term-cues/union.jpg)

The **intersection** $A\cap B$ is the event that both $A$ and $B$ occur. It contains the outcomes that are common to $A$ and $B$: $A\cap B=\{sss,\ scs\}$.

![Two overlapping loops with only the shared lens filled.](assets/term-cues/intersection.jpg)

The **complement** $A^{c}$ is the event that $A$ does not occur. It contains every outcome of the sample space that is not in $A$. The complement of “she stops at the first light” is “she continues at the first light”: $A^{c}=\{ccc,\ ccs,\ css,\ csc\}$.

![A tray filled everywhere except inside one loop.](assets/term-cues/complement.jpg)

The **empty set** $\varnothing$ is the set with no elements. Two events $A$ and $C$ are **disjoint** if they have no outcomes in common, that is, $A\cap C=\varnothing$. For example, let $C=\{ccc\}$, the event that she continues through all three lights. Then $A\cap C=\varnothing$.

![An empty open box with nothing inside.](assets/term-cues/empty-set.jpg)
![Two loops apart from each other, with no overlap.](assets/term-cues/disjoint.jpg)

### Draw the sets: Venn diagrams

A **Venn diagram** draws each set as a closed shape. A point inside a shape is an element of that set. Overlaps show intersections. A large rectangle often stands for the whole sample space.

![Two overlapping loops inside a rectangle tray.](assets/term-cues/venn-diagram.jpg)

The edges of the shapes cut the diagram into **regions**. A region is a piece of the diagram that no edge crosses. All points in one region are inside the same shapes.

![A board cut by crossing loops into separate coloured pieces.](assets/term-cues/region.jpg)

Two overlapping shapes give four regions:

$$A\cap B^{c},\qquad A\cap B,\qquad A^{c}\cap B,\qquad A^{c}\cap B^{c}.$$

![The commuter outcomes placed in the four regions of two overlapping circles.](assets/worked-commuter.png)

The commuter outcomes fall into these regions as follows. $A\cap B^{c}=\{ssc,\ scc\}$, $A\cap B=\{sss,\ scs\}$, $A^{c}\cap B=\{ccs,\ css\}$ and $A^{c}\cap B^{c}=\{ccc,\ csc\}$. Each outcome is in exactly one region.

The regions are disjoint, so probabilities add over them. This gives the addition law:

$$P(A\cup B)=P(A)+P(B)-P(A\cap B).$$

The sum $P(A)+P(B)$ counts the region $A\cap B$ twice, so we subtract it once.

![A token lies in the part of the figure that is inside the rectangle, the triangle and the ellipse.](assets/teach-inside.jpg)

==Rule.== To name a region, take one point in it. For each shape, ask “Is the point inside this shape?” The list of yes answers names the region. Three shapes give $2^{3}=8$ possible lists, so they can make at most 8 regions, the outside included.

!!Check.!! In the GATE figure, the rectangle is one of the three sets. No shape stands for the whole sample space. Ask the inside question for the rectangle, the triangle and the ellipse.

### Worked example: a code number for each region

![Three circles with the numbers 1, 2 and 4; each region shows the sum of the numbers of the circles that contain it.](assets/worked-codes.png)

Three circles carry the numbers 1, 2 and 4. Give each region the sum of the numbers of the circles that contain it.

| Inside circles | Sum |
| --- | --- |
| 1 only | 1 |
| 2 only | 2 |
| 1 and 2 | 3 |
| 4 only | 4 |
| 1 and 4 | 5 |
| 2 and 4 | 6 |
| 1, 2 and 4 | 7 |
| none | 0 |

Every region gets a different sum, from 0 to 7. With the numbers 1, 2 and 4, a sum tells you exactly which circles contain the region.

==What changes.== Use the numbers 1, 2 and 3 in place of 1, 2 and 4. The region inside circles 1 and 2 only has the sum $1+2=3$. The region inside circle 3 only also has the sum 3. Two different regions now share a number. A label then does not tell you the region, but a region still tells you its label.

!!Check.!! A figure that already shows some region labels lets you test the rule. Find a labelled region that lies inside two shapes. If its label equals the sum of the two shape numbers, the sum rule is the rule of the figure.

## Practice

1. Let $\Omega=\{1,2,3,4,5,6,7,8,9,10\}$. Let $A$ be the event “the number is even” and $B$ the event “the number is a multiple of 3”. List $A\cup B$, $A\cap B$, $A^{c}$ and $A\cap B^{c}$.
2. Two events $A$ and $B$ overlap inside a rectangle for $\Omega$. Write a set expression for each of the four regions. Let $C$ be the event that $A$ occurs or $B$ occurs, but not both. Which regions make up $C$? Write $C$ with unions, intersections and complements.
3. Three overlapping circles carry the numbers 1, 2 and 4, and each region has the sum of the numbers of the circles that contain it. (a) Which number is in the region inside circles 1 and 4 only? (b) Which circles contain the region with the number 6? (c) Change the numbers to 1, 2 and 3. Name two different regions that get the same number.
4. In a class of 40 students, 22 study Python, 18 study statistics and 7 study both. Draw a Venn diagram with two overlapping circles. How many students study only Python? How many study only statistics? How many study neither?
