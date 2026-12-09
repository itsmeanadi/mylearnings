# Relational Schema and ER Diagrams

**Python Development — Core | 45-minute module**

Goal: Design clean 3NF relational tables with explicit foreign keys before writing SQL or ORM code.

## 1. Entities, attributes and cardinality

- **Entity:** Something we store information about, usually represented by a table (Student, Course).
- **Attribute:** A property of an entity, represented by a column (name, email).
- **Instance:** One record or row.
- **Relational schema:** Blueprint of tables, columns, keys and constraints.
- **ER diagram:** Visual representation of entities and their relationships.

| Cardinality | Meaning | Example |
|---|---|---|
| 1:1 | At most one on each side | User and Profile |
| 1:N | One parent can have many children | Department and Employee |
| M:N | Many on both sides | Student and Course |

Ask both directions: Can one A have many B? Can one B have many A?

## 2. Primary and foreign keys

- **Primary key (PK):** Uniquely identifies a row; unique and not NULL.
- **Foreign key (FK):** References a key in another table, usually its primary key. Maintains referential integrity.
- **Composite primary key:** Two or more columns together uniquely identify a row.

### 1:N example

```text
Teacher(teacher_id PK, name)
Student(student_id PK, name, teacher_id FK → Teacher.teacher_id)

Teacher 1 ───── N Student
```

**Golden rule:** FK hamesha many side par rakho for a 1:N relationship.

### M:N example

```text
Teacher(teacher_id PK, name)
Student(student_id PK, name)
Teacher_Student(teacher_id FK → Teacher.teacher_id,
                student_id FK → Student.student_id)
PK of Teacher_Student: (teacher_id, student_id)

Teacher 1 ─── N Teacher_Student N ─── 1 Student
```

A junction table converts M:N into two 1:N relationships. The composite PK prevents duplicate pairs. A separate ID with a unique pair constraint is also possible when appropriate.

For 1:1, use an FK with a UNIQUE constraint; use NOT NULL when participation is mandatory.

### Practical e-commerce schema

```text
Customers(customer_id PK, name, phone)
Orders(order_id PK, customer_id FK → Customers.customer_id, order_date)
Products(product_id PK, product_name, price)
Order_Items(order_id FK → Orders.order_id,
            product_id FK → Products.product_id, quantity)
PK of Order_Items: (order_id, product_id)
```

Assumption: one row per product per order. Purchased quantity belongs to Order_Items, not Products, because it depends on both order and product. Stock quantity is a different attribute.

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--o{ ORDER_ITEMS : contains
    PRODUCTS ||--o{ ORDER_ITEMS : appears_in
    CUSTOMERS {
        int customer_id PK
        string name
        string phone
    }
    ORDERS {
        int order_id PK
        int customer_id FK
        date order_date
    }
    PRODUCTS {
        int product_id PK
        string product_name
        decimal price
    }
    ORDER_ITEMS {
        int order_id PK, FK
        int product_id PK, FK
        int quantity
    }
```

`||` means exactly one; `o{` means zero or many. Mermaid-compatible editors render this diagram.

## 3. Normalization (1NF–3NF)

Normalization reduces unnecessary duplication and update inconsistencies. Har information ko uski correct jagah par store karo.

### 1NF — Atomic values, no repeating groups

Wrong:

| employee_id | skills |
|---|---|
| 1 | Python, Java |
| 2 | SQL, Python |

Correct (1NF):

| employee_id | skill |
|---|---|
| 1 | Python |
| 1 | Java |
| 2 | SQL |
| 2 | Python |

Composite PK: (employee_id, skill). One value per cell; no skill1, skill2, skill3 repeating columns.

### 2NF — No partial dependency

Must satisfy 1NF. Every non-key attribute must depend on the whole candidate key, not just part of it.

| employee_id | skill_id | employee_name | skill_level |
|---|---|---|---|
| 1 | 101 | Aman | Advanced |
| 1 | 102 | Aman | Beginner |
| 2 | 101 | Riya | Beginner |

Composite PK: (employee_id, skill_id).

- employee_id → employee_name: partial dependency (wrong here).
- (employee_id, skill_id) → skill_level: full dependency (correct).

Fix:

```text
Employees(employee_id PK, employee_name)
Skills(skill_id PK, skill_name)
Employee_Skills(employee_id FK → Employees.employee_id,
                skill_id FK → Skills.skill_id, skill_level)
PK of Employee_Skills: (employee_id, skill_id)
```

### 3NF — No transitive dependency

Must satisfy 2NF. In our simple schemas, non-key attributes should not depend on other non-key attributes.

Wrong:

```text
Employees(employee_id PK, name, dept_id, dept_name)
employee_id → dept_id → dept_name
```

Department name depends on dept_id, not directly on the employee key. Updating a department name would require changing multiple rows.

Fix:

```text
Departments(dept_id PK, dept_name)
Employees(employee_id PK, name, dept_id FK → Departments.dept_id)
Departments 1 ───── N Employees
```

Assuming each employee belongs to one department, no junction table is needed.

## 4. Revision cheat sheet

| Concept | Rule |
|---|---|
| PK | Unique row identifier |
| FK | Reference another table's key |
| 1:N | FK on many side |
| M:N | Junction table with both FKs |
| 1NF | One atomic value per cell; no repeating groups |
| 2NF | No partial dependency |
| 3NF | No transitive dependency in these simple schemas |

Memory trick: Non-key attributes should depend on the key, the whole key, and nothing but the key (practical mnemonic for these examples).

Before writing SQL/ORM code: identify entities, choose attributes and keys, determine cardinalities, place FKs, resolve M:N relationships, check 1NF–3NF, and draw the ER diagram.

## 5. Final completion test — Resource Booking System

**Attempt independently; solution intentionally withheld.**

Requirements:
- Users have ID, name and email.
- Resources have ID, name and type (meeting room, projector, laptop).
- A user can book multiple resources.
- A resource can be booked by multiple users at different times.
- Each booking belongs to exactly one user and one resource.
- Store start time, end time and status for each booking.
- The same user can book the same resource again at a different time.

Design a 3NF relational schema with table names, attributes, PKs, explicit FK targets and cardinalities. Consider whether the same pair of IDs can uniquely identify every booking.

```text
TableName:
    attribute (PK)
    attribute
    attribute (FK → Table.column)

Relationships:
    Table A → Table B : ?
```

### Progress

- [x] Entities, attributes and cardinality
- [x] Primary keys, foreign keys and junction tables
- [x] Normalization 1NF–3NF
- [ ] Final users/resources/bookings ER schema
