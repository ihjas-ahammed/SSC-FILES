# 5.2 Permutations and Cofactors

A **determinant** is a single number calculated from a square matrix. A **pivot** is the first nonzero entry in a row during row elimination. A computer finds the determinant from the pivots. This section explains two other methods to find a determinant. A **permutation** is a reordering of a set of numbers or rows. The first method is a "big formula" that uses all $n!$ permutations. A **cofactor** is a signed determinant of a smaller matrix. The second method is a "cofactor formula" that uses determinants of size $n - 1$.

The best example is this 4 by 4 matrix:

$$A = \begin{bmatrix} 2 & -1 & 0 & 0 \\ -1 & 2 & -1 & 0 \\ 0 & -1 & 2 & -1 \\ 0 & 0 & -1 & 2 \end{bmatrix} \quad \text{has} \quad \det A = 5.$$

We can find this determinant in three ways: pivots, the big formula, and cofactors.

1. The product of the pivots is $2 \cdot \frac{3}{2} \cdot \frac{4}{3} \cdot \frac{5}{4}$. Cancellation produces $5$.
2. The "big formula" in equation (8) has $4! = 24$ terms. Only five terms are nonzero:

   $$\det A = 16 - 4 - 4 - 4 + 1 = 5.$$

   The $16$ comes from $2 \cdot 2 \cdot 2 \cdot 2$ on the main diagonal of $A$. The main diagonal runs from the top left entry to the bottom right entry. Where do $-4$ and $+1$ come from? When you find those five terms, you understand formula (8).
3. The numbers $2, -1, 0, 0$ in the first row multiply their cofactors $4, 3, 2, 1$ from the other rows. That gives $2 \cdot 4 - 1 \cdot 3 = 5$. Those cofactors are 3 by 3 determinants. Cofactors use the rows and columns that the entry in the first row does not use. Every term in a determinant uses each row and column once.

---

## The Pivot Formula

**Elimination** is the process of subtracting multiples of rows from other rows to create zeros. An **upper triangular matrix** $U$ is a square matrix with all zeros below its main diagonal. A **lower triangular matrix** $L$ is a square matrix with all zeros above its main diagonal. Elimination leaves the pivots $d_1, \dots, d_n$ on the diagonal of $U$. If you do not exchange rows, multiply those pivots to find the determinant:

$$\det A = (\det L)(\det U) = (1)(d_1 d_2 \cdots d_n). \tag{1}$$

This formula for $\det A$ appeared in Section 5.1, with the possibility of row exchanges. An **identity matrix** $I$ has ones on the main diagonal and zeros elsewhere. A **permutation matrix** $P$ is an identity matrix with its rows reordered. The permutation matrix in $PA = LU$ has determinant $-1$ or $+1$. This factor $\det P = \pm 1$ enters the determinant of $A$:

$$(\det P)(\det A) = (\det L)(\det U) \quad \text{gives} \quad \det A = \pm(d_1 d_2 \cdots d_n). \tag{2}$$

A **singular matrix** is a square matrix with no inverse. When $A$ has fewer than $n$ pivots, $\det A = 0$ by Rule 8. The matrix is singular.

**Example 1** A row exchange produces pivots $4, 2, 1$ and an important minus sign:

$$A = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix} \quad PA = \begin{bmatrix} 4 & 5 & 6 \\ 0 & 2 & 3 \\ 0 & 0 & 1 \end{bmatrix} \quad \det A = -(4)(2)(1) = -8.$$

The odd number of row exchanges (one exchange) means that $\det P = -1$.

The next example has no row exchanges. It may be the first matrix we factored into $LU$ when it was 3 by 3. We can go directly to $n$ by $n$. Pivots give the determinant. We will also see how determinants give the pivots.

**Example 2** A **tridiagonal matrix** has nonzero entries only on the main diagonal and the two adjacent diagonals. The first pivots of this tridiagonal matrix $A$ are $2, \frac{3}{2}, \frac{4}{3}$. The next pivots are $\frac{5}{4}$ and $\frac{6}{5}$, and eventually $\frac{n+1}{n}$. Factoring this $n$ by $n$ matrix shows its determinant:

$$\begin{bmatrix} 2 & -1 & & & \\ -1 & 2 & -1 & & \\ & -1 & 2 & \cdot & \\ & & \cdot & \cdot & -1 \\ & & & -1 & 2 \end{bmatrix} = \begin{bmatrix} 1 & & & & \\ -\frac{1}{2} & 1 & & & \\ & -\frac{2}{3} & 1 & & \\ & & \cdot & \cdot & \\ & & & -\frac{n-1}{n} & 1 \end{bmatrix} \begin{bmatrix} 2 & -1 & & & \\ & \frac{3}{2} & -1 & & \\ & & \frac{4}{3} & -1 & \\ & & & \cdot & \cdot \\ & & & & \frac{n+1}{n} \end{bmatrix}.$$

(Blank entries in these matrices represent zeros.) The pivots are on the diagonal of $U$, the last matrix. When you multiply $2, \frac{3}{2}, \frac{4}{3}, \text{ and } \frac{5}{4}$, the fractions cancel. The determinant of the 4 by 4 matrix is $5$. The 3 by 3 determinant is $4$. The $n$ by $n$ determinant is $n + 1$:

$$\mathbf{-1, 2, -1\text{ matrix}} \qquad \det A = (2)\left(\frac{3}{2}\right)\left(\frac{4}{3}\right)\cdots\left(\frac{n+1}{n}\right) = n + 1.$$

Important point: The first pivots depend only on the upper left corner of the original matrix $A$. This rule holds for all matrices without row exchanges.

A **submatrix** is a smaller matrix formed by removing selected rows and columns from a matrix. The first $k$ pivots come from the $k$ by $k$ submatrix $A_k$ in the top left corner of $A$. The determinant of that corner submatrix $A_k$ is $d_1 d_2 \cdots d_k$.

The 1 by 1 matrix $A_1$ contains the very first pivot $d_1$. This is $\det A_1$. The 2 by 2 matrix in the corner has $\det A_2 = d_1 d_2$. Eventually, the $n$ by $n$ determinant uses the product of all $n$ pivots to give $\det A_n$, which is $\det A$.

Elimination works on the corner matrix $A_k$ while starting on the whole matrix. We assume no row exchanges. Then $A = LU$ and $A_k = L_k U_k$. Dividing $\det A_k$ by the previous determinant $\det A_{k-1}$ cancels everything except the latest pivot $d_k$. This gives a ratio of determinants formula for the pivots:

$$\textbf{Pivots from determinants} \qquad \text{The } k\text{th pivot is } d_k = \frac{d_1 d_2 \cdots d_k}{d_1 d_2 \cdots d_{k-1}} = \frac{\det A_k}{\det A_{k-1}}. \tag{3}$$

In the $-1, 2, -1$ matrices, this ratio gives the pivots $\frac{2}{1}, \frac{3}{2}, \frac{4}{3}, \dots, \frac{n+1}{n}$. The Hilbert matrices in Problem 5.1.31 also build from the upper left corner. We do not need row exchanges when all these corner submatrices have $\det A_k \neq 0$.

---

## The Big Formula for Determinants

Pivots are good for computing. They contain enough information to find the determinant. However, it is hard to connect pivots to the original entries $a_{ij}$. That connection becomes clear when we use rules 1, 2, and 3: sign reversal, linearity, and $\det I = 1$. **Linearity** means the determinant scales with multiplication and adds across sums in a single row. We want a single explicit formula for the determinant directly from the entries $a_{ij}$.

The formula has $n!$ terms. Its size grows fast because $n! = 1, 2, 6, 24, 120, \dots$. For $n = 11$, there are about forty million terms. For $n = 2$, the two terms are $ad$ and $bc$. Half the terms have minus signs, as in $-bc$. The other half have plus signs, as in $ad$. For $n = 3$, there are $3! = (3)(2)(1) = 6$ terms. Here are those six terms:

$$\text{3 by 3 determinant} \quad \begin{vmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{vmatrix} = \begin{aligned} &+ a_{11}a_{22}a_{33} + a_{12}a_{23}a_{31} + a_{13}a_{21}a_{32} \\ &- a_{11}a_{23}a_{32} - a_{12}a_{21}a_{33} - a_{13}a_{22}a_{31}. \end{aligned} \tag{4}$$

Notice the pattern. Each product like $a_{11}a_{23}a_{32}$ has one entry from each row. It also has one entry from each column. The column order $1, 3, 2$ means that this term has a minus sign. The column order $3, 1, 2$ in $a_{13}a_{21}a_{32}$ has a plus sign. Permutations tell us the sign.

The next step ($n = 4$) brings $4! = 24$ terms. There are 24 ways to choose one entry from each row and column. Down the main diagonal, $a_{11}a_{22}a_{33}a_{44}$ has column order $1, 2, 3, 4$. It always has a plus sign. The order $1, 2, 3, 4$ is the **identity permutation**.

To derive the big formula, start with $n = 2$. The goal is to reach $ad - bc$ in a systematic way. Break each row into two simpler rows:

$$\begin{bmatrix} a & b \end{bmatrix} = \begin{bmatrix} a & 0 \end{bmatrix} + \begin{bmatrix} 0 & b \end{bmatrix} \quad \text{and} \quad \begin{bmatrix} c & d \end{bmatrix} = \begin{bmatrix} c & 0 \end{bmatrix} + \begin{bmatrix} 0 & d \end{bmatrix}.$$

Now apply linearity, first in row 1 (with row 2 fixed) and then in row 2 (with row 1 fixed):

$$\begin{aligned} \begin{vmatrix} a & b \\ c & d \end{vmatrix} &= \begin{vmatrix} a & 0 \\ c & d \end{vmatrix} + \begin{vmatrix} 0 & b \\ c & d \end{vmatrix} \\ &= \begin{vmatrix} a & 0 \\ c & 0 \end{vmatrix} + \begin{vmatrix} a & 0 \\ 0 & d \end{vmatrix} + \begin{vmatrix} 0 & b \\ c & 0 \end{vmatrix} + \begin{vmatrix} 0 & b \\ 0 & d \end{vmatrix}. \end{aligned} \tag{5}$$

The last line has $2^2 = 4$ determinants. The first and fourth determinants are zero because their rows are dependent. One row is a multiple of the other row. Two determinants ($2! = 2$) remain to compute:

$$\begin{vmatrix} a & 0 \\ 0 & d \end{vmatrix} + \begin{vmatrix} 0 & b \\ c & 0 \end{vmatrix} = ad\begin{vmatrix} 1 & 0 \\ 0 & 1 \end{vmatrix} + bc\begin{vmatrix} 0 & 1 \\ 1 & 0 \end{vmatrix} = ad - bc.$$

The splitting led to permutation matrices. Their determinants give a plus or minus sign. Numbers from $A$ multiply the $1$'s. The permutation tells the column sequence, which is $(1, 2)$ or $(2, 1)$.

Now try $n = 3$. Each row splits into 3 simpler rows like $\begin{bmatrix} a_{11} & 0 & 0 \end{bmatrix}$. Using linearity in each row, $\det A$ splits into $3^3 = 27$ simple determinants. If you repeat a column choice—for example, if you also choose $\begin{bmatrix} a_{21} & 0 & 0 \end{bmatrix}$—then the simple determinant is zero. We look only at the nonzero terms that come from different columns.

$$\text{Six terms:} \quad \begin{vmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{vmatrix} = \begin{vmatrix} a_{11} & & \\ & a_{22} & \\ & & a_{33} \end{vmatrix} + \begin{vmatrix} & a_{12} & \\ & & a_{23} \\ a_{31} & & \end{vmatrix} + \begin{vmatrix} & & a_{13} \\ a_{21} & & \\ & a_{32} & \end{vmatrix} + \begin{vmatrix} a_{11} & & \\ & & a_{23} \\ & a_{32} & \end{vmatrix} + \begin{vmatrix} & a_{12} & \\ a_{21} & & \\ & & a_{33} \end{vmatrix} + \begin{vmatrix} & & a_{13} \\ & a_{22} & \\ a_{31} & & \end{vmatrix}.$$

(Blank spaces in these matrices hold zeros.)

There are $3! = 6$ ways to order the columns, so we get six determinants. The six permutations of $(1, 2, 3)$ include the identity permutation $(1, 2, 3)$ from $P = I$:

$$\mathbf{\text{Column numbers}} = (1, 2, 3), \; (2, 3, 1), \; (3, 1, 2), \; (1, 3, 2), \; (2, 1, 3), \; (3, 2, 1). \tag{6}$$

An **odd permutation** requires an odd number of pairwise exchanges to reach $(1, 2, 3)$. The last three permutations are odd permutations (one exchange). An **even permutation** requires an even number of pairwise exchanges to reach $(1, 2, 3)$. The first three permutations are even permutations ($0$ or $2$ exchanges). When the column sequence is $(\alpha, \beta, \omega)$, we choose the entries $a_{1\alpha} a_{2\beta} a_{3\omega}$. The column sequence has a plus or minus sign. Now split the determinant of $A$ into six simple terms and factor out the $a_{ij}$:

$$\begin{aligned} \det A &= a_{11}a_{22}a_{33}\begin{vmatrix} 1 & & \\ & 1 & \\ & & 1 \end{vmatrix} + a_{12}a_{23}a_{31}\begin{vmatrix} & 1 & \\ & & 1 \\ 1 & & \end{vmatrix} + a_{13}a_{21}a_{32}\begin{vmatrix} & & 1 \\ 1 & & \\ & 1 & \end{vmatrix} \\ &\quad + a_{11}a_{23}a_{32}\begin{vmatrix} 1 & & \\ & & 1 \\ & 1 & \end{vmatrix} + a_{12}a_{21}a_{33}\begin{vmatrix} & 1 & \\ 1 & & \\ & & 1 \end{vmatrix} + a_{13}a_{22}a_{31}\begin{vmatrix} & & 1 \\ & 1 & \\ 1 & & \end{vmatrix}. \end{aligned} \tag{7}$$

(Blank spaces in these permutation matrices hold zeros.)

The first three (even) permutations have $\det P = +1$. The last three (odd) permutations have $\det P = -1$. We proved the 3 by 3 formula in a systematic way.

Now you can see the $n$ by $n$ formula. There are $n!$ orderings of the columns. The columns $(1, 2, \dots, n)$ go in each possible order $(\alpha, \beta, \dots, \omega)$. Take $a_{1\alpha}$ from row 1, $a_{2\beta}$ from row 2, and $a_{n\omega}$ from row $n$. The determinant contains the product $a_{1\alpha} a_{2\beta} \cdots a_{n\omega}$ times $+1$ or $-1$. Half of the column orderings have sign $-1$.

The complete determinant of $A$ is the sum of these $n!$ simple determinants, times $1$ or $-1$. Each term $a_{1\alpha} a_{2\beta} \cdots a_{n\omega}$ chooses one entry from every row and column:

$$\begin{aligned} \det A &= \text{sum over all } n! \text{ column permutations } P = (\alpha, \beta, \dots, \omega) \\ &= \sum (\det P) a_{1\alpha} a_{2\beta} \cdots a_{n\omega} = \textbf{BIG FORMULA}. \end{aligned} \tag{8}$$

The 2 by 2 case is $+a_{11}a_{22} - a_{12}a_{21}$, which is $ad - bc$. Here $P$ is $(1, 2)$ or $(2, 1)$.

The 3 by 3 case has three products "down to the right" (see Problem 28) and three products "down to the left". Warning: Many people think they should follow this pattern in the 4 by 4 case. That pattern gives only 8 products, but we need 24.

**Example 3 (Determinant of $U$)** When $U$ is upper triangular, only one of the $n!$ products can be nonzero. This single term comes from the diagonal: $\det U = +u_{11}u_{22}\cdots u_{nn}$. All other column orderings pick at least one entry below the diagonal, where $U$ has zeros. If you pick a number like $u_{21} = 0$ from below the diagonal, that term in equation (8) equals zero.

Of course, $\det I = 1$. The only nonzero term is $+(1)(1)\cdots(1)$ from the diagonal.

**Example 4** Suppose $Z$ is the identity matrix except for column 3. Then

$$\text{determinant of } Z = \begin{vmatrix} 1 & 0 & a & 0 \\ 0 & 1 & b & 0 \\ 0 & 0 & c & 0 \\ 0 & 0 & d & 1 \end{vmatrix} = c. \tag{9}$$

The term $(1)(1)(c)(1)$ comes from the main diagonal with a plus sign. There are 23 other products that choose one factor from each row and column, and they are all zero. Reason: If we pick $a$, $b$, or $d$ from column 3, we occupy that column. Then the only available choice from row 3 is zero.

Here is a different reason for the same answer. If $c = 0$, then $Z$ has a row of zeros and $\det Z = c = 0$ is correct. If $c$ is not zero, use elimination. Subtract multiples of row 3 from the other rows to make $a, b, d$ zero. A **diagonal matrix** has nonzero entries only on its main diagonal. That leaves a diagonal matrix, and $\det Z = c$.

We will soon use this example for "Cramer's Rule". If we move $a, b, c, d$ into the first column of $Z$, the determinant is $\det Z = a$. (Why?) Changing one column of $I$ leaves $Z$ with a simple determinant from its main diagonal only.

**Example 5** Suppose $A$ has $1$'s directly above and below the main diagonal. Here $n = 4$:

$$A_4 = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{bmatrix} \quad \text{and} \quad P_4 = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{bmatrix} \quad \text{have determinant } 1.$$

The only nonzero choice in the first row is column 2. The only nonzero choice in row 4 is column 3. Then rows 2 and 3 must choose columns 1 and 4. In other words, $P_4$ is the only permutation that selects nonzeros in $A_4$. The determinant of $P_4$ is $+1$ because two exchanges reach $2, 1, 4, 3$. Therefore, $\det A_4 = +1$.

---

## Determinant by Cofactors

Formula (8) is a direct definition of the determinant. It gives everything at once, but you must analyze it. This sum of $n!$ terms must satisfy rules 1, 2, and 3, and then all other properties follow. The easiest rule is $\det I = 1$, which we already checked. The rule of linearity becomes clear when you separate out the factor $a_{11}$, $a_{12}$, or $a_{1\alpha}$ from the first row. For a 3 by 3 matrix, separate the 6 terms of the determinant into 3 pairs:

$$\det A = a_{11}(a_{22}a_{33} - a_{23}a_{32}) + a_{12}(a_{23}a_{31} - a_{21}a_{33}) + a_{13}(a_{21}a_{32} - a_{22}a_{31}). \tag{10}$$

Those three quantities in parentheses are called "cofactors". They are 2 by 2 determinants from matrices in rows 2 and 3. The first row provides the factors $a_{11}, a_{12}, a_{13}$. The lower rows provide the cofactors $C_{11}, C_{12}, C_{13}$. The determinant $a_{11}C_{11} + a_{12}C_{12} + a_{13}C_{13}$ depends linearly on $a_{11}, a_{12}, a_{13}$. This is rule 3.

The cofactor of $a_{11}$ is $C_{11} = a_{22}a_{33} - a_{23}a_{32}$. You can see it in this splitting:

$$\begin{vmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{vmatrix} = \begin{vmatrix} a_{11} & & \\ & a_{22} & a_{23} \\ & a_{32} & a_{33} \end{vmatrix} + \begin{vmatrix} & a_{12} & \\ a_{21} & & a_{23} \\ a_{31} & & a_{33} \end{vmatrix} + \begin{vmatrix} & & a_{13} \\ a_{21} & a_{22} & \\ a_{31} & a_{32} & \end{vmatrix}.$$

(Blank spaces in the split matrices hold zeros.)

We still choose one entry from each row and column. Since $a_{11}$ occupies row 1 and column 1, a 2 by 2 determinant remains as its cofactor.

As always, watch the signs. The 2 by 2 determinant that multiplies $a_{12}$ looks like $a_{21}a_{33} - a_{23}a_{31}$. However, in the cofactor $C_{12}$, its sign is reversed. Then $a_{12}C_{12}$ gives the correct part of the 3 by 3 determinant. The sign pattern for cofactors along the first row is plus-minus-plus-minus. Cross out row 1 and column $j$ to get a submatrix $M_{1j}$ of size $n - 1$. Multiply its determinant by $(-1)^{1+j}$ to get the cofactor:

$$\text{The cofactors along row 1 are } C_{1j} = (-1)^{1+j} \det M_{1j}.$$

$$\textbf{The cofactor expansion is } \det A = a_{11}C_{11} + a_{12}C_{12} + \cdots + a_{1n}C_{1n}. \tag{11}$$

In the big formula (8), the terms that multiply $a_{11}$ combine to give $\det M_{11}$. The sign is $(-1)^{1+1}$, which means plus. Equation (11) is another form of equation (8) and equation (10). Factors from row 1 multiply cofactors that use the other rows.

**Note:** Whatever works for row 1 also works for row $i$. The entries $a_{ij}$ in row $i$ also have cofactors $C_{ij}$. Those are determinants of order $n - 1$, multiplied by $(-1)^{i+j}$. Since $a_{ij}$ occupies row $i$ and column $j$, the submatrix $M_{ij}$ removes row $i$ and column $j$. The display below shows $a_{43}$ and $M_{43}$ (with row 4 and column 3 removed; dots represent the remaining entries). The sign $(-1)^{4+3}$ multiplies $\det M_{43}$ to give $C_{43}$. The sign matrix shows the $\pm$ pattern:

$$A = \begin{bmatrix} \bullet & \bullet & & \bullet \\ \bullet & \bullet & & \bullet \\ \bullet & \bullet & & \bullet \\ & & a_{43} & \end{bmatrix} \qquad \text{signs } (-1)^{i+j} = \begin{bmatrix} + & - & + & - \\ - & + & - & + \\ + & - & + & - \\ - & + & - & + \end{bmatrix}.$$

$$\begin{aligned} &\text{The determinant is the dot product of any row } i \text{ of } A \text{ with its cofactors using other rows:} \\ &\textbf{COFACTOR FORMULA} \qquad \det A = a_{i1}C_{i1} + a_{i2}C_{i2} + \cdots + a_{in}C_{in}. \\ &\text{Each cofactor } C_{ij} \text{ (order } n - 1 \text{, without row } i \text{ and column } j \text{) includes its correct sign:} \\ &\textbf{Cofactor} \qquad C_{ij} = (-1)^{i+j} \det M_{ij}. \end{aligned} \tag{12}$$

A determinant of order $n$ is a combination of determinants of order $n - 1$. A recursive method continues this process. Each subdeterminant breaks into determinants of order $n - 2$. We could define all determinants via equation (12). This rule goes from order $n$ to $n - 1$, to $n - 2$, and eventually to order 1. Define the 1 by 1 determinant $|a|$ as the number $a$. Then the cofactor method is complete.

We preferred to build $\det A$ from its properties: linearity, sign reversal, and $\det I = 1$. The big formula (8) and the cofactor formulas (10)–(12) follow from those properties. A **transpose** $A^T$ is a matrix formed by swapping the rows and columns of $A$. One last formula comes from the rule that $\det A = \det A^T$. We can expand in cofactors down a column instead of across a row. Down column $j$, the entries are $a_{1j}$ to $a_{nj}$. The cofactors are $C_{1j}$ to $C_{nj}$. The determinant is the dot product:

$$\textbf{Cofactors down column } j\textbf{:} \qquad \det A = a_{1j}C_{1j} + a_{2j}C_{2j} + \cdots + a_{nj}C_{nj}. \tag{13}$$

Cofactors are useful when matrices have many zeros, as in the next examples.

**Example 6** The $-1, 2, -1$ matrix has only two nonzeros in its first row. Therefore, only two cofactors $C_{11}$ and $C_{12}$ appear in the determinant. We highlight $C_{12}$ in bold:

$$\begin{vmatrix} 2 & -1 & & \\ -1 & 2 & -1 & \\ & -1 & 2 & -1 \\ & & -1 & 2 \end{vmatrix} = 2\begin{vmatrix} 2 & -1 & \\ -1 & 2 & -1 \\ & -1 & 2 \end{vmatrix} - (-1)\begin{vmatrix} \mathbf{-1} & \mathbf{-1} & \\ & \mathbf{2} & \mathbf{-1} \\ & \mathbf{-1} & \mathbf{2} \end{vmatrix}. \tag{14}$$

(Blank entries represent zeros.) You see $2$ times $C_{11}$ first on the right, from crossing out row 1 and column 1. This cofactor has the exact same $-1, 2, -1$ pattern as the original $A$, but one size smaller.

To compute the bold $C_{12}$, use cofactors down its first column. The only nonzero entry is at the top. That contributes another $-1$, so the sign returns to minus. Its cofactor is the 2 by 2 matrix with the $-1, 2, -1$ pattern, which is two sizes smaller than $A$.

**Summary:** Each determinant $D_n$ of order $n$ comes from $D_{n-1}$ and $D_{n-2}$:

$$D_4 = 2D_3 - D_2 \quad \text{and generally} \quad D_n = 2D_{n-1} - D_{n-2}. \tag{15}$$

Direct calculation gives $D_2 = 3$ and $D_3 = 4$. Equation (14) has $D_4 = 2(4) - 3 = 5$. These determinants $3, 4, 5$ fit the formula $D_n = n + 1$. That special tridiagonal answer also came from the product of pivots in Example 2.

The idea behind cofactors is to reduce the order one step at a time. The determinants $D_n = n + 1$ obey the recursion formula $n + 1 = 2n - (n - 1)$, as they must.

**Example 7** This is the same matrix, except the upper left entry is now $1$:

$$B_4 = \begin{bmatrix} 1 & -1 & & \\ -1 & 2 & -1 & \\ & -1 & 2 & -1 \\ & & -1 & 2 \end{bmatrix}.$$

(Blank entries represent zeros.) All pivots of this matrix equal $1$. Therefore, its determinant is $1$. How does that come from cofactors? Expanding on row 1, the cofactors all agree with Example 6. Just change $a_{11} = 2$ to $b_{11} = 1$:

$$\det B_4 = D_3 - D_2 \quad \text{instead of} \quad \det A_4 = 2D_3 - D_2.$$

The determinant of $B_4$ is $4 - 3 = 1$. The determinant of every $B_n$ is $n - (n - 1) = 1$. Problem 13 asks you to use cofactors of the last row. You still find $\det B_n = 1$.

---

## Review of the Key Ideas

1. With no row exchanges, $\det A = (\text{product of pivots})$. In the upper left corner, $\det A_k = (\text{product of the first } k \text{ pivots})$.
2. Every term in the big formula (8) uses each row and column once. Half of the $n!$ terms have plus signs (when $\det P = +1$) and half have minus signs.
3. The cofactor $C_{ij}$ is $(-1)^{i+j}$ times the smaller determinant that omits row $i$ and column $j$ (because $a_{ij}$ uses that row and column).
4. The determinant is the dot product of any row of $A$ with its row of cofactors. When a row of $A$ has many zeros, we need only a few cofactors.

---

## Worked Examples

### 5.2 A
A **Hessenberg matrix** is a triangular matrix with one extra adjacent diagonal. **Fibonacci numbers** form a sequence where each number is the sum of the two previous numbers: $F_1 = 1, F_2 = 1, F_3 = 2, F_4 = 3, F_5 = 5, \dots$. Use cofactors of row 1 to show that the 4 by 4 determinant satisfies Fibonacci's rule $|H_4| = |H_3| + |H_2|$. The same rule continues for all sizes: $|H_n| = |H_{n-1}| + |H_{n-2}|$. Which Fibonacci number is $|H_n|$?

$$H_2 = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \qquad H_3 = \begin{bmatrix} 2 & 1 & \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix} \qquad H_4 = \begin{bmatrix} 2 & 1 & & \\ 1 & 2 & 1 & \\ 1 & 1 & 2 & 1 \\ 1 & 1 & 1 & 2 \end{bmatrix}$$

(Blank entries represent zeros.)

**Solution:** The cofactor $C_{11}$ for $H_4$ is the determinant $|H_3|$. We also need $C_{12}$ (in bold):

$$C_{12} = -\begin{vmatrix} \mathbf{1} & \mathbf{1} & \mathbf{0} \\ \mathbf{1} & \mathbf{2} & \mathbf{1} \\ \mathbf{1} & \mathbf{1} & \mathbf{2} \end{vmatrix} = -\begin{vmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{vmatrix} + \begin{vmatrix} 1 & 0 & 0 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{vmatrix}.$$

Rows 2 and 3 stayed the same, and we used linearity in row 1. The two determinants on the right are $-|H_3|$ and $+|H_2|$. Then the 4 by 4 determinant is

$$|H_4| = 2C_{11} + 1C_{12} = 2|H_3| - |H_3| + |H_2| = |H_3| + |H_2|.$$

The actual numbers are $|H_2| = 3$ and $|H_3| = 5$ (and $|H_1| = 2$). Since $|H_n|$ follows Fibonacci's rule $|H_{n-1}| + |H_{n-2}|$, it must equal $F_{n+2}$.

### 5.2 B
These questions use the $\pm$ signs (even and odd $P$'s) in the big formula for $\det A$:

1. If $A$ is the 10 by 10 all-ones matrix, how does the big formula give $\det A = 0$?
2. If you multiply all $n!$ permutations together into a single $P$, is $P$ odd or even?
3. If you multiply each $a_{ij}$ by the fraction $i/j$, why does $\det A$ stay unchanged?

**Solution:**
1. With all $a_{ij} = 1$, all products in the big formula (8) equal $1$. Half of them have a plus sign, and half have a minus sign. They cancel to give $\det A = 0$. (Also, the all-ones matrix is singular.)
2. Multiplying $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ gives an odd permutation. Also, for 3 by 3 matrices, the three odd permutations multiply in any order to give an odd permutation. However, for $n > 3$, the product of all permutations is even. There are $n!/2$ odd permutations, and $n!/2$ is an even number once $n!$ includes the factor $4$.
3. Each $a_{ij}$ multiplies by $i/j$. Thus, each product $a_{1\alpha} a_{2\beta} \cdots a_{n\omega}$ in the big formula multiplies by all row numbers $i = 1, 2, \dots, n$ and divides by all column numbers $j = 1, 2, \dots, n$. (The columns appear in a permuted order.) Therefore, each product stays unchanged, and $\det A$ stays the same.

   Another approach to Question 3: We premultiply matrix $A$ by the diagonal matrix $D = \text{diag}(1:n)$ when we multiply row $i$ by $i$. We postmultiply by the inverse $D^{-1}$ when we divide column $j$ by $j$. An **inverse** $D^{-1}$ is a matrix that multiplies $D$ to give $I$. By the product rule ($\det(AB) = \det A \det B$), the determinant of $DAD^{-1}$ equals $\det A$.

---

## Problem Set 5.2

### Problems 1–10 use the big formula with $n!$ terms: $|A| = \sum \pm a_{1\alpha} a_{2\beta} \cdots a_{n\omega}$.

**1.** Compute the determinants of $A, B, C$ from six terms. Are their rows independent?

$$A = \begin{bmatrix} 1 & 2 & 3 \\ 3 & 1 & 2 \\ 3 & 2 & 1 \end{bmatrix} \qquad B = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 4 & 4 \\ 5 & 6 & 7 \end{bmatrix} \qquad C = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 0 \\ 1 & 0 & 0 \end{bmatrix}.$$

**2.** Compute the determinants of $A, B, C, D$. Are their columns independent?

$$A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix} \qquad B = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{bmatrix} \qquad C = \begin{bmatrix} A & 0 \\ 0 & A \end{bmatrix} \qquad D = \begin{bmatrix} A & 0 \\ 0 & B \end{bmatrix}.$$

**3.** Show that $\det A = 0$, regardless of the five nonzero entries marked by $x$'s:

$$A = \begin{bmatrix} x & x & x \\ 0 & 0 & x \\ 0 & 0 & x \end{bmatrix}.$$

The **rank** of a matrix is the number of pivots in the matrix.
* What are the cofactors of row 1?
* What is the rank of $A$?
* What are the 6 terms in $\det A$?

**4.** Find two ways to choose nonzeros from four different rows and columns:

$$A = \begin{bmatrix} 1 & 0 & 0 & 1 \\ 0 & 1 & 1 & 1 \\ 1 & 1 & 0 & 1 \\ 1 & 0 & 0 & 1 \end{bmatrix} \qquad B = \begin{bmatrix} 1 & 0 & 0 & 2 \\ 0 & 3 & 4 & 5 \\ 5 & 4 & 0 & 3 \\ 2 & 0 & 0 & 1 \end{bmatrix} \quad (B \text{ has the same zeros as } A).$$

Does $\det A$ equal $1 + 1$, $1 - 1$, or $-1 - 1$? What is $\det B$?

**5.** Place the smallest number of zeros in a 4 by 4 matrix that guarantees $\det A = 0$. Place as many zeros as possible while still allowing $\det A \neq 0$.

**6.**
(a) If $a_{11} = a_{22} = a_{33} = 0$, how many of the six terms in $\det A$ equal zero?
(b) If $a_{11} = a_{22} = a_{33} = a_{44} = 0$, how many of the 24 products $a_{1j} a_{2k} a_{3l} a_{4m}$ are guaranteed to equal zero?

**7.** How many 5 by 5 permutation matrices have $\det P = +1$? Those are even permutations. Find one that needs four exchanges to reach the identity matrix.

**8.** If $\det A$ is not zero, at least one of the $n!$ terms in formula (8) is not zero. Deduce from the big formula that some ordering of the rows of $A$ leaves no zeros on the diagonal. (Do not use $P$ from elimination; that $PA$ can have zeros on the diagonal.)

**9.** Show that $4$ is the largest determinant for a 3 by 3 matrix of $1$'s and $-1$'s.

**10.** How many permutations of $(1, 2, 3, 4)$ are even, and what are they? Extra credit: What are all the possible 4 by 4 determinants of $I + P_{\text{even}}$?

### Problems 11–22 use cofactors $C_{ij} = (-1)^{i+j} \det M_{ij}$. Remove row $i$ and column $j$.

**11.** Find all cofactors of $A$ and $B$. Put them into cofactor matrices $C$ and $D$. Find $AC$ and $\det B$.

$$A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \qquad B = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 0 & 0 \end{bmatrix}.$$

**12.** Find the cofactor matrix $C$ of $A$ and multiply $A$ times $C^T$. Compare $AC^T$ with $A^{-1}$:

$$A = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix} \qquad A^{-1} = \frac{1}{4}\begin{bmatrix} 3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3 \end{bmatrix}.$$

**13.** The $n$ by $n$ determinant $C_n$ has $1$'s above and below the main diagonal:

$$C_1 = |0| \qquad C_2 = \begin{vmatrix} 0 & 1 \\ 1 & 0 \end{vmatrix} \qquad C_3 = \begin{vmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{vmatrix} \qquad C_4 = \begin{vmatrix} 0 & 1 & 0 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{vmatrix}.$$

(a) What are these determinants $C_1, C_2, C_3, C_4$?
(b) By cofactors, find the relation between $C_n$, $C_{n-1}$, and $C_{n-2}$. Find $C_{10}$.

**14.** The matrices in Problem 13 have $1$'s directly above and below the main diagonal. Going down the matrix, which order of columns (if any) gives all $1$'s? Explain why that permutation is even for $n = 4, 8, 12, \dots$ and odd for $n = 2, 6, 10, \dots$. Then:

$$C_n = 0 \text{ (odd } n) \qquad C_n = 1 \text{ (} n = 4, 8, \dots) \qquad C_n = -1 \text{ (} n = 2, 6, \dots).$$

**15.** The tridiagonal $1, 1, 1$ matrix of order $n$ has determinant $E_n$:

$$E_1 = |1| \qquad E_2 = \begin{vmatrix} 1 & 1 \\ 1 & 1 \end{vmatrix} \qquad E_3 = \begin{vmatrix} 1 & 1 & 0 \\ 1 & 1 & 1 \\ 0 & 1 & 1 \end{vmatrix} \qquad E_4 = \begin{vmatrix} 1 & 1 & 0 & 0 \\ 1 & 1 & 1 & 0 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 1 & 1 \end{vmatrix}.$$

(a) By cofactors, show that $E_n = E_{n-1} - E_{n-2}$.
(b) Starting from $E_1 = 1$ and $E_2 = 0$, find $E_3, E_4, \dots, E_8$.
(c) Notice how these numbers eventually repeat, and find $E_{100}$.

**16.** $F_n$ is the determinant of the $1, 1, -1$ tridiagonal matrix of order $n$:

$$F_2 = \begin{vmatrix} 1 & -1 \\ 1 & 1 \end{vmatrix} = 2 \qquad F_3 = \begin{vmatrix} 1 & -1 & 0 \\ 1 & 1 & -1 \\ 0 & 1 & 1 \end{vmatrix} = 3 \qquad F_4 = \begin{vmatrix} 1 & -1 & & \\ 1 & 1 & -1 & \\ & 1 & 1 & -1 \\ & & 1 & 1 \end{vmatrix} \neq 4.$$

(Blank entries in $F_4$ represent zeros.) Expand in cofactors to show that $F_n = F_{n-1} + F_{n-2}$. These determinants are Fibonacci numbers $1, 2, 3, 5, 8, 13, \dots$. The sequence usually starts $1, 1, 2, 3$ (with two $1$'s), so our $F_n$ is the usual $F_{n+1}$.

**17.** The matrix $B_n$ is the $-1, 2, -1$ matrix $A_n$ except that $b_{11} = 1$ instead of $a_{11} = 2$. Using cofactors of the last row of $B_4$, show that $|B_4| = 2|B_3| - |B_2| = 1$.

$$B_4 = \begin{bmatrix} \mathbf{1} & -1 & & \\ -1 & 2 & -1 & \\ & -1 & 2 & -1 \\ & & -1 & 2 \end{bmatrix} \qquad B_3 = \begin{bmatrix} \mathbf{1} & -1 & \\ -1 & 2 & -1 \\ & -1 & 2 \end{bmatrix} \qquad B_2 = \begin{bmatrix} \mathbf{1} & -1 \\ -1 & 2 \end{bmatrix}.$$

(Blank entries represent zeros.) The recursion $|B_n| = 2|B_{n-1}| - |B_{n-2}|$ holds when every $|B_n| = 1$. This recursion is the same as for the $A$'s in Example 6. The difference is in the starting values $1, 1, 1$ for the determinants of sizes $n = 1, 2, 3$.

**18.** Go back to $B_n$ in Problem 17. It is the same as $A_n$ except for $b_{11} = 1$. Use linearity in the first row, where $\begin{bmatrix} 1 & -1 & 0 \end{bmatrix}$ equals $\begin{bmatrix} 2 & -1 & 0 \end{bmatrix}$ minus $\begin{bmatrix} 1 & 0 & 0 \end{bmatrix}$:

$$|B_n| = \begin{vmatrix} 1 & -1 & & 0 \\ -1 & & & \\ & & A_{n-1} & \\ 0 & & & \end{vmatrix} = \begin{vmatrix} 2 & -1 & & 0 \\ -1 & & & \\ & & A_{n-1} & \\ 0 & & & \end{vmatrix} - \begin{vmatrix} 1 & 0 & & 0 \\ -1 & & & \\ & & A_{n-1} & \\ 0 & & & \end{vmatrix}.$$

Linearity gives $|B_n| = |A_n| - |A_{n-1}| = \underline{\hspace{1.5cm}}$.

**19.** A **Vandermonde determinant** is the determinant of a matrix whose rows contain powers of variables. Explain why the 4 by 4 Vandermonde determinant contains $x^3$ but not $x^4$ or $x^5$:

$$V_4 = \det \begin{bmatrix} 1 & a & a^2 & a^3 \\ 1 & b & b^2 & b^3 \\ 1 & c & c^2 & c^3 \\ 1 & x & x^2 & x^3 \end{bmatrix}.$$

The determinant is zero at $x = \underline{\hspace{0.8cm}}$, $\underline{\hspace{0.8cm}}$, and $\underline{\hspace{0.8cm}}$. The cofactor of $x^3$ is $V_3 = (b-a)(c-a)(c-b)$. Then $V_4 = (b-a)(c-a)(c-b)(x-a)(x-b)(x-c)$.

**20.** Find $G_2$ and $G_3$, and then find $G_4$ by row operations. Can you predict $G_n$?

$$G_2 = \begin{vmatrix} 0 & 1 \\ 1 & 0 \end{vmatrix} \qquad G_3 = \begin{vmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{vmatrix} \qquad G_4 = \begin{vmatrix} 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 1 \\ 1 & 1 & 0 & 1 \\ 1 & 1 & 1 & 0 \end{vmatrix}.$$

**21.** Compute $S_1, S_2, S_3$ for these $1, 3, 1$ matrices. Using Fibonacci numbers, guess and check $S_4$.

$$S_1 = |3| \qquad S_2 = \begin{vmatrix} 3 & 1 \\ 1 & 3 \end{vmatrix} \qquad S_3 = \begin{vmatrix} 3 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 3 \end{vmatrix}.$$

**22.** Change $3$ to $2$ in the upper left corner of the matrices in Problem 21. Why does that subtract $S_{n-1}$ from the determinant $S_n$? Show that the determinants of the new matrices become the Fibonacci numbers $2, 5, 13$ (always $F_{2n+1}$).

### Problems 23–26 are about block matrices and block determinants.

A **block matrix** is a matrix partitioned into smaller submatrices called blocks.

**23.** With 2 by 2 blocks in 4 by 4 matrices, you cannot always use block determinants:

$$\begin{vmatrix} A & B \\ 0 & D \end{vmatrix} = |A||D| \qquad \text{but} \qquad \begin{vmatrix} A & B \\ C & D \end{vmatrix} \neq |A||D| - |C||B|.$$

(a) Why is the first statement true? Somehow $B$ does not enter.
(b) Show by example that equality fails (as shown) when $C$ enters.
(c) Show by example that the answer $\det(AD - CB)$ is also wrong.

**24.** With block multiplication, $A = LU$ has $A_k = L_k U_k$ in the top left corner (stars represent remaining blocks):

$$A = \begin{bmatrix} A_k & * \\ * & * \end{bmatrix} = \begin{bmatrix} L_k & 0 \\ * & * \end{bmatrix} \begin{bmatrix} U_k & * \\ 0 & * \end{bmatrix}.$$

(a) Suppose the first three pivots of $A$ are $2, 3, -1$. What are the determinants of $L_1, L_2, L_3$ (with diagonal $1$'s), $U_1, U_2, U_3$, and $A_1, A_2, A_3$?
(b) If $A_1, A_2, A_3$ have determinants $5, 6, 7$, find the three pivots from equation (3).

**25.** Block elimination subtracts $CA^{-1}$ times the first row $\begin{bmatrix} A & B \end{bmatrix}$ from the second row $\begin{bmatrix} C & D \end{bmatrix}$. A **Schur complement** is the corner block $D - CA^{-1}B$ that remains after block elimination:

$$\begin{bmatrix} I & 0 \\ -CA^{-1} & I \end{bmatrix} \begin{bmatrix} A & B \\ C & D \end{bmatrix} = \begin{bmatrix} A & B \\ 0 & D - CA^{-1}B \end{bmatrix}.$$

Take determinants of these block matrices to prove correct rules if $A^{-1}$ exists:

$$\begin{vmatrix} A & B \\ C & D \end{vmatrix} = |A||D - CA^{-1}B| = |AD - CB| \quad \text{provided } AC = CA.$$

**26.** If $A$ is $m$ by $n$ and $B$ is $n$ by $m$, block multiplication gives $\det M = \det AB$:

$$M = \begin{bmatrix} 0 & A \\ -B & I \end{bmatrix} = \begin{bmatrix} AB & A \\ 0 & I \end{bmatrix} \begin{bmatrix} I & 0 \\ -B & I \end{bmatrix}.$$

If $A$ is a single row and $B$ is a single column, what is $\det M$? If $A$ is a column and $B$ is a row, what is $\det M$? Do a 3 by 3 example of each.

**27.** *(A calculus question)* Show that the derivative of $\det A$ with respect to $a_{11}$ is the cofactor $C_{11}$. The other entries remain fixed; we change only $a_{11}$.

### Problems 28–33 are about the "big formula" with $n!$ terms.

**28.** A 3 by 3 determinant has three products "down to the right" and three products "down to the left" with minus signs. Compute the six terms like $(1)(5)(9) = 45$ to find $D$:

$$D = \begin{vmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{vmatrix}.$$

*(Diagram description)*: To visualize the six products, copy columns 1 and 2 to the right of the determinant to form columns 4 and 5:

$$\begin{matrix} 1 & 2 & 3 & 1 & 2 \\ 4 & 5 & 6 & 4 & 5 \\ 7 & 8 & 9 & 7 & 8 \end{matrix}$$

* Three diagonal lines go down to the right with $+$ signs: $(1)(5)(9)$, $(2)(6)(7)$, and $(3)(4)(8)$.
* Three diagonal lines go down to the left with $-$ signs: $(3)(5)(7)$, $(1)(6)(8)$, and $(2)(4)(9)$.

Explain without determinants why this particular matrix is or is not invertible.

**29.** For $E_4$ in Problem 15, five of the $4! = 24$ terms in the big formula (8) are nonzero. Find those five terms to show that $E_4 = -1$.

**30.** For the 4 by 4 tridiagonal second difference matrix (entries $-1, 2, -1$), find the five terms in the big formula that give $\det A = 16 - 4 - 4 - 4 + 1$.

**31.** Find the determinant of this cyclic matrix $P$ by cofactors of row 1 and then by the "big formula". How many exchanges reorder $4, 1, 2, 3$ into $1, 2, 3, 4$? Does $|P^2|$ equal $1$ or $-1$?

$$P = \begin{bmatrix} 0 & 0 & 0 & 1 \\ 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix} \qquad P^2 = \begin{bmatrix} 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \end{bmatrix} = \begin{bmatrix} 0 & I \\ I & 0 \end{bmatrix}.$$

### Challenge Problems

**32.** Cofactors of the $1, 3, 1$ matrices in Problem 21 give a recursion $S_n = 3S_{n-1} - S_{n-2}$. That recursion produces every second Fibonacci number. Show that $S_n$ is the Fibonacci number $F_{2n+2}$ by proving $F_{2n+2} = 3F_{2n} - F_{2n-2}$. Repeatedly use Fibonacci's rule $F_k = F_{k-1} + F_{k-2}$, starting with $k = 2n + 2$.

**33.** Symmetric **Pascal matrices** contain binomial coefficients from Pascal's triangle and have determinant $1$. If you subtract $1$ from the $n, n$ entry, why does the determinant become zero? (Use rule 3 or cofactors.)

$$\det \begin{bmatrix} 1 & 1 & 1 & 1 \\ 1 & 2 & 3 & 4 \\ 1 & 3 & 6 & 10 \\ 1 & 4 & 10 & 20 \end{bmatrix} = 1 \text{ (known)} \qquad \det \begin{bmatrix} 1 & 1 & 1 & 1 \\ 1 & 2 & 3 & 4 \\ 1 & 3 & 6 & 10 \\ 1 & 4 & 10 & \mathbf{19} \end{bmatrix} = \mathbf{0} \text{ (to explain)}.$$

**34.** This problem shows in two ways that $\det A = 0$ (the $x$'s are any numbers):

$$A = \begin{bmatrix} x & x & x & x & x \\ x & x & x & x & x \\ 0 & 0 & 0 & x & x \\ 0 & 0 & 0 & x & x \\ 0 & 0 & 0 & x & x \end{bmatrix}.$$

(a) How do you know that the rows are linearly dependent?
(b) Explain why all $120$ terms equal zero in the big formula for $\det A$.

**35.** An **eigenvalue** is a scalar factor by which a matrix stretches or shrinks a nonzero vector without changing its direction. If $|\det(A)| > 1$, prove that the powers $A^n$ cannot remain within a fixed limit. However, if $|\det(A)| \le 1$, show that some entries of $A^n$ might still grow large. Eigenvalues give the correct test for stability; determinants tell us only one number.
