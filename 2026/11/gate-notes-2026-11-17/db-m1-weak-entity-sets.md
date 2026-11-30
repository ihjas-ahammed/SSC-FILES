# 2.6 Weak Entity Sets

## Background Terms and Figure 2.15

* An **entity set** is a group of objects that share the same properties.
* An **attribute** is a property that describes an entity.
* A **primary key** is a set of attributes that uniquely identifies each entity.
* A **relationship set** is a group of connections of the same type between entity sets.
* **Cardinality limits** state the minimum and maximum number of times an entity can take part in a relationship.

Figure 2.15 shows cardinality limits on the relationship set $borrower$.

* The entity set $customer$ has four attributes: $customer\text{-}id$, $customer\text{-}name$, $customer\text{-}street$, and $customer\text{-}city$.
* The solid underline on $customer\text{-}id$ shows that it is the primary key of $customer$.
* The entity set $loan$ has two attributes: $loan\text{-}number$ and $amount$.
* The solid underline on $loan\text{-}number$ shows that it is the primary key of $loan$.
* The label $0..*$ next to $customer$ means each customer can take part in zero or more $borrower$ relationships.
* The label $1..1$ next to $loan$ means each loan takes part in exactly one $borrower$ relationship.

## Weak and Strong Entity Sets

Some entity sets do not have enough attributes to make a primary key. We call this type of entity set a **weak entity set**. We call an entity set that has a primary key a **strong entity set**.

Consider the entity set $payment$ as an example.
* It has three attributes: $payment\text{-}number$, $payment\text{-}date$, and $payment\text{-}amount$.
* Payment numbers are usually numbers in sequence that start at $1$.
* Each loan has its own separate sequence of payment numbers.
* Each $payment$ entity is different from all other $payment$ entities.
* However, payments for different loans can share the same payment number.
* Thus, $payment$ does not have a primary key.
* It is a weak entity set.

## Identifying Entity Sets and Relationships

A weak entity set must connect to another entity set to have meaning. We call this other entity set the **identifying entity set** or **owner entity set**.

* Every weak entity must connect to an identifying entity.
* We say that the weak entity set is **existence dependent** on the identifying entity set.
* We say that the identifying entity set **owns** the weak entity set that it identifies.
* We call the relationship that connects the weak entity set and the identifying entity set the **identifying relationship**.

A **many-to-one** relationship connects many entities in one set to at most one entity in another set.
* The identifying relationship is many-to-one from the weak entity set to the identifying entity set.

**Total participation** means that every entity in an entity set must take part in a relationship.
* The participation of the weak entity set in the identifying relationship is total.

In our example, $loan$ is the identifying entity set for $payment$. The relationship $loan\text{-}payment$ connects $payment$ entities to their matching $loan$ entities. Therefore, $loan\text{-}payment$ is the identifying relationship.

## Discriminators and Primary Keys

A weak entity set does not have a primary key. However, we still need to tell apart the weak entities that depend on one strong entity.

* The **discriminator** of a weak entity set is a set of attributes that makes this distinction.
* We also call the discriminator the **partial key** of the weak entity set.

In our example, the discriminator of $payment$ is $payment\text{-}number$. For each loan, a payment number uniquely identifies one single payment for that loan.

You make the primary key of a weak entity set from two parts:
1. Take the primary key of the identifying entity set.
2. Add the discriminator of the weak entity set.

For the entity set $payment$, the primary key is:

$$\{loan\text{-}number, payment\text{-}number\}$$

Here, $loan\text{-}number$ is the primary key of the identifying entity set $loan$. The attribute $payment\text{-}number$ tells apart $payment$ entities within the same loan.

## Additional Rules and Relationships

A **descriptive attribute** is an attribute that belongs to a relationship set instead of an entity set.
* The identifying relationship set must not have descriptive attributes.
* You can place any needed attributes on the weak entity set.
* (Section 2.2.1 explains how to move relationship-set attributes to participating entity sets.)

A weak entity set can take part in relationships other than the identifying relationship.
* For example, $payment$ can take part in a relationship with the entity set $account$.
* This relationship identifies the account that made the payment.

A weak entity set can also act as the owner in an identifying relationship with another weak entity set.

A weak entity set can have more than one identifying entity set.
* In that case, a combination of entities identifies each weak entity.
* This combination includes one entity from each identifying entity set.
* The **union** of sets combines all elements from those sets.
* The primary key of that weak entity set is the union of the primary keys of the identifying entity sets plus the discriminator.

## E-R Diagram Notation and Figure 2.16

An **E-R diagram** (Entity-Relationship diagram) is a chart that shows the logical structure of a database. In E-R diagrams, special symbols represent weak entity sets and their relationships:
* A doubly outlined box shows a weak entity set.
* A doubly outlined diamond shows the matching identifying relationship.
* Double lines show total participation.
* A dashed underline shows the discriminator of a weak entity set instead of a solid underline.

Figure 2.16 shows an E-R diagram with a weak entity set.
* The strong entity set $loan$ appears in a single-line box.
* It has the attributes $loan\text{-}number$ (solid underline) and $amount$.
* The identifying relationship $loan\text{-}payment$ appears in a doubly outlined diamond.
* The weak entity set $payment$ appears in a doubly outlined box.
* It has the attributes $payment\text{-}number$ (dashed underline), $payment\text{-}date$, and $payment\text{-}amount$.
* The weak entity set $payment$ depends on the strong entity set $loan$ through $loan\text{-}payment$.
* Double lines between $payment$ and $loan\text{-}payment$ show that the participation of $payment$ is total.
* This means every $payment$ entity must connect through $loan\text{-}payment$ to some $loan$ entity.
* The arrow from $loan\text{-}payment$ to $loan$ shows that each payment is for a single loan.

## Weak Entity Set vs. Multivalued Composite Attribute

A **composite attribute** is an attribute that divides into smaller subparts. A **multivalued attribute** is an attribute that can hold a set of values for one entity. A **multivalued composite attribute** holds a set of composite values for one entity.

Sometimes a database designer models a weak entity set as a multivalued composite attribute of the owner entity set.
* In our example, $loan$ would have a multivalued composite attribute named $payment$.
* This attribute would contain $payment\text{-}number$, $payment\text{-}date$, and $payment\text{-}amount$.

It is better to model a weak entity set as an attribute when two conditions hold:
1. It takes part only in the identifying relationship.
2. It has few attributes.

It is better to model it as a weak entity set when two opposite conditions hold:
1. It takes part in relationships other than the identifying relationship.
2. It has several attributes.
