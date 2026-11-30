# Entity-Relationship Model: Relationship Keys and Design Issues

## Key Terms

* An **entity** is a distinct object in the real world.
* An **entity set** is a group of entities of the same type.
* An **attribute** is a property that describes an entity or a relationship.
* A **relationship** is a connection among two or more entities.
* A **relationship set** is a group of relationships of the same type.
* A **superkey** is a set of attributes that uniquely identifies an entity or a relationship.
* A **candidate key** is a minimal superkey with no extra attributes.
* A **primary key** is the candidate key that you choose to identify each entity or relationship.
* **Mapping cardinality** (or **cardinality ratio**) states how many entities in one set connect to entities in another set.
* In a **many-to-many** relationship, an entity in either set can connect to many entities in the other set.
* In a **many-to-one** relationship from $A$ to $B$, each entity in $A$ connects to at most one entity in $B$. Each entity in $B$ can connect to many entities in $A$.
* In a **one-to-many** relationship from $A$ to $B$, each entity in $A$ can connect to many entities in $B$. Each entity in $B$ connects to at most one entity in $A$.
* In a **one-to-one** relationship, each entity in one set connects to at most one entity in the other set.
* A **binary relationship** connects two entity sets ($n = 2$).
* A **nonbinary relationship** (or **$n$-ary relationship**) connects more than two entity sets ($n > 2$).
* A **ternary relationship** connects three entity sets ($n = 3$).
* A **cardinality constraint** is a rule that limits how many entities can join a relationship.
* An **E-R database schema** is a plan that shows the entity sets, attributes, and relationship sets of a database.

---

## Primary Key of a Relationship Set

The structure of the primary key for a relationship set depends on its mapping cardinality. Consider the entity sets `customer` and `account` from Section 2.1.2. They connect through the relationship set `depositor`, which has the attribute `access-date`.

* **Many-to-many**: Suppose `depositor` is many-to-many. The primary key of `depositor` is the union of the primary keys of `customer` and `account`.
* **Many-to-one from `customer` to `account`**: Suppose a customer can have only one account. The primary key of `depositor` is simply the primary key of `customer`.
* **Many-to-one from `account` to `customer`**: Suppose at most one customer owns each account. The primary key of `depositor` is simply the primary key of `account`.
* **One-to-one**: You can use either primary key as the primary key of `depositor`.

Now consider nonbinary relationships:

* If no cardinality constraints exist, the superkey formed earlier in this section is the only candidate key. You choose this superkey as the primary key.
* If cardinality constraints exist, the choice of primary key is more complex.
* This chapter does not explain how to write cardinality constraints on nonbinary relations. Therefore, this chapter does not discuss this issue further. Section 7.3 covers this issue in more detail.

---

## 2.4 Design Issues

The ideas of an entity set and a relationship set are not exact. You can define entities and their relationships in many different ways. This section examines basic issues in the design of an E-R database schema. Section 2.7.4 covers the design process in more detail.

---

### 2.4.1 Use of Entity Sets versus Attributes

Consider the entity set `employee` with attributes `employee-name` and `telephone-number`. You can view a telephone as a separate entity with attributes `telephone-number` and `location` (the office of the telephone). If you take this view, change the `employee` definition to three parts:

* The `employee` entity set with attribute `employee-name`.
* The `telephone` entity set with attributes `telephone-number` and `location`.
* The relationship set `emp-telephone`, which connects employees to the telephones that they have.

What is the main difference between these two definitions?

1. If you use `telephone-number` as an attribute, each employee has exactly one telephone number.
2. If you use `telephone` as an entity, an employee can have several telephone numbers, including zero.

A **multivalued attribute** is an attribute that holds multiple values for one entity. You can easily define `telephone-number` as a multivalued attribute to allow multiple telephones per employee.

Therefore, the main difference is extra information. Treating a telephone as an entity works better when you want to store extra data about each telephone. For example, you may want to record its location, its type (mobile, video phone, or plain old telephone), or who shares it. Treating `telephone` as an entity is more general than treating it as an attribute. Use an entity when this general model helps you.

In contrast, do not treat `employee-name` as an entity. It is hard to argue that `employee-name` is a separate object. Keep `employee-name` as an attribute of the `employee` entity set.

Two natural questions arise: What makes an attribute, and what makes an entity set? No simple answers exist. The choice depends on the real-world business you model and on the meaning of the attribute.

Avoid two common design mistakes:

* **Mistake 1**: Do not use the primary key of one entity set as an attribute of another entity set. Use a relationship instead. For example, do not put `customer-id` as an attribute of `loan`, even if each loan has only one customer. Use the relationship `borrower` to connect loans and customers. A relationship makes the connection explicit instead of hidden inside an attribute.
* **Mistake 2**: Do not put the primary key attributes of related entity sets as attributes of the relationship set. The relationship already includes those primary key attributes implicitly.

---

### 2.4.2 Use of Entity Sets versus Relationship Sets

It is not always clear whether to model an object as an entity set or a relationship set. Section 2.1.1 models a bank loan as an entity.

A **descriptive attribute** is an attribute that belongs to a relationship set. As an alternative, model a loan as a relationship between customers and branches. Give this relationship the descriptive attributes `loan-number` and `amount`. Each loan is a relationship between one customer and one branch.

If one customer holds each loan and each loan connects to one branch, this relationship design works well. However, this design cannot easily show a joint loan held by several customers. To model a joint loan, you must create a separate relationship for each holder of the loan. You must then copy the values of `loan-number` and `amount` into each relationship. Each relationship must keep the exact same values for `loan-number` and `amount`.

Copying these values causes two problems:

1. The database stores the data multiple times, which wastes storage space.
2. Updates can leave the data in an inconsistent state. Two relationships can end up with different values for attributes that must match.

**Normalization theory** is a formal method to prevent unwanted data copying in a database. Chapter 7 explains normalization theory.

The original design in Section 2.1.1 avoids copying `loan-number` and `amount` because `loan` is an entity set there.

Here is one guideline for choosing between an entity set and a relationship set. Use a relationship set to describe an action that happens between entities. This guideline also helps you decide when to model certain attributes as relationships.

---

### 2.4.3 Binary versus $n$-ary Relationship Sets

Database relationships are often binary. Some relationships look nonbinary, but several binary relationships represent them better.

A **null value** is a special value that shows an attribute value is missing or unknown. Consider a ternary relationship `parent` that connects a child to a mother and a father. You can replace `parent` with two binary relationships, `mother` and `father`. These binary relationships connect a child to a mother and a father separately. With `mother` and `father`, you can record a child's mother even when you do not know the father's identity. The ternary relationship `parent` would need a null value in that case. Binary relationship sets are better here.

You can always replace any nonbinary ($n$-ary, for $n > 2$) relationship set with distinct binary relationship sets. Consider an abstract ternary ($n = 3$) relationship set $R$ that connects entity sets $A$, $B$, and $C$. Replace $R$ with a new entity set $E$, and create three binary relationship sets:

* $R_A$, connecting $E$ and $A$
* $R_B$, connecting $E$ and $B$
* $R_C$, connecting $E$ and $C$

An **identifying attribute** is a special attribute added to an entity set to tell its entities apart. Follow these steps to finish the replacement:

1. Move any attributes of relationship set $R$ to entity set $E$.
2. Create a special identifying attribute for $E$, because attribute values must distinguish entities in an entity set.
3. For each relationship $(a_i, b_i, c_i)$ in $R$, create a new entity $e_i$ in $E$.
4. Insert one relationship into each of the three new relationship sets:
   * $(e_i, a_i)$ in $R_A$
   * $(e_i, b_i)$ in $R_B$
   * $(e_i, c_i)$ in $R_C$

You can generalize this method to any $n$-ary relationship set in the same way. Conceptually, you can limit the E-R model to binary relationship sets only.

However, limiting the model to binary relationships is not always good for three reasons:

1. You may need to create an identifying attribute for the new entity set $E$. This attribute and the extra relationship sets make the design more complex. They also increase total storage requirements, as Section 2.9 shows.
2. An $n$-ary relationship set shows more clearly that several entities join in one single relationship.
3. You may not be able to translate constraints from the ternary relationship into constraints on the binary relationships. For example, suppose $R$ is many-to-one from $A, B$ to $C$. That is, each pair of entities from $A$ and $B$ connects to at most one $C$ entity. Cardinality constraints on $R_A$, $R_B$, and $R_C$ cannot express this rule.

Consider the relationship set `works-on` from Section 2.1.2, which connects `employee`, `branch`, and `job`. You cannot split `works-on` directly into a binary relationship between `employee` and `branch` and another between `employee` and `job`. If you split it directly, you can record that Jones is a manager and an auditor. You can also record that Jones works at Perryridge and Downtown. However, you cannot record that Jones is a manager at Perryridge and an auditor at Downtown, and is not an auditor at Perryridge or a manager at Downtown.

You can split `works-on` into binary relationships by creating a new entity set as shown above. However, this design is not very natural.

---

### 2.4.4 Placement of Relationship Attributes

The cardinality ratio of a relationship affects where you put relationship attributes. You can put attributes of one-to-one or one-to-many relationship sets on one of the participating entity sets instead of the relationship set.

For example, suppose `depositor` is a one-to-many relationship set. One customer can have several accounts, and only one customer holds each account. The attribute `access-date` records when the customer last accessed that account. You can put `access-date` on the `account` entity set, as Figure 2.6 shows. Because each `account` connects to at most one `customer`, putting `access-date` on `account` means the same thing as putting it on `depositor`.

#### Figure 2.6: `access-date` as attribute of the `account` entity set

Figure 2.6 shows the `customer` entity set on the left, the `depositor` relationship set in the middle, and the `account` entity set on the right. To keep the diagram simple, it shows only `customer-name` for `customer` and `account-number` and `access-date` for `account`. Each line through `depositor` connects one customer to one account:

* `Johnson` connects to `A-101` (`24 May 1996`) and `A-201` (`17 June 1996`).
* `Smith` connects to `A-215` (`3 June 1996`).
* `Hayes` connects to `A-102` (`10 June 1996`).
* `Turner` connects to `A-305` (`28 May 1996`).
* `Jones` connects to `A-217` (`23 May 1996`).
* `Lindsay` connects to `A-222` (`24 June 1996`).

Follow these rules for attribute placement:

* **One-to-many relationship sets**: You can move relationship attributes only to the entity set on the "many" side of the relationship.
* **One-to-one relationship sets**: You can put the relationship attribute on either participating entity set.

Your choice between a relationship attribute and an entity attribute should reflect the business you model. A designer may keep `access-date` on `depositor` to show clearly that an access happens when a customer and an account interact.

For **many-to-many relationship sets**, attribute placement is clear. Suppose `depositor` is many-to-many: a customer can have one or more accounts, and one or more customers can hold an account. To record the date a specific customer last accessed a specific account, you must put `access-date` on the `depositor` relationship set. Do not put it on either entity set. If you put `access-date` on `account`, you cannot tell which customer made the latest access to a joint account.

In general, when the combination of participating entity sets determines an attribute, put that attribute on the many-to-many relationship set. Figure 2.7 shows `access-date` as an attribute of `depositor`.

#### Figure 2.7: `access-date` as attribute of the `depositor` relationship set

Figure 2.7 shows `customer(customer-name)` on the left, `depositor(access-date)` as a central oval, and `account(account-number)` on the right. To keep the diagram simple, it shows only some attributes of the two entity sets. Each entry in `depositor(access-date)` connects one customer to one account:

* `Johnson` — `24 May 1996` — `A-101`
* `Smith` — `3 June 1996` — `A-215`
* `Smith` — `21 June 1996` — `A-201`
* `Hayes` — `10 June 1996` — `A-102`
* `Johnson` — `17 June 1996` — `A-201`
* `Turner` — `28 May 1996` — `A-305`
* `Hayes` — `28 May 1996` — `A-305`
* `Lindsay` — `24 June 1996` — `A-222`
* `Jones` — `23 May 1996` — `A-217`
