# Information gain from a split

## Previous-year question

Details of ten international cricket games between two teams “Green” and “Blue” are given in Table C. This table consists of matches played on different pitches, across formats along with their winners. The attribute Pitch can take one of two values: spin-friendly (represented as $S$) or pace-friendly (represented as $F$). The attribute Format can take one of two values: one-day match (represented as $O$) or test match (represented as $T$).

A cricket organization would like to use the information given in Table C to develop a decision-tree model to predict outcomes of future games between these two teams.

To develop such a model, the computed InformationGain(C, Pitch) with respect to the Target is ______ (rounded off to two decimal places).

**Table C**

| Match Number | Pitch | Format | Winner (Target) |
| ---: | :---: | :---: | :--- |
| 1 | $S$ | $T$ | Green |
| 2 | $S$ | $T$ | Blue |
| 3 | $F$ | $O$ | Blue |
| 4 | $S$ | $O$ | Blue |
| 5 | $F$ | $T$ | Green |
| 6 | $F$ | $O$ | Blue |
| 7 | $S$ | $O$ | Green |
| 8 | $F$ | $T$ | Blue |
| 9 | $F$ | $O$ | Blue |
| 10 | $S$ | $O$ | Green |

## Reading

### Frequencies, probabilities, and bits

The **target** $Y$ is the label we want to predict. An **attribute** $X$ is a recorded feature of each observation. When we select a row uniformly from a table, the observed probability $p(y)$ of target value $y$ is the count of rows carrying that label divided by the total. The **conditional probability** $p(y\mid x)$ is the proportion carrying label $y$ among just the rows where the attribute equals $x$. Recalculate the denominator inside each group.

The base-2 logarithm $\log_2 a$ is the exponent to which 2 must be raised to give $a$. For example, $\log_2(1/4)=-2$. An outcome with probability $p$ contributes $-\log_2 p$ bits of information when it occurs. Less probable outcomes give more information.

### Entropy measures uncertainty

**Entropy** averages the information over all possible target labels:

$$
H(Y)=-\sum_y p(y)\log_2 p(y).
$$

Each label contributes its probability multiplied by its information. A zero-frequency label contributes zero, using the limit convention $0\log_2 0=0$. A group in which every row carries one label has entropy zero. Two equally frequent labels have entropy one bit.

**Worked example.** For three observations with label A and one with label B, the entropy is

$$
-\tfrac34\log_2(\tfrac34)-\tfrac14\log_2(\tfrac14)\approx0.811\text{ bits}.
$$

### Weight the groups after a split

A **decision tree** predicts a label by asking an attribute question at each internal node and following the matching branch toward a prediction. When comparing candidate splits, compute how much uncertainty about the target each split removes. First compute entropy for the complete set. Then compute the target entropy in each nonempty attribute group. The weight $p(x)$ of group $x$ is its row count divided by the original row count. The resulting **conditional entropy** and **information gain** are

$$
H(Y\mid X)=\sum_x p(x)H(Y\mid X=x),
$$

$$
\mathrm{Gain}(Y;X)=H(Y)-H(Y\mid X).
$$

**Worked example.** The diagram represents eight rows, four labelled circle and four labelled square. Group A has three circles and one square. Group B has one circle and three squares. The full entropy is one bit. Each group has four rows, so its weight is $4/8$. Both groups have entropy about $0.811$ bits. The weighted entropy is about $0.811$ bits, giving a gain of about $0.189$ bits.

![Group A has three circles and one square. Group B has one circle and three squares.](assets/entropy-split.jpg)

## Practice

- Compute the entropy of groups with target counts $(5,5)$, $(9,1)$ and $(10,0)$. Order the groups by entropy.
- Suppose the only possible $(X,Y)$ pairs are $(0,0)$, $(0,1)$ and $(1,1)$ and each has probability $1/3$. Find $H(Y)$, $H(Y\mid X)$ and their difference.
- A table has 12 rows with six labels of each kind. One split produces groups with label counts $(3,0)$ and $(3,6)$. Another produces $(3,3)$ and $(3,3)$. Compare their information gains.
- If each nonempty group is pure, meaning that it has just one target label, what is the information gain in terms of the original target entropy?
