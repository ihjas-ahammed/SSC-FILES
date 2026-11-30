# 2.5 Entity-Relationship Diagram

## Basic Terms and Diagram Components

A **database** is an organized collection of data.
The **logical structure** is the way data and links are organized in a database.
An **entity** is a distinct object in the real world.
An **entity set** is a group of entities of the same type.
An **attribute** is a property that describes an entity or a relationship.
A **relationship** is a link between two or more entities.
A **relationship set** is a group of relationships of the same type.
The **E-R model** (Entity-Relationship model) uses entities and relationships to describe data.
An **E-R diagram** is a drawing that shows the overall logical structure of a database.

Section 1.4 introduced E-R diagrams briefly.
E-R diagrams are simple and clear.
Because they are simple and clear, many people use the E-R model.

Before you read the component list, learn these four terms:
* A **multivalued attribute** can hold more than one value for a single entity.
* A **derived attribute** gets its value by calculation from other attributes.
* **Total participation** means every entity in an entity set joins one or more relationships in a relationship set.
* A **weak entity set** does not have enough attributes to form a unique identifier. (Section 2.6 explains weak entity sets later.)

An E-R diagram has these major components:
* **Rectangles** represent entity sets.
* **Ellipses** represent attributes.
* **Diamonds** represent relationship sets.
* **Lines** connect attributes to entity sets and entity sets to relationship sets.
* **Double ellipses** represent multivalued attributes.
* **Dashed ellipses** represent derived attributes.
* **Double lines** show total participation of an entity set in a relationship set.
* **Double rectangles** represent weak entity sets.

## Binary Relationships and Line Arrows

A **binary relationship set** connects two entity sets.
A **primary key** is one or more attributes that uniquely identify each entity in an entity set.

**Figure 2.8** shows an E-R diagram for customers and loans.
This diagram has two entity sets: `customer` and `loan`.
A binary relationship set named `borrower` connects `customer` and `loan`.
The `customer` entity set has four attributes: `customer-id`, `customer-name`, `customer-street`, and `customer-city`.
The `loan` entity set has two attributes: `loan-number` and `amount`.
An underline marks each attribute that belongs to a primary key.
In Figure 2.8, `customer-id` and `loan-number` have underlines.

A relationship set can have one of four types:
* **Many-to-many**: many entities in the first set can link to many entities in the second set.
* **One-to-many**: one entity in the first set can link to many entities in the second set. Each entity in the second set links to a maximum of one entity in the first set.
* **Many-to-one**: many entities in the first set can link to one entity in the second set. Each entity in the first set links to a maximum of one entity in the second set.
* **One-to-one**: each entity in either set links to a maximum of one entity in the other set.

The `borrower` relationship set can be many-to-many, one-to-many, many-to-one, or one-to-one.
A **directed line** ($\rightarrow$) is a line with an arrow.
An **undirected line** (—) is a line without an arrow.
To show the relationship type, draw a directed or undirected line between the relationship set and each entity set.

* A directed line from `borrower` to `loan` shows a one-to-one or many-to-one relationship from `customer` to `loan`.
  In this case, `borrower` cannot be many-to-many or one-to-many from `customer` to `loan`.
* An undirected line from `borrower` to `loan` shows a many-to-many or one-to-many relationship from `customer` to `loan`.

In **Figure 2.8**, both lines from `borrower` are undirected, so `borrower` is many-to-many.

**Figure 2.9** shows the other three relationship types for `customer` and `loan`:
* **Figure 2.9a** shows a one-to-many relationship from `customer` to `loan`.
  An arrow points from `borrower` to `customer`, and the line to `loan` is undirected.
* **Figure 2.9b** shows a many-to-one relationship from `customer` to `loan`.
  An arrow points from `borrower` to `loan`, and the line to `customer` is undirected.
* **Figure 2.9c** shows a one-to-one relationship.
  One arrow points from `borrower` to `customer`, and one arrow points from `borrower` to `loan`.

## Attributes on a Relationship Set

A **descriptive attribute** is an attribute that describes a relationship set.
If a relationship set has descriptive attributes, connect them directly to the diamond.

**Figure 2.10** shows an E-R diagram with an attribute attached to a relationship set.
The diagram contains entity sets `customer` and `account`, connected by the relationship set `depositor`.
The `customer` entity set has attributes `customer-id` (underlined), `customer-name`, `customer-street`, and `customer-city`.
The `account` entity set has attributes `account-number` (underlined) and `balance`.
The descriptive attribute `access-date` connects to `depositor`.
The `access-date` attribute records the most recent date when a customer accessed that account.

## Composite, Multivalued, and Derived Attributes

A **simple attribute** cannot divide into smaller parts.
A **composite attribute** divides into smaller component attributes.

**Figure 2.11** shows composite, multivalued, and derived attributes for the `customer` entity set.
The `customer` entity set has the simple primary key `customer-id` (underlined) and the simple attribute `date-of-birth`.
The composite attribute `name` replaces the simple attribute `customer-name`.
The `name` attribute divides into `first-name`, `middle-initial`, and `last-name`.
The composite attribute `address` replaces `customer-street` and `customer-city`.
The `address` attribute divides into `street`, `city`, `state`, and `zip-code`.
The `street` attribute is also a composite attribute.
The `street` attribute divides into `street-number`, `street-name`, and `apartment-number`.
A double ellipse shows the multivalued attribute `phone-number`.
A dashed ellipse shows the derived attribute `age`.

## Role Indicators

A **role** is the function that an entity plays in a relationship.
A **role indicator** is a label on a line that connects a diamond to a rectangle.
You show roles in an E-R diagram by adding role indicators to those lines.

**Figure 2.12** shows an E-R diagram with role indicators.
The `employee` entity set has attributes `employee-id` (underlined), `employee-name`, and `telephone-number`.
Two undirected lines connect `employee` to the relationship set `works-for`.
One line has the role indicator `manager`, and the other line has the role indicator `worker`.

## Nonbinary Relationship Sets

A **nonbinary relationship set** connects three or more entity sets.
A **ternary relationship** connects three entity sets.
You can easily show nonbinary relationship sets in an E-R diagram.

**Figure 2.13** shows an E-R diagram with a ternary relationship.
The three entity sets are `employee`, `job`, and `branch`.
The `employee` entity set has attributes `employee-id` (underlined), `employee-name`, `street`, and `city`.
The `job` entity set has attributes `title` (underlined) and `level`.
The `branch` entity set has attributes `branch-name` (underlined), `branch-city`, and `assets`.
The relationship set `works-on` connects `employee`, `job`, and `branch` with undirected lines.

You can show some many-to-one constraints in nonbinary relationship sets.
For example, suppose an employee can hold a maximum of one job at each branch.
(Jones cannot be both a manager and an auditor at the same branch.)
To show this constraint, place an arrow pointing to `job` on the line from `works-on`.

We allow a maximum of one arrow out of a relationship set.
Two or more arrows out of a nonbinary relationship set create two different meanings.
Suppose a relationship set $R$ connects entity sets $A_1, A_2, \dots, A_n$.
Suppose arrows appear only on the edges to entity sets $A_{i+1}, A_{i+2}, \dots, A_n$.

Before reading the two meanings, learn these two terms:
* A **union** is a single set that combines all elements from two or more sets.
* A **candidate key** is a minimal set of attributes that uniquely identifies an entity or relationship.

The diagram has two possible meanings:
1. A specific combination from $A_1, A_2, \dots, A_i$ can link to a maximum of one combination from $A_{i+1}, A_{i+2}, \dots, A_n$.
   Thus, the union of the primary keys of $A_1, A_2, \dots, A_i$ forms the primary key for $R$.
2. Take each entity set $A_k$ where $i < k \le n$.
   Any combination of entities from the other sets links to a maximum of one entity from $A_k$.
   Then, each set $\{A_1, A_2, \dots, A_{k-1}, A_{k+1}, \dots, A_n\}$ for $i < k \le n$ forms a candidate key.

Different books and systems use each of these two meanings.
To prevent confusion, we allow only one arrow out of a relationship set.
With one arrow, both meanings give the same result.
A **functional dependency** is a constraint between two sets of attributes in a database.
Chapter 7 (Section 7.3) explains functional dependencies, which specify either meaning clearly.

## Total Participation and Cardinality Constraints

Double lines show total participation of an entity set in a relationship set.
Recall that total participation means every entity in the entity set joins one or more relationships in that relationship set.

**Figure 2.14** shows total participation in the `borrower` relationship between `customer` and `loan`.
The `customer` entity set (`customer-id` underlined, `customer-name`, `customer-street`, `customer-city`) connects to `borrower` with a single line.
The `loan` entity set (`loan-number` underlined, `amount`) connects to `borrower` with a double line.
This double line shows that every loan must have one or more customers.

A **cardinality constraint** sets the minimum and maximum number of times an entity can join relationships.
An edge between an entity set and a binary relationship set can show a minimum and maximum cardinality.
You write this limit in the form $l..h$, where $l$ is the minimum cardinality and $h$ is the maximum cardinality.
* A minimum value of $1$ ($l = 1$) shows total participation of the entity set in the relationship set.
* A maximum value of $1$ ($h = 1$) shows that the entity joins a maximum of one relationship.
* A maximum value of $*$ ($h = *$) shows that there is no upper limit.
* A label of $1..*$ on an edge has the same meaning as a double line.

Consider the example in **Figure 2.15**.
The edge between `loan` and `borrower` has a cardinality constraint of $1..1$.
Both the minimum and maximum cardinality are $1$.
Therefore, every loan must have exactly one customer.
The edge from `customer` to `borrower` has a limit of $0..*$.
This limit shows that a customer can have zero or more loans.
Thus, `borrower` is one-to-many from `customer` to `loan`.
Also, `loan` has total participation in `borrower`.

Do not misread $0..*$ on the edge between `customer` and `borrower` as many-to-one from `customer` to `loan`.
That reading is the exact opposite of the correct meaning.

If both edges from a binary relationship have a maximum value of $1$, the relationship is one-to-one.
If the edge between `customer` and `borrower` had a limit of $1..*$, every customer would need one or more loans.
