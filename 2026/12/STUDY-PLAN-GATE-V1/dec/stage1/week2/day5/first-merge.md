# Which points meet first?

## Previous-year question

Let four points in three-dimensional space be:

$$\begin{aligned}P1&:[2,3,-1],\\P2&:[3,1,1],\\P3&:[5,-2,3]\ \text{and}\\P4&:[3,3,3].\end{aligned}$$

Hierarchical Agglomerative Clustering is used to cluster the above points. If Manhattan Distance is used as the distance metric during clustering, which of the following options indicates the two points that will be merged first?

- (A) $P1,P2$
- (B) $P2,P3$
- (C) $P3,P4$
- (D) $P2,P4$

## Reading

### Build groups from the bottom

A **cluster** is a group of objects that are alike under a chosen measure. Think of delivery addresses on a map. Dots on the same street may lie close together, with a wide gap to the next group. Clustering finds groups from the data without a supplied group label for each address.

![Two tight clouds have a clear gap between their outlines.](assets/clusters.png)

> [check 1] Each outline on the map represents a group. How many clusters do the two outlined clouds represent together?

A **singleton** is a group containing exactly one object. Start with a separate group for each observation. Even if two observations have identical coordinates, they still start as separate objects. Their distance will be zero.

![Each of four objects has its own separate ring.](assets/singletons.png)

> [check 2] Four records describe three different locations because two records coincide. How many singleton clusters are there initially?

**Agglomerative clustering** builds larger groups by joining the two closest current groups at each step. The groups nest inside later groups, creating a hierarchy. At the first step every group contains one point. So ==compare distances between individual points==. Replacing two groups with one reduces the count by one.

![A single loop joins two nearby points while the other points remain separate.](assets/merge.png)

> [check 3] Seven objects start in seven separate groups. How many groups remain after one pair merges?

### Count blocks along each axis

A **coordinate** gives a position on one axis. In $(1,2)$ the first coordinate tells how far to go right from zero and the second tells how far to go up. Negative values lie in the opposite direction. A third coordinate adds a third direction. Match coordinates by position before subtracting.

![A grid marks A at (1,2) and B at (3,5).](assets/axes.png)

> [check 4] Starting at $(1,2)$, move to $(3,5)$. How many units do you move in the second direction?

The **absolute difference** between two numbers is the length of the gap between them. The bars in $|a-b|$ discard the sign of $a-b$. For instance, $|2-5|=|-3|=3$. Subtract a negative number by adding its positive opposite. A gap across zero includes the lengths on both sides.

![The interval from minus 3 to 2 crosses zero.](assets/gap.png)

> [check 5] One coordinate moves from $-3$ to $2$. What is its absolute change?

**Manhattan distance** adds the absolute changes. Picture streets that permit movement along only one axis at a time. Every route must cover each coordinate gap. Moving directly along each axis in turn covers each gap exactly once. This explains why the shortest such route has the sum of those lengths.

![The orange route takes horizontal streets, then vertical streets.](assets/streets.png)

> [check 6] A route goes three blocks east and two blocks north, with no detours. What is its Manhattan length in blocks?

> [look] From two streets to three directions
> Write $a_k$ and $b_k$ for coordinate $k$ of points $A$ and $B$. Let $g_k$ be its gap and $d$ the distance. Use the same scale on each axis.
> $$\begin{aligned}g_k&=|a_k-b_k|&&\text{measure one gap}\\d_2&=g_1+g_2&&\text{cover both directions}\\d_3&=d_2+g_3&&\text{add the third direction}\\&=|a_1-b_1|+|a_2-b_2|\\&\quad+|a_3-b_3|&&\text{substitute the three gaps}\end{aligned}$$
> Continue the sum for any number of coordinates. !!Take each absolute value before adding.!! Otherwise changes in opposite directions can cancel.

#### Check answers · Build groups from the bottom

1. $2$. Count one cluster per outline.
2. $4$. The method starts with one group per record, including both records at the same location.
3. $6$. Removing two groups and putting one back gives $7-2+1$.

### Compare every pair once

A distance metric measures separation. It gives zero exactly for identical points, is symmetric and nonnegative, and never makes a detour shorter than the direct distance. Manhattan distance has these properties because each individual gap does.

A **distance matrix** is a square table with the same objects in its rows and columns. Each entry gives the distance between its row and column objects. A point is zero units from itself. Reversing a pair leaves its absolute gaps unchanged, so the two halves of the table mirror each other.

![A three-point table highlights AB, AC and BC above the diagonal.](assets/matrix.png)

> [check 7] In a distance table for $A,B,C$, how many different pairs of distinct points lie above the diagonal?

> [look] How many comparisons?
> Let $n$ count the points and $N$ count distinct pairs. List all ordered pairs first.
> $$\begin{aligned}2N&=n(n-1)&&\text{choose two different points}\\N&=\frac{n(n-1)}{2}&&\text{remove the reversed copies}\\N\big|_{n=4}&=\frac{4\cdot3}{2}=6&&\text{count four points}\end{aligned}$$

The **minimum distance** is the smallest distance between two distinct objects. Keep the pair name beside the smallest value seen so far. Replace both when a smaller value appears. Ignore the diagonal of the table, even if it contains smaller numbers. A zero between distinct records is valid.

![Three distances are plotted on the same scale for AB, AC and BC.](assets/minimum.png)

> [check 8] For three singleton groups, $d(A,B)=6$, $d(A,C)=4$ and $d(B,C)=3$. Which pair merges first?

A **tie** occurs when several pairs share the smallest distance. Keep all such pairs unless a rule specifies how to choose one. Later steps require a rule for measuring distance between groups. For example, single linkage takes the closest pair across the two groups. At the first step each pair of groups has only one possible pair of points.

![On a line, A, B and C are at 0, 2 and 4.](assets/tie.png)

> [check 9] Points on a line are at 0, 2 and 4. How many distinct pairs attain the smallest Manhattan distance?

#### Check answers · Count blocks along each axis

4. $3$. The second coordinate increases from 2 to 5.
5. $5$. The gap covers three units to zero and two more to 2.
6. $5$. The two legs contribute $3+2$ blocks.

## Practice

1. ==Measure four gaps.== Use $A=(22,1,42,10)$ and $B=(20,0,36,8)$.  
   a) List the four absolute differences in order.  
   b) Find the Manhattan distance.
2. ==Rank by distance.== From $Q=(1.4,1.6)$, compare $A=(1.5,1.7)$, $B=(2,1.9)$, $C=(1.6,1.8)$, $D=(1.2,1.5)$ and $E=(1.5,1.0)$.  
   a) Find the Manhattan distance from $Q$ to each point.  
   b) Order the points from nearest to farthest.
3. ==Find the first merge.== Start with singletons $A=(-2,1,4)$, $B=(0,1,3)$, $C=(3,0,2)$ and $D=(3,-1,2)$. Use Manhattan distance.  
   a) Tabulate the six distinct pair distances.  
   b) Name the first pair and the number of groups left.
4. ==Resolve a tie.== Start with singletons $A=(0,0)$, $B=(1,1)$, $C=(3,1)$ and $D=(8,1)$. Use Manhattan distance. Write each pair in alphabetical order.  
   a) List all pairs eligible for the first merge.  
   b) Choose the alphabetically earliest eligible pair. Under single linkage, what is the distance from this new group to $D$?

#### Check answers · Compare every pair once

7. $3$. The cells are $AB$, $AC$ and $BC$.
8. $BC$. Its distance of 3 is below both 4 and 6.
9. $2$. Each adjacent pair is two units apart. The outer pair is four units apart.