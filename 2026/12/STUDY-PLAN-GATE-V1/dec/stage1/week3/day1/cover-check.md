# Nothing left over means every one is covered

## Previous-year question

Consider a database that includes the following relations:

$$\begin{aligned}&\text{Defender(name, rating, side, goals)}\\ &\text{Forward(name, rating, assists, goals)}\\ &\text{Team(name, club, price)}\end{aligned}$$

Which **ONE** of the following relational algebra expressions checks that every name occurring in Team appears in either Defender or Forward, where $\phi$ denotes the empty set?

- (A) $\Pi_{name}(\text{Team})\setminus(\Pi_{name}(\text{Defender})\cap\Pi_{name}(\text{Forward}))=\phi$
- (B) $(\Pi_{name}(\text{Defender})\cap\Pi_{name}(\text{Forward}))\setminus\Pi_{name}(\text{Team})=\phi$
- (C) $\Pi_{name}(\text{Team})\setminus(\Pi_{name}(\text{Defender})\cup\Pi_{name}(\text{Forward}))=\phi$
- (D) $(\Pi_{name}(\text{Defender})\cup\Pi_{name}(\text{Forward}))\setminus\Pi_{name}(\text{Team})=\phi$

## Reading

### Sets, subsets and the empty set

A **set** is an unordered collection of distinct objects, its *elements* or members. We write $x\in A$ when $x$ is an element of $A$, and $x\notin A$ when it is not. Order and repetition do not matter: $\{1,2,2\}$ and $\{2,1\}$ are the same set.

![A loose ring of string on a table holds four different objects; a fifth object lies outside the ring.](assets/term-cues/set.jpg)

> [check 1]
> How many elements does the set $\{a,\ b,\ a,\ c,\ b\}$ have?
> (a) 2  (b) 3  (c) 5  (d) 6

A set $A$ is a **subset** of a set $B$ if every element of $A$ is also an element of $B$. We write $A\subseteq B$. One element of $A$ outside $B$ is enough to break it.

![A small ring of string lies completely inside a large ring of string, and all the objects of the small ring are inside both rings.](assets/term-cues/subset.jpg)

> [check 2]
> $A=\{2,4\}$ and $B=\{1,2,3,4\}$. Which statement is true?
> (a) $A\subseteq B$ only  (b) $B\subseteq A$ only  (c) both  (d) neither

The **empty set** is the set with no elements. It is written $\emptyset$ (some books write $\phi$). The empty set is a subset of every set, because it has no element that could be outside.

![An empty ring of string on a clean table with nothing inside it.](assets/term-cues/empty-set.jpg)

> [check 3]
> How many elements does $\emptyset$ have?
> (a) 0  (b) 1  (c) 2  (d) it depends on the set around it

### Union, intersection and difference

Three operations make a new set from two sets $A$ and $B$.

The **union** $A\cup B$ is the set of elements that are in $A$, or in $B$, or in both.

![Two overlapping rings of string; every object inside either ring is painted the same coral colour, including the shared middle part.](assets/term-cues/union.jpg)

> [check 4]
> What is $\{1,2,3\}\cup\{3,4\}$?
> (a) $\{3\}$  (b) $\{1,2\}$  (c) $\{1,2,3,4\}$  (d) $\{1,2,3,3,4\}$

The **intersection** $A\cap B$ is the set of elements that are in both $A$ and $B$.

![Two overlapping rings of string; only the objects in the shared middle part are painted coral.](assets/term-cues/intersection.jpg)

> [check 5]
> What is $\{1,2,3\}\cap\{3,4\}$?
> (a) $\{3\}$  (b) $\{1,2\}$  (c) $\{4\}$  (d) $\emptyset$

The **difference** $A\setminus B$ is the set of elements that are in $A$ and not in $B$. Some books write $A-B$. Order matters: $A\setminus B$ and $B\setminus A$ are usually different sets.

![Two overlapping rings of string; only the objects in the left ring that are outside the right ring are painted coral.](assets/term-cues/difference.jpg)

> [check 6]
> What is $\{1,2,3\}\setminus\{3,4\}$?
> (a) $\{3\}$  (b) $\{1,2\}$  (c) $\{4\}$  (d) $\{1,2,4\}$

![Venn diagram: set P holds 1, 2, 5; set Q holds 5, 6, 8; the shared region holds 5; outside both: nothing.](assets/setup-venn-pq.png)

In the picture, $P=\{1,2,5\}$ and $Q=\{5,6,8\}$.

> [check 7]
> For the sets $P=\{1,2,5\}$ and $Q=\{5,6,8\}$ in the picture, what is $Q\setminus P$?
> (a) $\{1,2\}$  (b) $\{6,8\}$  (c) $\{5\}$  (d) $\emptyset$

> [check 8]
> For the sets $P=\{1,2,5\}$ and $Q=\{5,6,8\}$ in the picture, how many elements does $P\cup Q$ have?
> (a) 1  (b) 5  (c) 6  (d) 7

In everyday English, "in either $B$ or $C$" usually allows both. This is the inclusive or, and it matches the union $B\cup C$. "In both $B$ and $C$" matches the intersection $B\cap C$.

> [check 9]
> Which set holds exactly the students who are in the chess club or in the music club (or both)?
> (a) chess $\cap$ music  (b) chess $\cup$ music  (c) chess $\setminus$ music  (d) music $\setminus$ chess

#### Check answers · Sets, subsets and the empty set

1. **(b)** Repeats count once: $\{a,b,c\}$.
2. **(a)** 2 and 4 are in $B$; 1 is in $B$ but not in $A$.
3. **(a)** It has no elements.

### Test a subset with a difference

Take $A=\{1,2\}$ and $B=\{1,2,3\}$. Then $A\setminus B=\emptyset$: nothing of $A$ is left over after we remove $B$. Now take $C=\{1,4\}$. Then $C\setminus B=\{4\}$, and 4 is exactly the element of $C$ that $B$ does not cover.

The case shows the rule. ==$A\subseteq B$ exactly when $A\setminus B=\emptyset$.== The difference collects the elements of $A$ that break "every element of $A$ is in $B$". If it is empty, nothing breaks the rule.

> [look] Empty difference means subset
> $$\begin{aligned}A\setminus B=\emptyset &\iff \text{no }x\text{ with }x\in A,\ x\notin B &&\text{definition of }\setminus\\ &\iff \text{every }x\in A\text{ has }x\in B &&\text{say it positively}\\ &\iff A\subseteq B &&\text{definition of }\subseteq\end{aligned}$$

!!Keep the order.!! The set that must be covered comes first, on the left of $\setminus$. $B\setminus A=\emptyset$ says the other thing: $B\subseteq A$.

![Two baskets: a small basket of apples on the left is emptied into a big basket on the right, and no apple is left over in the small basket.](assets/teach-left-over.jpg)

> [check 10]
> $X=\{3,6\}$ and $Y=\{3,6,9\}$. Which expression equals $\emptyset$?
> (a) $X\setminus Y$  (b) $Y\setminus X$  (c) $X\cap Y$  (d) $X\cup Y$

> [check 11]
> $M$ is the set of members of a gym, and $R$ is the set of people who paid this month. Which test says "every member paid"?
> (a) $R\setminus M=\emptyset$  (b) $M\setminus R=\emptyset$  (c) $M\cap R=\emptyset$  (d) $M\cup R=\emptyset$

![Coats on a rail of two hooks: every coat hangs on the left hook, on the right hook, or on a hook shared by both, and no coat lies on the floor.](assets/teach-two-hooks.jpg)

Now cover a set with two sets. "Every element of $A$ is in $B$ or in $C$" means $A\subseteq B\cup C$. By the rule, the test is $A\setminus(B\cup C)=\emptyset$.

![Venn diagram of three sets A, B, C: the region of A outside both B and C is shaded coral and marked with a cross.](assets/look-cover-region.png)

The shaded part of $A$ lies outside both $B$ and $C$. The test asks for this part to be empty.

!!The intersection test is stronger.!! $A\setminus(B\cap C)=\emptyset$ says that every element of $A$ is in **both** $B$ and $C$. An element of $A$ that is in only one of the two sets passes the union test but fails the intersection test.

> [check 12]
> $A=\{1,2,3\}$, $B=\{1,5\}$ and $C=\{2,3,7\}$. What is $A\setminus(B\cup C)$?
> (a) $\emptyset$  (b) $\{5,7\}$  (c) $\{1\}$  (d) $\{2,3\}$

> [check 13]
> For $A=\{1,2,3\}$, $B=\{1,5\}$ and $C=\{2,3,7\}$, what is $A\setminus(B\cap C)$?
> (a) $\emptyset$  (b) $\{1,2,3\}$  (c) $\{5,7\}$  (d) $\{1\}$

#### Check answers · Union, intersection and difference

4. **(c)** All elements of either set, each once.
5. **(a)** Only 3 is in both.
6. **(b)** Remove 3, the shared element.
7. **(b)** 6 and 8 are in $Q$ and not in $P$.
8. **(b)** $\{1,2,5,6,8\}$; the shared 5 counts once.
9. **(b)** "Or both" is the inclusive or: the union.


### Relations, projection and set operations on tables

In the relational model a **relation** is a table, and it is also a set: its elements are rows. A row is a **tuple**: an ordered list of values, one for each column. Because a relation is a set, it never holds the same row two times.

![One index card with three coloured cells in a fixed left-to-right order.](assets/term-cues/tuple.jpg)
![A stack of identical index cards, each card one row of a table, with no two cards the same.](assets/term-cues/relation.jpg)

> [check 14]
> The relation $Book(isbn, title, year)$ has 3 columns. How many values does one tuple of $Book$ have?
> (a) 1  (b) 2  (c) 3  (d) it depends on the number of rows

An **attribute** is a named column of a relation. The list in brackets after the relation name gives its attributes in order.

![One parcel with three tags hanging from it on strings, each tag a different colour.](assets/term-cues/attribute.jpg)

> [check 15]
> Which is an attribute of $Book(isbn, title, year)$?
> (a) Book  (b) year  (c) 2019  (d) the third row

The **project** operation $\Pi$ keeps only the listed columns of a relation. The column names are written as a subscript. Because the result is a set, ==project removes duplicate rows==. So $\Pi_{city}(customer)$ lists each city once.

![A tall stack of cards passes through a slot that lets only one coloured strip of each card through; identical strips fall into the same single pile.](assets/term-cues/project.jpg)

> [check 16]
> $Loan$ has 5 rows. Their *member* values are Anu, Ben, Anu, Chen, Ben. How many rows has $\Pi_{member}(Loan)$?
> (a) 2  (b) 3  (c) 5  (d) 10

We can apply $\cup$, $\cap$ and $\setminus$ to two relations only if they are **union compatible**. The relations must have the same number of columns (the same *arity*), and the $i$-th columns must hold the same kind of value, for every $i$.

![Two plugs with the same number of pins in the same pattern slide into one socket; a third plug with a different pin pattern stays outside.](assets/term-cues/union-compatible.jpg)

> [check 17]
> $Book(isbn, title, year)$ and $Reserve(isbn, member)$ are two relations. Which expression is valid?
> (a) $Book\cup Reserve$  (b) $\Pi_{isbn}(Book)\cup\Pi_{isbn}(Reserve)$  (c) $Book\setminus Reserve$  (d) $\Pi_{title}(Book)\cap\Pi_{isbn}(Reserve)$

That is why we project first. $\Pi_{name}$ of two different relations gives two one-column relations of names, and these are union compatible.

![Three small tables: Course(code) with C1, C2, C3; Lecture(code, room) with C1/R4, C2/R7; Lab(code, bench) with C3/B2, C2/B5.](assets/setup-course-tables.png)

The tables show a college. Every course must have a lecture or a lab.

> [check 18]
> For these tables, what is $\Pi_{code}(Lecture)\cup\Pi_{code}(Lab)$?
> (a) $\{C2\}$  (b) $\{C1,C2,C3\}$  (c) $\{C1,C3\}$  (d) $\emptyset$

> [check 19]
> For these tables, which test checks that every course in $Course$ has a lecture or a lab?
> (a) $\Pi_{code}(Course)\setminus(\Pi_{code}(Lecture)\cup\Pi_{code}(Lab))=\emptyset$
> (b) $(\Pi_{code}(Lecture)\cup\Pi_{code}(Lab))\setminus\Pi_{code}(Course)=\emptyset$
> (c) $\Pi_{code}(Course)\cap\Pi_{code}(Lab)=\emptyset$

> [check 20]
> For these tables, is $\Pi_{code}(Course)\setminus(\Pi_{code}(Lecture)\cap\Pi_{code}(Lab))$ empty?
> (a) yes  (b) no, it is $\{C1,C3\}$  (c) no, it is $\{C2\}$

#### Check answers · Test a subset with a difference

10. **(a)** Every element of $X$ is in $Y$, so nothing is left.
11. **(b)** The set that must be covered, the members, goes first.
12. **(a)** 1 is in $B$; 2 and 3 are in $C$. Nothing of $A$ is left.
13. **(b)** $B\cap C=\emptyset$, so nothing is removed from $A$.


## Practice

1. Let $A=\{1,3,5,7\}$, $B=\{3,7,9\}$ and $C=\{1,5,6\}$.
   a) Find $B\cup C$ and $B\cap C$.
   b) Find $A\setminus(B\cup C)$ and $A\setminus(B\cap C)$.
   c) Is every element of $A$ in $B$ or in $C$? Which result of part b) tells you?
2. The relation $Driver(id, name)$ has the rows (1, Mira), (2, Omar), (3, Lin). $Bus(id, route)$ has (1, R2), (3, R5), (1, R9). $Truck(id, load)$ has (2, 8t), (3, 4t).
   a) Find $\Pi_{id}(Bus)$. Why does it have fewer rows than $Bus$?
   b) Find $\Pi_{id}(Driver)\setminus(\Pi_{id}(Bus)\cup\Pi_{id}(Truck))$.
   c) Find $\Pi_{id}(Driver)\setminus(\Pi_{id}(Bus)\cap\Pi_{id}(Truck))$.
   d) Which of the two results says that every driver drives a bus or a truck?
3. A university has $Student(roll, name)$, $Enrol(roll, code)$ and $TA(roll, hours)$.
   a) Write a test that is true exactly when every *roll* in $Enrol$ is a *roll* in $Student$.
   b) Write a test that is true exactly when every teaching assistant in $TA$ is enrolled in some course.
   c) Explain why $Enrol\setminus Student=\emptyset$ is not a valid expression.
4. Let $A$, $B$ and $C$ be any three sets.
   a) Show with one example that $A\setminus(B\cup C)=\emptyset$ can be true while $A\setminus(B\cap C)=\emptyset$ is false.
   b) Explain why $A\setminus(B\cap C)=\emptyset$ always makes $A\setminus(B\cup C)=\emptyset$ true.
   c) $(B\cup C)\setminus A=\emptyset$ is true. What does it say in words?

#### Check answers · Relations, projection and set operations on tables

14. **(c)** One value for each column.
15. **(b)** *year* names a column. 2019 is a value, and Book is the relation.
16. **(b)** Anu, Ben, Chen: duplicates go.
17. **(b)** Both sides have one column of ISBNs. (a) and (c) mix 3 columns with 2; (d) mixes titles with ISBNs.
18. **(b)** $\{C1,C2\}\cup\{C3,C2\}=\{C1,C2,C3\}$.
19. **(a)** The courses that must be covered come first, on the left of $\setminus$.
20. **(b)** Only C2 has both a lecture and a lab, so C1 and C3 are left.
