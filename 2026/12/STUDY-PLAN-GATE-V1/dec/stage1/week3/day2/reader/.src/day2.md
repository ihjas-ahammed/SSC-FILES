# One step at a time {tab=WEEK 3 · DAY 2}

Each of the four questions is answered by doing one small step, then the next. A z-score shifts a value by the mean and then scales it by the standard deviation. A relational-algebra expression filters, joins and projects, working out from the innermost parentheses. A piecewise function is made smooth one seam at a time: first the values must meet, then the slopes. Binary search makes one comparison and keeps one half, so its count grows by one each time the size doubles.

### Why these questions are together

- **Database Management & Warehousing · 2024 Q.27.** The z-score of ₹106000 is $(106000-96000)/21000\approx0.476$. The minimum and the maximum in the question are not used: they belong to min-max normalization. The reading teaches the mean and the standard deviation first, then all three normalization methods of Han and Kamber §3.5.2, so the student can tell which numbers each method needs.
- **Database Management & Warehousing · 2025 Q.17.** $\pi_{owner}(Own\bowtie(\sigma_{color=\text{“red”}}(Car\bowtie\sigma_{maker=\text{“ABC”}}Make)))$ is read from the inside out: ABC models, then red cars of those models, then their owners. The reading teaches select, project, Cartesian product and natural join, then a rules card for reading a chain.
- **Calculus & Optimization · 2024 Q.37.** At each seam the values must meet (continuity) and the one-sided derivatives must agree (differentiability). The two seams give four equations: $4a-2b+c=2$, $4a+2b+c=2$, $-4a+b=-1$, $4a+b=1$, so $a=\tfrac14$, $b=0$, $c=1$.
- **Programming, Data Structures & Algorithms · 2024 Q.40.** One comparison with the middle entry, then one search of at most $\lfloor n/2\rfloor$ entries: $F(n)=F(\lfloor n/2\rfloor)+1$.

All four are "do one step, then repeat on what is left": shift then scale, the inner operation then the outer one, the left seam then the right seam, one comparison then the half that is left.


## How many spreads above the mean? {disc=Database Management & Warehousing | q=GATE DA 2024 · Q.27}

:::exam GATE DA 2024 · Q.27 · paper p. 17

Let the minimum, maximum, mean and standard deviation values for the attribute income of data scientists be ₹46000, ₹170000, ₹96000, and ₹21000, respectively. The z-score normalized income value of ₹106000 is closest to which **ONE** of the following options?

- (A) 0.217
- (B) 0.476
- (C) 0.623
- (D) 2.304

:::

### The centre and the spread of an attribute

A data set describes many objects, for example many customers. Each object has values for a list of properties. A **numeric attribute** is a property whose values are numbers that we can add and compare, such as *income*, *age* or *height*. We write the $n$ observed values of an attribute $A$ as $v_1,v_2,\dots,v_n$.

![A row of five wooden rods of different lengths standing side by side on one shelf, each rod one person's value of the same property.](assets/term-cues/numeric-attribute.jpg){cue}

:::check
Which property is a numeric attribute of a customer?
(a) city  (b) monthly spend in rupees  (c) favourite colour  (d) customer name
:::

:::ans Check
**(b)** Spend is a number that we can add and compare. A city or a colour is a name.
:::

The **mean** of the values is their sum divided by their count. It is the balance point of the values.

$$\bar A=\frac{v_1+v_2+\dots+v_n}{n}=\frac{1}{n}\sum_{i=1}^{n}v_i. \tag{1}$$

The bar over $A$ means "the mean of $A$". For the values 2, 4, 4, 4, 5, 5, 7, 9 the sum is 40 and the count is 8, so $\bar A=40/8=5$.

![A see-saw plank carries weights at different places, and it balances on a single pivot placed under the middle of the weights.](assets/term-cues/mean.jpg){cue}

:::check
The values are 3, 7, 8, 10, 12. What is their mean?
(a) 7  (b) 8  (c) 9  (d) 40
:::

:::ans Check
**(b)** $(3+7+8+10+12)/5=40/5=8$.
:::

The **minimum** and the **maximum** are the smallest and the largest values. The **range** is $\max-\min$. For 2, 4, 4, 4, 5, 5, 7, 9 the minimum is 2, the maximum is 9 and the range is 7.

![A row of rods of different lengths with the shortest rod and the tallest rod lifted out at the two ends of the row.](assets/term-cues/range.jpg){cue}

:::check
The values are 15, 4, 22, 9. What is the range?
(a) 4  (b) 13  (c) 18  (d) 22
:::

:::ans Check
**(c)** $22-4=18$.
:::

The **deviation** of a value $v_i$ is $v_i-\bar A$: how far the value is from the mean. Always subtract in this order, value minus mean. !!A value above the mean has a positive deviation; a value below the mean has a negative deviation.!! For the mean 5, the value 9 has the deviation $9-5=+4$ and the value 2 has the deviation $2-5=-3$.

![A horizontal line with a centre post; one arrow reaches right from the post to a ball, and one shorter arrow reaches left from the post to another ball.](assets/term-cues/deviation.jpg){cue}

:::check
The mean of an attribute is 50. What is the deviation of the value 38?
(a) 12  (b) $-12$  (c) 88  (d) 0.76
:::

:::ans Check
**(b)** Value minus mean: $38-50=-12$. The value is below the mean.
:::

The deviations of a data set always add up to zero, because the mean is the balance point. So we cannot use their plain sum to measure spread. We square each deviation first, so that every term is positive.

The **variance** of the values is the mean of the squared deviations:

$$\sigma^{2}=\frac{1}{n}\sum_{i=1}^{n}(v_i-\bar A)^{2}. \tag{2}$$

The **standard deviation** $\sigma_A$ (Greek letter sigma) is the square root of the variance. It has the same units as the values: if *income* is in rupees, $\sigma_A$ is in rupees too. A small $\sigma_A$ means the values stay close to the mean; a large $\sigma_A$ means they spread out.

:::look Standard deviation of 2, 4, 4, 4, 5, 5, 7, 9
$$\begin{aligned}\bar A&=40/8=5 &&\text{equation (1)}\\ v_i-\bar A&=-3,-1,-1,-1,0,0,2,4 &&\text{value minus mean}\\ (v_i-\bar A)^{2}&=9,1,1,1,0,0,4,16 &&\text{square each one}\\ \sigma^{2}&=32/8=4 &&\text{mean of the squares}\\ \sigma_A&=\sqrt4=2 &&\text{square root}\end{aligned}$$
:::

![Two rows of balls around a centre post: in the first row the balls sit close to the post, in the second row the same number of balls spread far out to both sides.](assets/term-cues/standard-deviation.jpg){cue}

:::check
The values are 1, 3, 5, 7. Their mean is 4. What is their standard deviation?
(a) 2  (b) $\sqrt5$  (c) 5  (d) 16
:::

:::ans Check
**(b)** Deviations $-3,-1,1,3$; squares $9,1,1,9$; variance $20/4=5$; $\sigma=\sqrt5$.
:::

:::check
The values of *weight* are in kilograms. In which unit is the standard deviation of *weight*?
(a) kilograms  (b) square kilograms  (c) it has no unit  (d) percent
:::

:::ans Check
**(a)** $\sigma$ is the square root of a mean of squared kilograms, so it is in kilograms.
:::

An **outlier** is a value that is very far from most of the other values. One outlier can move the minimum or the maximum a long way.

![A tight group of small balls on a line, and one ball far away at the right end of the line.](assets/term-cues/outlier.jpg){cue}

:::check
The ages in a class are 19, 20, 20, 21, 22 and 64. Which value is an outlier?
(a) 19  (b) 21  (c) 22  (d) 64
:::

:::ans Check
**(d)** 64 is far from the group 19–22.
:::

### Why we normalize, and the min-max method

The unit of measurement can change the result of an analysis. Height in centimetres has numbers about 100 times larger than height in metres. A method that adds or compares distances then gives height a much larger effect, or "weight", than an attribute with small numbers.

![A see-saw with a huge crate on one end and a small pebble on the other is pushed down on the crate side; beside it the same see-saw balances after both loads are reduced to two equal-size blocks.](assets/teach-outweigh.jpg)

**Normalization** changes the values of an attribute so that they fall in a small, common range such as $[0,1]$ or $[-1,1]$. Then every attribute has about the same effect, whatever its unit. Normalization helps methods that use distances, such as nearest-neighbour classification and clustering. The words *normalize* and *standardize* mean the same thing here.

![Three ropes of very different lengths are each folded and cut to fit into the same small box, so all three now fit side by side.](assets/term-cues/normalization.jpg){cue}

:::check
Why do we normalize *income* (in rupees) and *number of children* before we compute distances between customers?
(a) to make the incomes larger  (b) so that income does not outweigh the other attribute only because its numbers are large  (c) to remove outliers  (d) to sort the customers
:::

:::ans Check
**(b)** Normalization gives the attributes about the same effect, whatever the size of their numbers.
:::

**Min-max normalization** sends the minimum of $A$ to the new minimum, the maximum of $A$ to the new maximum, and every other value to the same relative place in between.

![A long ruler is laid against a short ruler; the left ends meet, the right ends meet, and a mark half-way along the long ruler lines up with the half-way mark of the short ruler.](assets/term-cues/min-max-normalization.jpg){cue}

:::check
The scores of a test go from 20 to 70. With min-max normalization to $[0,1]$, what is the new value of the score 45?
(a) 0.25  (b) 0.5  (c) 0.64  (d) 0.9
:::

:::ans Check
**(b)** $(45-20)/(70-20)=25/50=0.5$.
:::

As a formula:

$$v'_i=\frac{v_i-\min_A}{\max_A-\min_A}\,(\text{new}\max_A-\text{new}\min_A)+\text{new}\min_A. \tag{3}$$

Here $v'_i$ (read "v-i prime") is the new value. For the new range $[0,1]$ the formula is shorter. It gives the fraction of the way from the minimum to the maximum:

$$v'_i=\frac{v_i-\min_A}{\max_A-\min_A}.$$

:::see Min-max to [0, 1] for 2, 4, 5, 9
| value $v$ | $v-\min$ | $\div(\max-\min)$ | new value $v'$ |
| --- | --- | --- | --- |
| 2 | 0 | $0/7$ | 0 |
| 4 | 2 | $2/7$ | 0.286 |
| 5 | 3 | $3/7$ | 0.429 |
| 9 | 7 | $7/7$ | 1 |

The minimum 2 goes to 0, the maximum 9 goes to 1, and 5 is $3/7$ of the way from 2 to 9.
:::


:::check
With min-max normalization to $[0,1]$ for the same scores (minimum 20, maximum 70), a new student scores 80. What is the new value?
(a) 1  (b) 1.2  (c) 0.8  (d) 0
:::

:::ans Check
**(b)** $(80-20)/50=1.2$: out of bounds, because 80 is above the old maximum.
:::

!!Min-max normalization depends on the minimum and the maximum.!! A future value outside the old range gives a new value outside $[0,1]$ (an "out-of-bounds" result), and one outlier squeezes all the other values together. The next method avoids both problems.

**Normalization by decimal scaling** moves the decimal point. It divides each value by $10^{j}$, where $j$ is the smallest whole number such that every new value has absolute value less than 1.

![A long number strip slides to the left past a fixed dot, so that the whole strip now sits just right of the dot.](assets/term-cues/decimal-scaling.jpg){cue}

:::check
The values of an attribute go from $-480$ to $735$. What is $j$ for decimal scaling, and what is the new value of 735?
(a) $j=2$, 7.35  (b) $j=3$, 0.735  (c) $j=4$, 0.0735  (d) $j=3$, 0.480
:::

:::ans Check
**(b)** The largest absolute value is 735, so $j=3$ gives $735/1000=0.735<1$; $j=2$ gives 7.35, which is too large.
:::

As a formula:

$$v'_i=\frac{v_i}{10^{j}}. \tag{4}$$



### z-score normalization

**z-score normalization** (also called *zero-mean normalization*) measures a value in standard deviations from the mean:

$$v'_i=\frac{v_i-\bar A}{\sigma_A}. \tag{5}$$

Here $\bar A$ is the mean and $\sigma_A$ is the standard deviation of the attribute $A$. The new value is called the **z-score** of $v_i$. The method uses only the mean and the standard deviation. It does not use the minimum or the maximum, so we can use it when the real minimum and maximum are not known, or when outliers would spoil min-max normalization.

![A tape measure starts at a post in the middle; equal stretches of tape to the right and to the left are each one same length, and a ball sits one and a half stretches to the right.](assets/term-cues/z-score.jpg){cue}

:::check
A value of an attribute has the z-score 2. What does this tell us?
(a) the value is 2 more than the mean  (b) the value is 2 standard deviations above the mean  (c) the value is twice the mean  (d) the value is 2% above the mean
:::

:::ans Check
**(b)** A z-score counts standard deviations from the mean; the sign + means above.
:::

==The z-score is made in two steps: shift, then scale.==

:::look Two steps make a z-score
$$\begin{aligned}\text{step 1: shift}\quad&d=v-\bar A &&\text{distance from the mean}\\ \text{step 2: scale}\quad&z=d/\sigma_A &&\text{count it in }\sigma\text{'s}\\ \text{so}\quad&z=(v-\bar A)/\sigma_A &&\text{equation (5)}\end{aligned}$$
:::

![A number line in rupees is moved so that the mean sits at 0, then stretched so that one standard deviation is one unit long.](assets/look-shift-scale.pdf)

:::see Exam marks: mean 60, standard deviation 8
| mark $v$ | shift: $v-60$ | scale: $\div 8$ | z-score |
| --- | --- | --- | --- |
| 72 | 12 | $12/8$ | 1.5 |
| 60 | 0 | $0/8$ | 0 |
| 48 | $-12$ | $-12/8$ | $-1.5$ |

The mark 72 is one and a half standard deviations above the mean. The mean itself has the z-score 0. The mark 48 is just as far below the mean, so its z-score is negative.
:::

So the z-score answers one question: ==how many standard deviations is the value above (+) or below (−) the mean?== Read the sign from the order "value minus mean".

![The marks of a class on a number line, with tick marks at the mean and at one standard deviation on each side.](assets/setup-marks-line.pdf)

The picture shows a test with the mean 50 and the standard deviation 10.

:::check
For this test (mean 50, standard deviation 10), what is the z-score of the mark 65?
(a) 0.65  (b) 1.5  (c) 15  (d) $-1.5$
:::

:::ans Check
**(b)** $(65-50)/10=1.5$.
:::

:::check
For this test (mean 50, standard deviation 10), which mark has the z-score $-2$?
(a) 30  (b) 48  (c) 70  (d) 52
:::

:::ans Check
**(a)** $50+(-2)(10)=30$.
:::

:::check
For this test (mean 50, standard deviation 10), a student has the z-score 0. What was the mark?
(a) 0  (b) 10  (c) 50  (d) 60
:::

:::ans Check
**(c)** A z-score of 0 means a deviation of 0: the value is the mean.
:::

When a question gives more numbers than the formula needs, pick only the ones the formula uses. ==Equation (5) needs three numbers: the value, the mean and the standard deviation.==

:::check
For the attribute *rent*: minimum ₹4000, maximum ₹52000, mean ₹18000, standard deviation ₹6000. Which numbers do we need for the z-score of ₹27000?
(a) minimum and maximum  (b) mean and standard deviation  (c) minimum and mean  (d) all four
:::

:::ans Check
**(b)** Equation (5) uses only the mean and the standard deviation (with the value itself).
:::

:::check
For the same *rent* data (mean ₹18000, standard deviation ₹6000), what is the z-score of ₹27000?
(a) 0.5  (b) 1.5  (c) 4.5  (d) 0.19
:::

:::ans Check
**(b)** $(27000-18000)/6000=9000/6000=1.5$.
:::

![Two measuring tapes with different scales lie side by side, both starting at the same centre post; a ball stands at the same stretch-count on both tapes.](assets/teach-common-ruler.jpg)

The z-score has no unit: we divide rupees by rupees. So a change of unit does not change it. If every value is multiplied by 100 (rupees to paise), the deviation and $\sigma_A$ both grow 100 times, and the ratio stays the same.

:::look z-scores of a whole attribute have mean 0 and standard deviation 1
$$\begin{aligned}\text{mean of }z&=\tfrac{1}{\sigma_A}\,\text{mean of }(v_i-\bar A) &&\text{divide by a constant}\\ &=\tfrac{1}{\sigma_A}\cdot0=0 &&\text{deviations add to 0}\\ \text{variance of }z&=\tfrac{1}{n}\textstyle\sum z_i^{2}=\tfrac{1}{\sigma_A^{2}}\cdot\tfrac{1}{n}\sum(v_i-\bar A)^{2} &&\text{mean of }z\text{ is }0\\ &=\sigma_A^{2}/\sigma_A^{2}=1 &&\text{equation (2)}\end{aligned}$$
:::

:::check
We change the heights of a class from metres to centimetres and compute the z-scores again. What happens to each z-score?
(a) it is 100 times larger  (b) it stays the same  (c) it is 100 times smaller  (d) it becomes 0
:::

:::ans Check
**(b)** The deviation and $\sigma$ both grow 100 times; their ratio does not change.
:::

:::check
We compute the z-score of every value of an attribute. What is the mean of these z-scores?
(a) 0  (b) 1  (c) $\bar A$  (d) $\sigma_A$
:::

:::ans Check
**(a)** The deviations add to 0, so the z-scores add to 0.
:::

:::card The three normalization methods
1. **Min-max:** $v'=\dfrac{v-\min}{\max-\min}(\text{new}\max-\text{new}\min)+\text{new}\min$. Uses the minimum and the maximum. Gives the new range exactly; a new value outside the old range goes out of bounds.
2. **z-score:** $v'=\dfrac{v-\bar A}{\sigma_A}$. Uses the mean and the standard deviation. Counts standard deviations above (+) or below (−) the mean; no unit.
3. **Decimal scaling:** $v'=v/10^{j}$, with the smallest $j$ that makes every $|v'|<1$. Uses the largest absolute value.
:::

### Practice
:::prob Practice 1
The values of an attribute are **200, 300, 400, 600, 1000**.

**a)** Normalize each value by min-max normalization to $[0,1]$.

**b)** The mean is 500 and the standard deviation is $\sqrt{80000}\approx282.8$. Find the z-score of each value.

**c)** Normalize each value by decimal scaling.
:::

:::prob Practice 2
The attribute *age* in a data set has the minimum 13, the maximum 70, the mean 29.96 and the standard deviation 12.94 years. Transform the age **35**:

**a)** by min-max normalization to $[0.0,1.0]$;

**b)** by z-score normalization;

**c)** by decimal scaling.

**d)** Which method would you prefer for these ages? Give one reason.
:::

:::prob Practice 3
Asha is **172 cm** tall and weighs **70 kg**. In her class the height has the mean 160 cm and the standard deviation 6 cm. The weight has the mean 55 kg and the standard deviation 10 kg.

**a)** Find the z-score of her height and of her weight.

**b)** Is she more unusual in height or in weight? Use the z-scores.

**c)** We write all heights in metres and do the work again. Does the z-score of her height change? Say why.
:::

:::prob Practice 4
For an attribute with the mean **80** and the standard deviation **12**:

**a)** Which value has the z-score $-1.5$?

**b)** Which value has the z-score 0?

**c)** We compute the z-scores of all the values. What are the mean and the standard deviation of these z-scores?
:::


### GATE answer key
:::solution 2024 Q.27 · B (0.476)
$(106000-96000)/21000=0.476$.

Answer **(B)**.
:::


## Filter, join, then keep the columns you need {disc=Database Management & Warehousing | q=GATE DA 2025 · Q.17}

:::exam GATE DA 2025 · Q.17 · paper p. 12

Consider the following three relations:

$$\begin{aligned}&\texttt{Car}\ (\texttt{model, year, }\underline{\texttt{serial}}\texttt{, color})\\ &\texttt{Make}\ (\texttt{maker, }\underline{\texttt{model}})\\ &\texttt{Own}\ (\underline{\texttt{owner}}\texttt{, }\underline{\texttt{serial}})\end{aligned}$$

A tuple in Car represents a specific car of a given model, made in a given year, with a serial number and a color. A tuple in Make specifies that a maker company makes cars of a certain model. A tuple in Own specifies that an owner owns the car with a given serial number. Keys are underlined; (owner, serial) together form key for Own. ($\bowtie$ denotes natural join)

$$\pi_{\texttt{owner}}\bigl(\texttt{Own}\bowtie\bigl(\sigma_{\texttt{color}=\text{“red”}}\bigl(\texttt{Car}\bowtie(\sigma_{\texttt{maker}=\text{“ABC”}}\texttt{Make})\bigr)\bigr)\bigr)$$

Which one of the following options describes what the above expression computes?

- (A) All owners of a red car, a car made by ABC, or a red car made by ABC
- (B) All owners of more than one car, where at least one car is red and made by ABC
- (C) All owners of a red car made by ABC
- (D) All red cars made by ABC

:::

### Relations, keys and the symbols of the algebra

A **relation** is a table whose rows are all different. Each row is a **tuple**: one value for each column, in a fixed order. Each column is an **attribute** and has a name. We write a relation as its name followed by its attributes, for example $Book(bid, title, genre, price)$. This list is the *relation schema*.

![A stack of index cards, every card divided into the same four coloured cells in the same order, and no two cards alike.](assets/term-cues/relation.jpg){cue}

:::check
The relation $Flight(fno, src, dst, fare)$ has 12 rows. How many values does one tuple of $Flight$ hold?
(a) 1  (b) 4  (c) 12  (d) 48
:::

:::ans Check
**(b)** One value for each of the 4 attributes.
:::

A **key** of a relation is a set of attributes whose values are different in every tuple. A schema shows the key underlined. If two attributes are underlined, only the pair together is unique: in $Visit(\underline{pid},\underline{day})$ one patient can come on many days, and one day can have many patients, but a (patient, day) pair occurs once.

![A row of identical lockers, each with its own differently cut key; two keys on one ring open one locker together.](assets/term-cues/key.jpg){cue}

:::check
In $Enrol(\underline{sid},\underline{cid})$ the key is the pair $(sid, cid)$. Which statement is true?
(a) each student takes one course only  (b) a student can take many courses, but each (student, course) pair occurs once  (c) each course has one student only
:::

:::ans Check
**(b)** Only the pair is unique; each part alone can repeat.
:::

The **relational algebra** is a query language: a set of operations that each take one or two relations as input and give a new relation as output. Because the output is again a relation, we can feed it into the next operation. An operation on one relation is *unary*; an operation on two relations is *binary*.

![Three trays of cards pass one after another through two machines; each machine takes a tray in and puts a new tray out, and the second machine takes the first machine's output tray.](assets/term-cues/relational-algebra.jpg){cue}

:::check
What does every relational-algebra operation give as its output?
(a) a number  (b) a relation  (c) true or false  (d) a diagram
:::

:::ans Check
**(b)** The output is again a relation, so we can feed it into the next operation.
:::

The algebra uses Greek letters and set symbols. Learn them before the first expression:

| symbol | read as | what it does |
| --- | --- | --- |
| $\sigma_{P}(r)$ | sigma, **select** | keeps the rows of $r$ that make $P$ true |
| $\Pi_{A,B}(r)$ or $\pi_{A,B}(r)$ | pi, **project** | keeps only the columns $A$, $B$ of $r$ |
| $r\times s$ | times, **Cartesian product** | pairs every row of $r$ with every row of $s$ |
| $r\bowtie s$ | bow-tie, **natural join** | pairs the rows that agree on the common columns |
| $\wedge$, $\vee$, $\neg$ | and, or, not | join conditions inside $P$ |

:::check
Which symbol keeps only some of the columns of a relation?
(a) $\sigma$  (b) $\Pi$  (c) $\times$  (d) $\wedge$
:::

:::ans Check
**(b)** $\Pi$ projects onto the listed columns.
:::

### Select keeps rows, project keeps columns

The **select** operation $\sigma_{P}(r)$ keeps the tuples of $r$ that satisfy the **predicate** $P$. A predicate is a condition that is true or false for each tuple, such as $genre=\text{“poetry”}$ or $price<300$. The predicate is written as a subscript to $\sigma$, and the relation follows in parentheses. A predicate can use the comparisons $=,\ne,<,\le,>,\ge$, and it can join conditions with $\wedge$ (and), $\vee$ (or) and $\neg$ (not).

![A sieve over a tray: cards of one colour fall through into the tray and the other cards stay on top of the sieve.](assets/term-cues/select.jpg){cue}

:::check
A table has 5 rows with the prices 120, 450, 300, 80 and 610. How many rows has $\sigma_{price>300}$ of this table?
(a) 1  (b) 2  (c) 3  (d) 5
:::

:::ans Check
**(b)** Only 450 and 610 are greater than 300; 300 itself is not.
:::

:::see Select on Book
| bid | title | genre | price |
| --- | --- | --- | --- |
| B1 | Gitanjali | poetry | 250 |
| B2 | Malgudi Days | fiction | 300 |
| B3 | Wings of Fire | memoir | 200 |
| B4 | Leaves of Grass | poetry | 450 |

<->

$\sigma_{genre=\text{“poetry”}}(Book)$ keeps B1 and B4: 2 rows, all 4 columns.

$\sigma_{genre=\text{“poetry”}\wedge price<300}(Book)$ keeps only B1: both conditions must be true for the same row.

$\sigma_{genre=\text{“poetry”}\vee price<300}(Book)$ keeps B1, B3 and B4: one true condition is enough.
:::

![The relation Flight with four rows: F1 COK DEL 6000, F2 COK BLR 2500, F3 BOM DEL 4500, F4 COK DEL 3900.](assets/setup-flight.pdf)

:::check
For this $Flight$ table, how many rows has $\sigma_{src=\text{“COK”}}(Flight)$?
(a) 1  (b) 2  (c) 3  (d) 4
:::

:::ans Check
**(c)** F1, F2 and F4 start at COK.
:::

:::check
For this $Flight$ table, which flights are in $\sigma_{src=\text{“COK”}\wedge fare<5000}(Flight)$?
(a) F1, F2, F4  (b) F2, F4  (c) F2, F3, F4  (d) F4 only
:::

:::ans Check
**(b)** F1 is from COK but its fare 6000 is not below 5000.
:::

:::check
For this $Flight$ table, how many rows has $\sigma_{dst=\text{“DEL”}\vee fare<3000}(Flight)$?
(a) 1  (b) 2  (c) 3  (d) 4
:::

:::ans Check
**(d)** F1, F3, F4 go to DEL and F2 costs 2500.
:::

The **project** operation $\Pi_{A_1,\dots,A_k}(r)$ keeps only the listed attributes of $r$ and leaves the other columns out. A relation is a set, so ==project removes duplicate rows==. In the *Book* table above, $\Pi_{genre}(Book)$ is poetry, fiction, memoir: 3 rows, not 4, because "poetry" occurs twice.

![A stack of cards passes through a narrow slot that lets only one coloured strip of each card through; identical strips fall onto one single pile.](assets/term-cues/project.jpg){cue}

:::check
A table has 4 rows whose *city* values are Kochi, Pune, Kochi and Kochi. How many rows has $\Pi_{city}$ of this table?
(a) 1  (b) 2  (c) 3  (d) 4
:::

:::ans Check
**(b)** Kochi and Pune; the three "Kochi" rows become one.
:::

![The relation Visit with four rows: P1 Rao Mon, P2 Rao Tue, P1 Sen Tue, P3 Rao Mon.](assets/setup-visit.pdf)

:::check
For this $Visit$ table, how many rows has $\Pi_{doctor}(Visit)$?
(a) 1  (b) 2  (c) 3  (d) 4
:::

:::ans Check
**(b)** Rao and Sen; the three "Rao" values become one row.
:::

:::check
For this $Visit$ table, how many rows has $\Pi_{doctor,\,day}(Visit)$?
(a) 2  (b) 3  (c) 4  (d) 6
:::

:::ans Check
**(b)** (Rao, Mon), (Rao, Tue), (Sen, Tue); (Rao, Mon) occurs twice.
:::

We can put one operation inside another. This is **composition**: the output of the inner operation is the input of the outer one. ==Read an expression from the inside out:== work out the innermost parentheses first.

![Three nesting bowls: a small bowl inside a medium bowl inside a large bowl, with a ball in the smallest bowl.](assets/term-cues/composition.jpg){cue}

:::check
In $\Pi_{A}(\sigma_{P}(r))$, which operation is done first?
(a) $\Pi_{A}$  (b) $\sigma_{P}$  (c) both at the same time
:::

:::ans Check
**(b)** The innermost parentheses come first.
:::

:::see Read from the inside out
$\Pi_{title}(\sigma_{genre=\text{“poetry”}}(Book))$ on the *Book* table above:

**Inside:** $\sigma_{genre=\text{“poetry”}}(Book)$ gives the rows B1 and B4.

**Outside:** $\Pi_{title}$ of those rows gives Gitanjali, Leaves of Grass.

In words: the titles of the poetry books.
:::

!!The order matters.!! Once project removes a column, a later select cannot test that column. $\sigma_{genre=\text{“poetry”}}(\Pi_{title}(Book))$ has no meaning, because the inner result has no column *genre*.

:::check
For the $Visit$ table above (P1 Rao Mon, P2 Rao Tue, P1 Sen Tue, P3 Rao Mon), what is $\Pi_{pid}(\sigma_{doctor=\text{“Rao”}}(Visit))$?
(a) $\{P1\}$  (b) $\{P1,P2\}$  (c) $\{P1,P2,P3\}$  (d) $\{Rao\}$
:::

:::ans Check
**(c)** Rao saw P1 (Mon), P2 and P3.
:::

:::check
We want the patients who saw Sen in $Visit(pid, doctor, day)$. Which expression has a meaning?
(a) $\Pi_{pid}(\sigma_{doctor=\text{“Sen”}}(Visit))$  (b) $\sigma_{doctor=\text{“Sen”}}(\Pi_{pid}(Visit))$  (c) both  (d) neither
:::

:::ans Check
**(a)** In (b) the inner project removes *doctor*, so the select cannot test it.
:::

### Cartesian product and natural join

![Cards pass first through a sieve that keeps only one colour, then each kept card clicks into a matching jigsaw card from a second pile, and finally a slot cuts off one strip of each joined pair.](assets/teach-pipeline.jpg)

Many questions need data from two relations at once. The **Cartesian product** $r\times s$ pairs every tuple of $r$ with every tuple of $s$. Its attributes are those of $r$ followed by those of $s$. If $r$ has $n_1$ tuples and $s$ has $n_2$ tuples, then $r\times s$ has $n_1n_2$ tuples. When both relations have an attribute with the same name, we put the relation name in front to tell them apart, as in $r.A$ and $s.A$.

![Two cards of one colour on the left and three cards of another colour on the right; strings join every left card to every right card, six strings in all.](assets/term-cues/cartesian-product.jpg){cue}

:::check
$r$ has 3 tuples and $s$ has 4 tuples. How many tuples has $r\times s$?
(a) 7  (b) 12  (c) 3  (d) 4
:::

:::ans Check
**(b)** Every one of the 3 tuples pairs with every one of the 4: $3\times4=12$.
:::

:::see Product of Colour and Size
| colour |
| --- |
| red |
| blue |

<->

| size |
| --- |
| S |
| M |
| L |

<->

$Colour\times Size$: (red, S), (red, M), (red, L), (blue, S), (blue, M), (blue, L). That is $2\times3=6$ rows and $1+1=2$ columns.
:::

:::check
$r$ has 4 tuples and 3 attributes. $s$ has 5 tuples and 2 other attributes. How many tuples and attributes has $r\times s$?
(a) 9 tuples, 5 attributes  (b) 20 tuples, 5 attributes  (c) 20 tuples, 6 attributes  (d) 9 tuples, 6 attributes
:::

:::ans Check
**(b)** $4\times5=20$ tuples; $3+2=5$ attributes.
:::

Most pairs of a product make no sense: an employee paired with another employee's department. The **natural join** $r\bowtie s$ keeps only the sensible pairs. It works in three steps:

1. Form the Cartesian product $r\times s$.
2. Keep the pairs that have ==equal values on every attribute that appears in both schemas== (the *common attributes*).
3. Keep one copy of each common attribute.

$$r\bowtie s=\Pi_{R\cup S}\bigl(\sigma_{r.A_1=s.A_1\wedge\dots\wedge r.A_n=s.A_n}(r\times s)\bigr), \tag{1}$$

where $R$ and $S$ are the attribute lists of $r$ and $s$, and $A_1,\dots,A_n$ are the common attributes.

![Two cards with jigsaw-puzzle edges lock together only where the tab shape on one card matches the gap shape on the other; a card with a different tab stays apart.](assets/term-cues/natural-join.jpg){cue}

:::check
Which pairs of tuples does $r\bowtie s$ keep?
(a) every pair  (b) the pairs that agree on every common attribute  (c) the pairs that differ on the common attributes  (d) only the first pair
:::

:::ans Check
**(b)** Step 2 keeps the pairs with equal values on the common attributes.
:::

:::see Emp joined with Dept on the common attribute did
| eid | ename | did |
| --- | --- | --- |
| E1 | Anu | D1 |
| E2 | Ben | D2 |
| E3 | Chen | D1 |

<->

| did | dname |
| --- | --- |
| D1 | Sales |
| D2 | Audit |
| D3 | Legal |

<==>

| eid | ename | did | dname |
| --- | --- | --- | --- |
| E1 | Anu | D1 | Sales |
| E2 | Ben | D2 | Audit |
| E3 | Chen | D1 | Sales |

The product has $3\times3=9$ pairs. Only 3 pairs agree on *did*. D3 has no employee, so Legal is not in the result.
:::

![Two relations: Student(sid, sname) with S1 Ira, S2 Jay, S3 Kim; Enrol(sid, cid) with S1 C1, S1 C2, S3 C1.](assets/setup-enrol.pdf)

:::check
For these tables, how many tuples has $Student\bowtie Enrol$?
(a) 2  (b) 3  (c) 6  (d) 9
:::

:::ans Check
**(b)** S1 matches twice (C1, C2) and S3 once (C1).
:::

:::check
For these tables, which student does not appear in $Student\bowtie Enrol$?
(a) Ira  (b) Jay  (c) Kim  (d) every student appears
:::

:::ans Check
**(b)** S2 (Jay) has no row in $Enrol$.
:::

:::check
For these tables, what are the attributes of $Student\bowtie Enrol$?
(a) sid, sname, cid  (b) sid, sname, sid, cid  (c) sname, cid  (d) sid only
:::

:::ans Check
**(a)** One copy of the common attribute *sid*.
:::

The common attributes decide the join. If $r$ and $s$ have no attribute in common, step 2 has nothing to test, and $r\bowtie s=r\times s$. The natural join is also *associative*: $(r\bowtie s)\bowtie t=r\bowtie(s\bowtie t)$, so we can join three relations in a chain without worrying about the brackets.

:::check
$r(a,b,c)$ and $s(c,d)$ are joined. On which attribute does $r\bowtie s$ match tuples?
(a) $a$  (b) $c$  (c) $d$  (d) no attribute: it is $r\times s$
:::

:::ans Check
**(b)** $c$ is the only attribute in both schemas.
:::

:::check
$p(a,b)$ and $q(c,d)$ have no common attribute. What is $p\bowtie q$?
(a) an empty relation  (b) $p\times q$  (c) $p$  (d) it is not defined
:::

:::ans Check
**(b)** With no common attribute, nothing is tested.
:::

### Read a chain of operations in words

![Three nested bowls, the smallest inside the middle one inside the largest; an arrow spirals from the smallest bowl outwards.](assets/teach-inside-out.jpg)

A long expression is a chain of the steps above. Each tuple of the final result comes from ==one tuple of each joined relation, and all these tuples agree on their common attributes==. So every condition in the chain holds for that same combined tuple at the same time.


![Three relations: Student(sid, sname) with S1 Ira, S2 Jay, S3 Kim; Enrol(sid, cid) with S1 C1, S2 C2, S3 C3, S2 C3; Course(cid, title, dept) with C1 DBMS CS, C2 Optics PHY, C3 Networks CS.](assets/setup-chain.pdf)

:::look $\Pi_{sname}(Student\bowtie Enrol\bowtie\sigma_{dept=\text{“CS”}}(Course))$, inside out
$$\begin{aligned}&\sigma_{dept=\text{“CS”}}(Course)=\{C1,\,C3\} &&\text{keep CS courses}\\ &Enrol\bowtie\text{that}=(S1,C1),(S3,C3),(S2,C3) &&\text{match on }cid\\ &Student\bowtie\text{that}=Ira,\ Kim,\ Jay &&\text{match on }sid\\ &\Pi_{sname}=\{Ira,\ Jay,\ Kim\} &&\text{keep the names}\end{aligned}$$
:::

Jay takes Optics (PHY) and Networks (CS). The Networks enrolment is enough to put Jay in the result. So the expression means "the names of students who take **at least one** CS course". It does not mean "only CS courses", and it does not need two courses.

:::check
For these three tables, which names are in $\Pi_{sname}(Student\bowtie Enrol\bowtie\sigma_{dept=\text{“PHY”}}(Course))$?
(a) Jay  (b) Ira, Kim  (c) Ira, Jay, Kim  (d) no name
:::

:::ans Check
**(a)** Only C2 is a PHY course, and only Jay (S2) takes C2.
:::

:::check
In words, what does $\Pi_{title}(\sigma_{sname=\text{“Kim”}}(Student)\bowtie Enrol\bowtie Course)$ compute?
(a) the titles of all courses  (b) the titles of the courses that Kim takes  (c) the students who take Kim's courses  (d) Kim's name
:::

:::ans Check
**(b)** Kim's row joins with Kim's enrolments and then with those courses.
:::

:::check
$\Pi_{sname}(Student\bowtie Enrol\bowtie\sigma_{dept=\text{“CS”}\wedge title=\text{“DBMS”}}(Course))$ gives the names of students who take:
(a) a CS course or a DBMS course  (b) one course that is both a CS course and titled DBMS  (c) at least two courses  (d) every CS course
:::

:::ans Check
**(b)** Both conditions hold for the same course tuple.
:::

:::card Read a relational-algebra expression
1. **Inside first:** start at the innermost parentheses and work outwards.
2. **Select $\sigma_{P}$:** keep the rows that make $P$ true; $\wedge$ needs both conditions in the same row, $\vee$ needs one.
3. **Join $\bowtie$:** pair the rows that agree on every common attribute; a row with no partner drops out.
4. **Project $\Pi$:** keep the listed columns and remove duplicate rows; test a column before you project it away.
5. **Say it in words:** every condition in the chain holds for one combined row, so the result lists the things that meet all the conditions together.
:::

### Practice
:::prob Practice 1
A company database has these relations (keys underlined): $employee(\underline{person\text{-}name}, street, city)$, $works(\underline{person\text{-}name}, company\text{-}name, salary)$, $company(\underline{company\text{-}name}, city)$. Write a relational-algebra expression for each query.

**a)** Find the names of all employees who work for First Bank Corporation.

**b)** Find the names and cities of residence of all employees who work for First Bank Corporation.

**c)** Find the names, street addresses and cities of residence of all employees who work for First Bank Corporation and earn **more than** ₹10,000.
:::

:::prob Practice 2
The relations are $Book(bid, title, aid)$ with rows (B1, Godan, A1), (B2, Ignited Minds, A2), (B3, Kim, A3), (B4, Gaban, A1), and $Author(aid, aname, country)$ with rows (A1, Premchand, India), (A2, Kalam, India), (A3, Kipling, UK).

**a)** List the tuples of $\sigma_{country=\text{“India”}}(Author)$.

**b)** List the tuples of $Book\bowtie\sigma_{country=\text{“India”}}(Author)$.

**c)** What is $\Pi_{title}(Book\bowtie\sigma_{country=\text{“India”}}(Author))$?
:::

:::prob Practice 3
A clinic has $Patient(pid, pname, city)$, $Visit(pid, did, day)$ and $Doctor(did, dname, dept)$. Say in words what each expression computes.

**a)** $\Pi_{pname}(Patient\bowtie Visit\bowtie\sigma_{dept=\text{“ENT”}}(Doctor))$

**b)** $\Pi_{dname}(\sigma_{city=\text{“Kochi”}}(Patient)\bowtie Visit\bowtie Doctor)$

**c)** Why has $\sigma_{dept=\text{“ENT”}}(\Pi_{pname}(Patient\bowtie Visit\bowtie Doctor))$ no meaning?
:::

:::prob Practice 4
The relation $r(A,B)$ has **6** tuples, $s(B,C)$ has **4** tuples and $t(D,E)$ has **3** tuples.

**a)** How many tuples and attributes has $r\times t$?

**b)** What are the attributes of $r\bowtie s$? What is the largest possible number of tuples of $r\bowtie s$?

**c)** Why is $r\bowtie t$ the same as $r\times t$?
:::


### GATE answer key
:::solution 2025 Q.17 · C
$\sigma_{maker=\text{“ABC”}}Make$ keeps the ABC models; joining with *Car* on *model* and keeping $color=\text{“red”}$ gives the red cars made by ABC; joining with *Own* on *serial* and projecting *owner* gives the owners of a red car made by ABC.

Answer **(C)**.
:::


## Match the value and the slope at every seam {disc=Calculus & Optimization | q=GATE DA 2024 · Q.37}

:::exam GATE DA 2024 · Q.37 · paper p. 22

Let $f:\mathbb{R}\to\mathbb{R}$ be a function. Note: $\mathbb{R}$ denotes the set of real numbers.

$$f(x)=\begin{cases}-x, & \text{if } x<-2\\ ax^{2}+bx+c, & \text{if } x\in[-2,2]\\ x, & \text{if } x>2\end{cases}$$

Which **ONE** of the following choices gives the values of $a$, $b$, $c$ that make the function $f$ continuous and differentiable?

- (A) $a=\tfrac14,\ b=0,\ c=1$
- (B) $a=\tfrac12,\ b=0,\ c=0$
- (C) $a=0,\ b=0,\ c=0$
- (D) $a=1,\ b=1,\ c=-4$

:::

### Functions in pieces

A **function** $f$ gives exactly one value $f(x)$ for each number $x$ of its domain. The notation $f:\mathbb{R}\to\mathbb{R}$ says that $f$ takes any real number and gives a real number.

An **interval** is a stretch of the number line. A square bracket means the end point is included; a round bracket means it is left out:

![A ruler segment with a filled bead fixed on each end, next to a ruler segment with a hollow ring at each end.](assets/term-cues/interval.jpg){cue}

:::check
Which number is in $[1,4)$ but not in $(1,4)$?
(a) 1  (b) 2.5  (c) 4  (d) 0
:::

:::ans Check
**(a)** $[1,4)$ includes 1; $(1,4)$ leaves it out. Neither includes 4.
:::

The notation in one table:

| notation | meaning | example |
| --- | --- | --- |
| $[a,b]$ | $a\le x\le b$, both ends included (*closed*) | $[0,3]$ holds 0 and 3 |
| $(a,b)$ | $a<x<b$, both ends left out (*open*) | $(0,3)$ holds 2.9 but not 3 |
| $x\in[a,b]$ | "$x$ is a member of $[a,b]$" | $1\in[0,3]$ |

A **piecewise-defined function** uses different formulas on different parts of its domain. It is still one function: each $x$ gets one value, from the formula of the part that holds $x$. The points where one formula stops and the next starts are the **seams** (the *break points*).

![Three short paper strips of different shapes, a straight one, a curved one and a flat one, laid end to end along one line.](assets/term-cues/piecewise-function.jpg){cue}

:::check
A function uses one formula for $x<0$, another for $0\le x\le5$ and a third for $x>5$. How many seams has it?
(a) 1  (b) 2  (c) 3  (d) 5
:::

:::ans Check
**(b)** The formula changes at $x=0$ and at $x=5$.
:::

**How to read the graph.** A graph of a piecewise function uses two dot marks at a seam. ==A filled dot ● means the point belongs to that piece. A hollow dot ○ means the point is left out of that piece.== At each seam exactly one piece owns the point, so exactly one dot there is filled (unless the two pieces meet at the same point).

:::see Which formula gives the value at a seam?
$$g(x)=\begin{cases}x+1, & x<1\\ 3, & x\ge1\end{cases}$$

<->

![Graph of g: the line y = x + 1 for x < 1 ends in a hollow dot at (1, 2); the flat line y = 3 starts at a filled dot at (1, 3).](assets/setup-step-g.png)

<->

The seam is $x=1$. The sign $\ge$ puts $x=1$ in the second piece, so $g(1)=3$ (filled dot). The first piece only comes near $(1,2)$; it never reaches it (hollow dot).
:::

:::check
$h(x)=x^{2}$ for $x\le2$ and $h(x)=5-x$ for $x>2$. What is $h(2)$?
(a) 3  (b) 4  (c) 7  (d) $h(2)$ is not defined
:::

:::ans Check
**(b)** $x\le2$ puts 2 in the first piece: $2^{2}=4$.
:::

:::check
$k(x)=2x$ for $x<0$, $k(x)=x^{2}$ for $x\in[0,3]$, $k(x)=9$ for $x>3$. Which formula gives $k(3)$, and what is $k(3)$?
(a) $2x$, 6  (b) $x^{2}$, 9  (c) $9$, 9  (d) no formula
:::

:::ans Check
**(b)** $[0,3]$ includes 3, so $k(3)=3^{2}=9$.
:::

### One-sided limits and continuity

Suppose we walk along the graph towards $x=c$. We can come from the left (through values $x<c$) or from the right (through values $x>c$).

The **left-hand limit** $\lim_{x\to c^-}f(x)=M$ says: when $x$ comes close to $c$ ==from the left only== ($x<c$), $f(x)$ comes close to $M$. The small minus sign in $c^-$ means "from below $c$".

![A toy car drives along a track from the left towards a flag in the middle and stops just before the flag.](assets/term-cues/left-hand-limit.jpg){cue}

:::check
For $\lim_{x\to3^-}f(x)$, which values of $x$ do we use?
(a) 2.9, 2.99, 2.999  (b) 3.1, 3.01, 3.001  (c) only 3  (d) any values
:::

:::ans Check
**(a)** The minus sign means "from below 3".
:::

The **right-hand limit** $\lim_{x\to c^+}f(x)=L$ says the same for $x$ close to $c$ ==from the right only== ($x>c$).

![A toy car drives along a track from the right towards a flag in the middle and stops just before the flag.](assets/term-cues/right-hand-limit.jpg){cue}

:::check
For $\lim_{x\to3^+}f(x)$, which values of $x$ do we use?
(a) 2.9, 2.99, 2.999  (b) 3.1, 3.01, 3.001  (c) only 3  (d) any values
:::

:::ans Check
**(b)** The plus sign means "from above 3".
:::

!!Say which side you read.!! For a left-hand limit, use the formula that holds just to the left of $c$, not the one that owns the point $c$. For $g$ in the box above: $\lim_{x\to1^-}g(x)=1+1=2$ (first piece) and $\lim_{x\to1^+}g(x)=3$ (second piece), although $g(1)=3$.

The two-sided **limit** $\lim_{x\to c}f(x)=L$ exists exactly when both one-sided limits exist and are equal to $L$.

:::check
$p(x)=4-x$ for $x<2$ and $p(x)=x^{2}$ for $x\ge2$. What is $\lim_{x\to2^-}p(x)$?
(a) 2  (b) 4  (c) 6  (d) it does not exist
:::

:::ans Check
**(a)** Left of 2 the formula is $4-x$: $4-2=2$.
:::

:::check
For the same $p$, what is $\lim_{x\to2^+}p(x)$?
(a) 2  (b) 4  (c) 6  (d) it does not exist
:::

:::ans Check
**(b)** Right of 2 the formula is $x^{2}$: $4$.
:::

A function $f$ is **continuous at** $c$ if $\lim_{x\to c}f(x)=f(c)$. The graph then has no break at $c$: we can draw it through $c$ without lifting the pen. The test has three conditions:

1. $f(c)$ exists ($c$ is in the domain);
2. $\lim_{x\to c}f(x)$ exists (the left and right limits are equal);
3. $\lim_{x\to c}f(x)=f(c)$ (the limit equals the value).

At a seam, the three conditions become one short rule: ==left limit = right limit = value at the seam.==

![A paper strip and a second strip laid end to end so that their edges meet with no gap and no step between them.](assets/term-cues/continuous.jpg){cue}

:::check
At a seam $c$, which condition makes $f$ continuous at $c$?
(a) left limit = right limit = $f(c)$  (b) left limit = right limit, whatever $f(c)$ is  (c) $f(c)$ exists
:::

:::ans Check
**(a)** All three conditions of the test must hold.
:::

A **jump discontinuity** is a seam where both one-sided limits exist but are different. The graph steps up or down there. The function $g$ above has a jump at $x=1$ (from 2 to 3).

![Two flat paper strips at different heights; the right strip starts higher than the end of the left strip, leaving a step.](assets/term-cues/jump.jpg){cue}

:::check
$q(x)=x+2$ for $x<1$ and $q(x)=4x-1$ for $x\ge1$. Is $q$ continuous at $x=1$?
(a) yes: $3=3=3$  (b) no: the left limit is 3 and the right limit is 4  (c) no: $q(1)$ is not defined
:::

:::ans Check
**(a)** Left limit $1+2=3$; right limit and value $4-1=3$.
:::

:::check
$s(x)=x^{2}$ for $x<3$ and $s(x)=2x$ for $x\ge3$. What happens at $x=3$?
(a) $s$ is continuous  (b) a jump from 9 to 6  (c) a jump from 6 to 9  (d) $s(3)$ is not defined
:::

:::ans Check
**(b)** Left limit $3^{2}=9$, right limit and value $2\cdot3=6$: a step down.
:::

**Find a constant from continuity.** When a formula holds an unknown constant, the rule "left limit = right limit" gives an equation for it.

:::see For which k is u continuous?
$$u(x)=\begin{cases}kx, & x<2\\ x^{2}+1, & x\ge2\end{cases}$$

Left limit at 2: $k\cdot2=2k$. Right limit and value: $2^{2}+1=5$. Continuity needs $2k=5$, so $k=\tfrac52$.
:::

:::check
For which $m$ is $w(x)=mx-1$ for $x<3$, $w(x)=8$ for $x\ge3$ continuous at $x=3$?
(a) $m=2$  (b) $m=3$  (c) $m=\tfrac83$  (d) no value
:::

:::ans Check
**(b)** Left limit $3m-1$ must equal 8, so $m=3$.
:::

### Derivatives from the left and from the right

The **derivative** $f'(c)$ is the slope of the tangent line to the graph at $x=c$. It is the limit of the slopes of short chords from $(c,f(c))$ to a nearby point $(c+h,f(c+h))$:

$$f'(c)=\lim_{h\to0}\frac{f(c+h)-f(c)}{h}. \tag{1}$$

If this limit exists, $f$ is **differentiable** at $c$. The graph is smooth there: it has one tangent direction.

![A smooth paper curve with a straight thin stick touching it at one point, lying along the curve's direction at that point.](assets/term-cues/derivative.jpg){cue}

:::check
What does $f'(c)$ measure?
(a) the value of $f$ at $c$  (b) the slope of the tangent line at $c$  (c) the area under the graph  (d) the height of the graph
:::

:::ans Check
**(b)** It is the limit of the chord slopes at $c$.
:::

We need the derivatives of polynomials. The rules are $\frac{d}{dx}(x^{n})=nx^{n-1}$, the derivative of a constant is 0, and we differentiate a sum term by term with the constants kept as factors.

:::look The derivative of x² from equation (1)
$$\begin{aligned}\frac{(c+h)^{2}-c^{2}}{h}&=\frac{c^{2}+2ch+h^{2}-c^{2}}{h} &&\text{expand the square}\\ &=\frac{2ch+h^{2}}{h}=2c+h &&\text{cancel, divide by }h\\ \lim_{h\to0}(2c+h)&=2c &&\text{let }h\to0\end{aligned}$$
So $\frac{d}{dx}x^{2}=2x$. In the same way $\frac{d}{dx}(ax^{2}+bx+c)=2ax+b$.
:::

:::check
What is the derivative of $3x^{2}-5x+7$?
(a) $6x-5$  (b) $3x-5$  (c) $6x+7$  (d) $6x^{2}-5$
:::

:::ans Check
**(a)** $3\cdot2x-5+0=6x-5$.
:::

At a seam the chord can lean to the left or to the right, so we look at each side alone. The **right-hand derivative** at $c$ uses only $h>0$, and the **left-hand derivative** uses only $h<0$.

![A paper curve with a short thin stick touching it on its right side only, pointing along the right part of the curve.](assets/term-cues/right-hand-derivative.jpg){cue}
![A paper curve with a short thin stick touching it on its left side only, pointing along the left part of the curve.](assets/term-cues/left-hand-derivative.jpg){cue}

:::check
$v(x)=3x$ for $x\ge0$ and $v(x)=x$ for $x<0$. What are the right-hand and the left-hand derivatives of $v$ at 0?
(a) 3 and 1  (b) 1 and 3  (c) 3 and 3  (d) 0 and 0
:::

:::ans Check
**(a)** Right of 0 the slope of $3x$ is 3; left of 0 the slope of $x$ is 1. Both pieces give 0 at 0, so equation (2) gives these slopes.
:::

As formulas:

$$\begin{aligned}f'_{+}(c)&=\lim_{h\to0^+}\frac{f(c+h)-f(c)}{h},\\ f'_{-}(c)&=\lim_{h\to0^-}\frac{f(c+h)-f(c)}{h}.\end{aligned} \tag{2}$$


==$f$ is differentiable at an inner point $c$ exactly when both one-sided derivatives exist and are equal.== If they differ, the graph has a **corner** at $c$: two straight edges that meet at an angle, as $|x|$ does at 0 (slope $-1$ on the left, $+1$ on the right).

![Two straight paper strips meet at one point at a sharp angle, like a roof ridge seen from the side.](assets/term-cues/corner.jpg){cue}

:::check
$|x|$ has the left-hand derivative $-1$ and the right-hand derivative $+1$ at 0. Is $|x|$ differentiable at 0?
(a) yes, with derivative 0  (b) no, the graph has a corner  (c) no, $|x|$ is not continuous at 0
:::

:::ans Check
**(b)** The one-sided derivatives differ.
:::

![A toy car drives on a track that turns smoothly on one side and has a sharp corner on the other; at the corner the car points in two different directions.](assets/teach-car-corner.jpg)

Two facts connect the ideas:

- ==Differentiable at $c$ means continuous at $c$.== A jump can never have a derivative.
- !!The converse is false.!! $|x|$ is continuous at 0 but not differentiable there.

So "continuous and differentiable" at a seam needs the values to meet first and then the slopes to agree.

**Slopes of the pieces at a seam.** When the pieces are polynomials and the function is continuous at the seam, each one-sided derivative is just the derivative of that side's formula, evaluated at the seam.

:::look Why continuity must come first
$$\begin{aligned}f(x)&=p(x)\ \text{for }x\ge c,\ \ f(c)=p(c) &&\text{right piece owns }c\\ f'_{+}(c)&=\lim_{h\to0^+}\frac{p(c+h)-p(c)}{h}=p'(c) &&\text{equation (2)}\\ f(x)&=q(x)\ \text{for }x<c &&\text{left piece}\\ f'_{-}(c)&=\lim_{h\to0^-}\frac{q(c+h)-p(c)}{h} &&\text{value is still }p(c)\\ &=q'(c)\ \text{only if }q(c)=p(c) &&\text{else the top stays }\ne0\end{aligned}$$
If $q(c)\ne p(c)$, the top of the fraction tends to $q(c)-p(c)\ne0$ while $h\to0$, so the left-hand derivative does not exist.
:::

![Graph of v: v(x) = x squared for x < 1 and v(x) = 2x − 1 for x ≥ 1; both pieces pass through (1, 1) with the same tangent of slope 2.](assets/setup-smooth-v.pdf)

The picture shows $v(x)=x^{2}$ for $x<1$ and $v(x)=2x-1$ for $x\ge1$.

:::check
For $v$ in this picture, what are the left-hand and right-hand derivatives at $x=1$?
(a) 1 and 2  (b) 2 and 2  (c) 2 and 1  (d) 1 and 1
:::

:::ans Check
**(b)** Left: $2x$ at 1 is 2. Right: the slope of $2x-1$ is 2.
:::

:::check
For $v$ in this picture, is $v$ differentiable at $x=1$?
(a) yes  (b) no: corner  (c) no: jump
:::

:::ans Check
**(a)** The values meet ($1=1$) and the slopes agree ($2=2$).
:::

:::check
$r(x)=2x+1$ for $x<0$ and $r(x)=x^{2}+2x$ for $x\ge0$. Both pieces have slope 2 at $x=0$. Is $r$ differentiable at 0?
(a) yes, the slopes agree  (b) no: the values $1$ and $0$ differ, so $r$ jumps  (c) no: corner
:::

:::ans Check
**(b)** Equal slopes are not enough: $2(0)+1=1$ but $0^{2}+0=0$, so $r$ is not continuous at 0, and then it cannot be differentiable.
:::

### Fit the pieces: two conditions at every seam

Now we can choose unknown constants so that a piecewise function is continuous and differentiable everywhere. Inside each piece a polynomial is already smooth. Only the seams can go wrong, and each seam gives two equations.

![Three ways to join two paper strips: with a gap between them, with a sharp bend at the join, and so smoothly that the edge runs straight through the join.](assets/teach-joins.jpg)

:::card Make a piecewise function smooth
1. **List the seams.** Write down every point where the formula changes.
2. **Value rule at each seam:** left formula at $c$ = right formula at $c$ (continuity).
3. **Slope rule at each seam:** derivative of the left formula at $c$ = derivative of the right formula at $c$ (differentiability).
4. **Solve** the equations together. With two seams there are four equations; check that the answer satisfies every one.
:::

:::see One seam: y(x) = x² for x < 1, ax + b for x ≥ 1
| rule at $c=1$ | left side | right side | equation |
| --- | --- | --- | --- |
| value | $1^{2}=1$ | $a+b$ | $a+b=1$ |
| slope | $2x\to2$ | $a$ | $a=2$ |

So $a=2$ and $b=1-2=-1$. The line $y=2x-1$ is the tangent to $x^{2}$ at $x=1$, as in the picture of $v$ above.
:::

To solve several linear equations, use **elimination**: subtract one equation from another to remove an unknown, then put the result back.

:::look Eliminate one unknown
$$\begin{aligned}2p+q&=7 &&\text{equation (i)}\\ 2p-q&=1 &&\text{equation (ii)}\\ 2q&=6\Rightarrow q=3 &&\text{(i) minus (ii)}\\ 2p+3&=7\Rightarrow p=2 &&\text{put }q\text{ in (i)}\end{aligned}$$
:::

![Graph of z: z(x) = 3 for x < 0 and z(x) = mx squared + nx + 3 for x ≥ 0, joined at (0, 3).](assets/setup-seam-z.pdf)

The picture shows $z(x)=3$ for $x<0$ and $z(x)=mx^{2}+nx+3$ for $x\ge0$. It must be smooth at the seam $x=0$.

:::check
For $z$ in this picture, what does the value rule at $x=0$ give?
(a) $3=3$, true for every $m,n$  (b) $m+n=0$  (c) $n=3$  (d) $m=3$
:::

:::ans Check
**(a)** Both sides give 3 at $x=0$, so the value rule holds for every $m,n$.
:::

:::check
For $z$ in this picture, what does the slope rule at $x=0$ give?
(a) $m=0$  (b) $n=0$  (c) $2m+n=3$  (d) $n=3$
:::

:::ans Check
**(b)** Left slope 0; right slope $2m(0)+n=n$. So $n=0$.
:::

:::check
$t(x)=1-x$ for $x<1$ and $t(x)=a(x-1)^{2}+b(x-1)$ for $x\ge1$. Which value of $b$ makes $t$ continuous and differentiable at 1, whatever $a$ is?
(a) $b=-1$  (b) $b=1$  (c) $b=0$  (d) no value of $b$
:::

:::ans Check
**(a)** Value: $1-1=0$ and $0+0=0$, true for every $a,b$. Slope: left $-1$, right $2a(0)+b=b$, so $b=-1$.
:::

**Two seams.** A middle piece $ax^{2}+bx+c$ between two outer pieces meets two seams. That gives four equations for three unknowns. Usually the four equations agree; if they do not, no choice of constants works.

![Graph of the middle piece of e: e(x) = 2 for x < 0, a quadratic from 0 to 4, and e(x) = 2 for x > 4, with seams marked at x = 0 and x = 4.](assets/setup-two-seams.pdf)

The picture shows $e(x)=2$ for $x<0$, $e(x)=ax^{2}+bx+c$ for $x\in[0,4]$ and $e(x)=2$ for $x>4$.

:::check
For $e$ in this picture, what do the value and slope rules at $x=0$ give?
(a) $c=2$ and $b=0$  (b) $c=0$ and $b=2$  (c) $a=2$ and $c=0$  (d) $b=2$ and $a=0$
:::

:::ans Check
**(a)** Value: $c=2$. Slope: $0=2a(0)+b$, so $b=0$.
:::

:::check
For $e$ in this picture, with $b=0$ and $c=2$, what does the slope rule at $x=4$ give?
(a) $8a=0$, so $a=0$  (b) $8a=2$  (c) $16a=0$  (d) $a=2$
:::

:::ans Check
**(a)** Slope of $ax^{2}+2$ at 4 is $8a$; the right piece has slope 0. So $a=0$ and $e$ is the flat line 2.
:::

### Practice
:::prob Practice 1
For what values of $a$ and $b$ is the function below **continuous at every** $x$? $$f(x)=\begin{cases}-2, & x\le-1\\ ax-b, & -1<x<1\\ 3, & x\ge1\end{cases}$$

**a)** Write the value rule at $x=-1$ and at $x=1$.

**b)** Solve for $a$ and $b$.

**c)** Is $f$ also differentiable at $x=1$? Give the reason.
:::

:::prob Practice 2
Let $f(x)=2x-1$ for $x\ge0$ and $f(x)=x^{2}+2x+7$ for $x<0$.

**a)** Find the derivative of each piece at $x=0$.

**b)** Is $f$ differentiable at the origin? Give the reason.
:::

:::prob Practice 3
Let $g(x)=ax^{2}$ for $x\le1$ and $g(x)=bx+2$ for $x>1$.

**a)** Write the value rule and the slope rule at $x=1$.

**b)** Find $a$ and $b$.

**c)** Check your answer: find $g(1)$ and the slope of each piece at 1.
:::

:::prob Practice 4
Let $h(x)=2x$ for $x<0$, $h(x)=px^{2}+qx+r$ for $x\in[0,1]$, and $h(x)=4x-1$ for $x>1$.

**a)** Write the **four** equations from the two seams.

**b)** Find $p$, $q$ and $r$.

**c)** Show that your values satisfy all four equations.
:::


### GATE answer key
:::solution 2024 Q.37 · A ($a=\tfrac14$, $b=0$, $c=1$)
Values at $-2$ and $2$: $4a\mp2b+c=2$; slopes: $-4a+b=-1$ and $4a+b=1$.

Answer **(A)**.
:::


## Halve what is left, count one comparison {disc=Programming, Data Structures & Algorithms | q=GATE DA 2024 · Q.40}

:::exam GATE DA 2024 · Q.40 · paper p. 25

Let $F(n)$ denote the maximum number of comparisons made while searching for an entry in a sorted array of size $n$ using binary search.

Which **ONE** of the following options is **TRUE**?

- (A) $F(n)=F(\lfloor n/2\rfloor)+1$
- (B) $F(n)=F(\lfloor n/2\rfloor)+F(\lceil n/2\rceil)$
- (C) $F(n)=F(\lfloor n/2\rfloor)$
- (D) $F(n)=F(n-1)+1$

:::

### Searching a sorted array

An **array** is a row of $n$ storage cells, one value in each cell. Each cell has an **index**, its position number. In Python the indices are $0,1,\dots,n-1$, and `data[j]` is the value at index $j$.

![A row of identical numbered drawers in one cabinet, with one drawer pulled open to show a single ball inside.](assets/term-cues/array.jpg){cue}

:::check
`data = [4, 9, 15, 21, 30]`. What is `data[2]`?
(a) 9  (b) 15  (c) 21  (d) 2
:::

:::ans Check
**(b)** Index 2 is the third cell: 15.
:::

An array is **sorted** if its values never go down from left to right: $data[0]\le data[1]\le\dots\le data[n-1]$.

![A row of paper rods standing side by side, each rod at least as tall as the rod on its left.](assets/term-cues/sorted.jpg){cue}

:::check
Which array is sorted?
(a) `[3, 8, 8, 12, 20]`  (b) `[3, 8, 5, 12, 20]`  (c) `[20, 12, 8, 3]`  (d) `[8, 3]`
:::

:::ans Check
**(a)** The values never go down; equal neighbours are allowed.
:::

The searching problem: given a **target** value, find whether it is in the array. A **comparison** here is one test of the target against one entry of the array. ==One comparison decides at once whether the target is equal to, less than or greater than that entry.== We count comparisons because the search spends its time on them.

![A hand holds one ball up beside one open drawer, and a balance scale between them tips to one side.](assets/term-cues/comparison.jpg){cue}

:::check
One comparison of the target 20 with the entry 35 of a sorted array tells us:
(a) $20<35$, so the target can only be left of 35  (b) the target is found  (c) nothing
:::

:::ans Check
**(a)** One comparison decides less, equal or greater at once.
:::

**Sequential search** (or *linear search*) compares the target with the entries one by one from the left, until it finds the target or reaches the end.

![A torch beam moves along a row of drawers one drawer at a time from left to right.](assets/term-cues/sequential-search.jpg){cue}

:::check
Sequential search looks for 2 in `[5, 9, 2, 7]`. How many comparisons does it make?
(a) 1  (b) 2  (c) 3  (d) 4
:::

:::ans Check
**(c)** It compares 5, 9 and then 2, and stops.
:::

The **worst case** of a method is the input of a given size that makes it do the most work. "The maximum number of comparisons" means the comparisons in the worst case. For sequential search on $n$ entries, the worst case is a target that is not in the array (or is the last entry): all $n$ entries are compared.

![Of three paths up a hill, the longest and steepest one is lit up, and the two shorter paths are faded.](assets/term-cues/worst-case.jpg){cue}

:::check
Sequential search runs on an array of 50 entries. What is the largest number of comparisons it can make?
(a) 1  (b) 6  (c) 25  (d) 50
:::

:::ans Check
**(d)** In the worst case every one of the 50 entries is compared.
:::

Halving a count often gives a fraction, and an index must be a whole number. The **floor** $\lfloor x\rfloor$ is the largest whole number $\le x$: round down. The **ceiling** $\lceil x\rceil$ is the smallest whole number $\ge x$: round up. For example, $\lfloor 3.5\rfloor=3$, $\lceil 3.5\rceil=4$, and $\lfloor 4\rfloor=\lceil 4\rceil=4$. In Python, `a // 2` gives $\lfloor a/2\rfloor$ for $a\ge0$.

![A ball rests on a staircase landing just below it; a second ball rests on the landing just above.](assets/term-cues/floor.jpg){cue}
![A ball on a staircase pushed up to the next landing above it.](assets/term-cues/ceiling.jpg){cue}

:::check
What are $\lfloor 13/2\rfloor$ and $\lceil 13/2\rceil$?
(a) 6 and 7  (b) 7 and 6  (c) 6 and 6  (d) 6.5 and 6.5
:::

:::ans Check
**(a)** $13/2=6.5$: round down to 6, round up to 7.
:::

:::check
For which whole numbers $m$ is $\lfloor m/2\rfloor=\lceil m/2\rceil$?
(a) odd $m$  (b) even $m$  (c) every $m$  (d) no $m$
:::

:::ans Check
**(b)** For even $m$, $m/2$ is already whole.
:::

### Binary search

In a sorted array, one comparison with an entry tells us on which side of it the target must lie. **Binary search** uses this. It keeps two indices, *low* and *high*. The entries with an index from *low* to *high* are the **candidates**: the entries that might still equal the target. At the start, $low=0$ and $high=n-1$, so all $n$ entries are candidates.

![A row of drawers with two bookends; only the drawers between the bookends are lit, and the drawers outside them are dark.](assets/term-cues/candidates.jpg){cue}
![A row of drawers with a pointer at the middle drawer; the half of the row on one side of the pointer is folded away.](assets/term-cues/binary-search.jpg){cue}

:::check
A binary search has $low=3$ and $high=9$. How many candidates are there?
(a) 6  (b) 7  (c) 9  (d) 12
:::

:::ans Check
**(b)** $high-low+1=9-3+1=7$.
:::

![A thick dictionary is opened at the middle page; a finger points to that page and the half of the book that cannot hold the word is closed.](assets/teach-dictionary.jpg)

Each step compares the target with the **middle candidate** `data[mid]`, where $mid=\lfloor(low+high)/2\rfloor$. There are three cases:

1. target $=$ `data[mid]`: found; stop.
2. target $<$ `data[mid]`: the target can only be to the left, so search $low$ to $mid-1$.
3. target $>$ `data[mid]`: the target can only be to the right, so search $mid+1$ to $high$.

If $low>high$, there are no candidates left, and the target is not in the array.


```python
def bsearch(data, t, low, high):
    """True if t is in data[low] .. data[high]."""
    if low > high:
        return False          # no candidates left
    mid = (low + high) // 2
    if t == data[mid]:        # found a match
        return True
    elif t < data[mid]:       # go to the left part
        return bsearch(data, t, low, mid - 1)
    else:                     # go to the right part
        return bsearch(data, t, mid + 1, high)
```

In the code, `t` is the target and `//` divides and rounds down.

![The sorted array 3, 8, 11, 17, 24, 31, 40, 52, 66 at the indices 0 to 8.](assets/setup-array9.pdf)

The picture shows a sorted array of 9 entries. The first call is `bsearch(data, t, 0, 8)`.

:::check
For this array, which entry does the first comparison use?
(a) `data[4]` $=24$  (b) `data[0]` $=3$  (c) `data[8]` $=66$  (d) `data[5]` $=31$
:::

:::ans Check
**(a)** $mid=\lfloor(0+8)/2\rfloor=4$, and `data[4]` is 24.
:::

:::check
For this array and the target 40, which index does the second comparison use?
(a) 5  (b) 6  (c) 7  (d) 2
:::

:::ans Check
**(b)** $40>24$, so $low=5$; $mid=\lfloor(5+8)/2\rfloor=6$ (and `data[6]` is 40).
:::

:::check
For this array and the target 10, which is not in the array, how many comparisons does binary search make?
(a) 2  (b) 3  (c) 4  (d) 9
:::

:::ans Check
**(b)** mid 4 (24): go left, high 3; mid 1 (8): go right, low 2; mid 2 (11): go left, high 1. Now $low>high$: 3 comparisons.
:::

**How many candidates are left?** Let $m=high-low+1$ be the number of candidates. After one comparison that does not find the target, the search keeps one side of *mid*.

:::look The larger side has at most $\lfloor m/2\rfloor$ candidates
$$\begin{aligned}\text{left side: }&mid-low=\lfloor(m-1)/2\rfloor &&low\text{ to }mid-1\\ \text{right side: }&high-mid=\lceil(m-1)/2\rceil &&mid+1\text{ to }high\\ &\lceil(m-1)/2\rceil=\lfloor m/2\rfloor &&\text{check }m=7,8\\ m=8:\ &\text{sides }3\text{ and }4=\lfloor8/2\rfloor &&\text{indices }0..7,\ mid=3\\ m=7:\ &\text{sides }3\text{ and }3=\lfloor7/2\rfloor &&\text{indices }0..6,\ mid=3\end{aligned}$$
:::

![Eight cells with mid at index 3: three cells on the left side and four on the right side; seven cells with mid at index 3: three cells on each side.](assets/look-sides.pdf)

So ==each comparison that fails leaves at most $\lfloor m/2\rfloor$ candidates==, and the worst case is the side with $\lfloor m/2\rfloor$.

:::check
A binary search has 20 candidates and the comparison fails. What is the largest number of candidates left?
(a) 9  (b) 10  (c) 11  (d) 19
:::

:::ans Check
**(b)** $\lfloor20/2\rfloor=10$ (the two sides have 9 and 10).
:::

:::check
A binary search has 13 candidates and the comparison fails. What is the largest number of candidates left?
(a) 5  (b) 6  (c) 7  (d) 12
:::

:::ans Check
**(b)** $\lfloor13/2\rfloor=6$ (the sides have 6 and 6).
:::

### Recurrences

A **recurrence** is an equation that gives a quantity for size $m$ in terms of the same quantity for smaller sizes. A recurrence needs a **base case**: a value for a small size that it gives directly, so that the chain of smaller sizes stops.

![A stack of nesting dolls opened in a row from largest to smallest, ending at one small solid doll that does not open.](assets/term-cues/recurrence.jpg){cue}

:::check
Which line is a base case?
(a) $T(m)=T(m-1)+1$  (b) $T(1)=1$  (c) $T(m)=2T(m/2)$  (d) $T(m)=T(m-2)+3$
:::

:::ans Check
**(b)** It gives a value directly, with no smaller $T$ on the right.
:::

:::see Sequential search as a recurrence
Let $S(m)$ be the worst-case comparisons of sequential search on $m$ entries. One comparison checks the first entry; in the worst case the search goes on with the other $m-1$ entries.

$$S(m)=S(m-1)+1,\qquad S(0)=0.$$

Unroll it: $S(3)=S(2)+1=S(1)+2=S(0)+3=3$. In general $S(m)=m$.
:::

:::check
$T(m)=T(m-1)+2$ and $T(1)=2$. What is $T(4)$?
(a) 4  (b) 6  (c) 8  (d) 16
:::

:::ans Check
**(c)** $T(2)=4$, $T(3)=6$, $T(4)=8$.
:::

Binary search is a **divide-and-conquer** method. It *divides* the problem into smaller problems of the same kind, *conquers* them by calling itself, and *combines* their answers. Binary search keeps only one of the two halves, so it has only one smaller problem to conquer.

![A paper strip is cut into two halves; one half is set aside and the other half is cut again into two halves.](assets/term-cues/divide-and-conquer.jpg){cue}

:::check
What are the three steps of divide and conquer?
(a) divide, conquer, combine  (b) sort, search, print  (c) guess, check, repeat
:::

:::ans Check
**(a)** Divide into smaller problems, solve them, combine the answers.
:::

To write a recurrence for an algorithm, count ==the work in this call (the "+ something") and add one term for each smaller call that it makes==. A term with no "+ something" counts nothing in the current call.

:::look Worst-case comparisons of binary search on m candidates
$$\begin{aligned}&\text{this call: one comparison with }data[mid] &&+1\\ &\text{worst case: it fails} &&\text{target not at }mid\\ &\text{one smaller call on the larger side} &&\le\lfloor m/2\rfloor\text{ candidates}\\ &C(m)=C(\lfloor m/2\rfloor)+1,\quad C(0)=0 &&\text{the recurrence}\end{aligned}$$
:::

Here $C(0)=0$ because with no candidates the search stops without a comparison.

![A row of sixteen cards: the right half is turned face down, then half of the remaining cards, then half again, until one card stays face up.](assets/teach-halves.jpg)

The next checks use other algorithms. Match each algorithm with the recurrence that counts its work.

:::check
`largest(a)` splits the array into two halves, finds the largest entry of **each** half by calling itself, then compares the two answers once. Let $M(m)$ count its comparisons. Which recurrence fits?
(a) $M(m)=M(\lceil m/2\rceil)+M(\lfloor m/2\rfloor)+1$  (b) $M(m)=M(\lfloor m/2\rfloor)+1$  (c) $M(m)=M(m-1)$  (d) $M(m)=2M(m)+1$
:::

:::ans Check
**(a)** One comparison in this call, plus one smaller call on **each** half.
:::

:::check
A procedure compares the target with the last entry, then calls itself on the first $m-1$ entries. Let $L(m)$ count its comparisons in the worst case. Which recurrence fits?
(a) $L(m)=L(\lfloor m/2\rfloor)+1$  (b) $L(m)=L(m-1)+1$  (c) $L(m)=2L(m-1)$  (d) $L(m)=L(m-1)$
:::

:::ans Check
**(b)** One comparison, then one call on $m-1$ entries.
:::

:::check
A recurrence is $G(m)=G(\lfloor m/2\rfloor)$ with $G(1)=0$. What is $G(m)$ for every $m\ge1$?
(a) $m$  (b) $\lfloor m/2\rfloor$  (c) 0  (d) 1
:::

:::ans Check
**(c)** Nothing is added at any step, so the value stays $G(1)=0$.
:::

### Solve the recurrence: count the comparisons

To solve $C(m)=C(\lfloor m/2\rfloor)+1$, unroll it: each line halves the size and adds one comparison, until the size is 0.

:::look Unroll C(m) for m = 16
$$\begin{aligned}C(16)&=C(8)+1 &&\text{one comparison}\\ &=C(4)+2 &&\text{size halves}\\ &=C(2)+3=C(1)+4 &&\text{keep halving}\\ &=C(0)+5=5 &&\text{base case }C(0)=0\end{aligned}$$
:::

![A chain of boxes holding 16, 8, 4, 2, 1 and 0 candidates, with one comparison counted on each arrow between them: five arrows in all.](assets/look-halving-chain.pdf)

The number of halvings from $m$ down to 1 is the **base-2 logarithm** of $m$, written $\lg m$: the power to which we raise 2 to get $m$. So $\lg 16=4$ because $2^{4}=16$, and $\lg 1024=10$. For an $m$ that is not a power of 2, the halvings (rounded down) reach 1 after $\lfloor\lg m\rfloor$ steps. One more comparison takes the size from 1 to 0:

$$C(m)=\lfloor\lg m\rfloor+1\quad\text{for }m\ge1. \tag{1}$$

![A staircase where each step down is half as tall as the step above it, ending at the floor.](assets/term-cues/logarithm.jpg){cue}

:::check
$2^{5}=32$. What is $\lg 32$?
(a) 5  (b) 16  (c) 32  (d) 2
:::

:::ans Check
**(a)** $\lg 32$ is the power of 2 that gives 32.
:::

| $m$ | 1 | 2 | 3 | 4 | 5–7 | 8 | 9–15 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $C(m)$ | 1 | 2 | 2 | 3 | 3 | 4 | 4 | 5 |

The count grows by one only when $m$ doubles. That is why binary search is fast: for $m=1{,}000{,}000$ it needs at most 20 comparisons, where sequential search may need 1,000,000.

:::check
Use $C(m)=C(\lfloor m/2\rfloor)+1$, $C(0)=0$. What is $C(12)$?
(a) 3  (b) 4  (c) 5  (d) 12
:::

:::ans Check
**(b)** $C(12)=C(6)+1=C(3)+2=C(1)+3=C(0)+4=4$; also $\lfloor\lg12\rfloor+1=3+1$.
:::

:::check
What is $\lg 64$?
(a) 6  (b) 8  (c) 32  (d) 64
:::

:::ans Check
**(a)** $2^{6}=64$.
:::

:::check
A sorted array grows from 500 to 1000 entries. How many more comparisons does binary search need in the worst case?
(a) 0  (b) 1  (c) 2  (d) 500
:::

:::ans Check
**(b)** $\lfloor\lg500\rfloor+1=9$ and $\lfloor\lg1000\rfloor+1=10$.
:::

:::card Count the work of a recursive search
1. **Name the count:** $C(m)$ = worst-case comparisons on $m$ candidates.
2. **This call:** add the comparisons made before the recursive call (+1 for binary search).
3. **Smaller calls:** add one $C(\cdot)$ term for each call made, with its size ($\lfloor m/2\rfloor$ for the larger half; $m-1$ if one entry is removed).
4. **Base case:** give the count for the smallest size ($C(0)=0$).
5. **Unroll:** halving sizes give $\lfloor\lg m\rfloor+1$; sizes that drop by one give $m$.
:::

### Practice
:::prob Practice 1
A sorted array $A[1..n]$ and a target $v$ are given.

**a)** Write **iterative** pseudocode for binary search (a loop, no recursive call).

**b)** Explain why the loop runs at most $\lfloor\lg n\rfloor+1$ times.
:::

:::prob Practice 2
The sorted array is `[2, 5, 7, 12, 18, 23, 29, 34, 41, 47, 56]` (indices 0 to 10).

**a)** Trace binary search for the target **23**. List *low*, *high* and *mid* at each step.

**b)** Trace it for the target **45**. How many comparisons are made?

**c)** Compare your answer to b) with $\lfloor\lg 11\rfloor+1$.
:::

:::prob Practice 3
Write a recurrence with a base case for each count.

**a)** $S(m)$: the worst-case comparisons of sequential search on $m$ entries. Solve it.

**b)** $M(m)$: the comparisons of `largest(a)`, which finds the largest entry of each half by calling itself and then compares the two answers once ($M(1)=0$). Find $M(2)$, $M(4)$ and $M(8)$.

**c)** Which of the two counts grows faster when $m$ doubles?
:::

:::prob Practice 4
Let $C(m)=C(\lfloor m/2\rfloor)+1$ with $C(0)=0$.

**a)** Make a table of $C(m)$ for $m=1,2,\dots,10$.

**b)** Find the smallest $m$ with $C(m)=6$.

**c)** A sorted list of names grows from 1000 to 4000 entries. How many more comparisons does binary search need in the worst case?
:::


### GATE answer key
:::solution 2024 Q.40 · A
$F(n)=F(\lfloor n/2\rfloor)+1$: one comparison, then at most $\lfloor n/2\rfloor$ candidates.

Answer **(A)**.
:::

