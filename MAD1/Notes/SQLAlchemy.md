# SQLAlchemy Models & Relationships

*Python Development \| Flask-SQLAlchemy*

## 1. Introduction to SQLAlchemy

SQLAlchemy is a Python ORM (Object Relational Mapper) that allows
developers to interact with databases using Python objects instead of
writing raw SQL queries.

**Basic mapping:** 1. Database table → Python class (Model) 2. Database
row → Python object 3. Database column → Class attribute 4. Foreign Key
→ Database-level connection between tables 5. Session → Manages database
operations and transactions

## 2. Database Configuration

``` python
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///college.db"

db = SQLAlchemy(app)

with app.app_context():
    db.create_all()
```

-   `Flask()` creates the application.
-   `SQLAlchemy(app)` initializes Flask-SQLAlchemy.
-   `SQLALCHEMY_DATABASE_URI` specifies the database location.
-   `db.create_all()` creates missing tables for the defined models.

> Note: `create_all()` does not update existing tables when models
> change. Use migrations for schema changes.

## 3. Models, Columns and Constraints

A **Model** represents a database table. Its columns represent the
table's attributes.

``` python
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    age = db.Column(db.Integer)
```

### Common column types

  Type               Purpose
  ------------------ -----------------------------------
  `db.Integer`       Whole numbers
  `db.String(100)`   Text with a maximum length of 100
  `db.Text`          Longer text
  `db.Float`         Decimal values
  `db.Boolean`       True/False values
  `db.DateTime`      Date and time

### Constraints

1.  `primary_key=True` --- uniquely identifies each row.
2.  `nullable=False` --- value cannot be NULL.
3.  `unique=True` --- duplicate values are not allowed.
4.  `default=value` --- supplies a default value when one is not
    provided.

## 4. Database Sessions

A Session manages communication between Python objects and the database.
It is used to insert, update, delete and retrieve records.

``` python
# Add one record
db.session.add(student)

# Add multiple records
db.session.add_all([student1, student2])

# Save the transaction
db.session.commit()

# Delete a record
db.session.delete(student)

# Undo a failed/uncommitted transaction
db.session.rollback()

# Send pending changes to the database without committing
db.session.flush()
```

## 5. One-to-Many Relationship

A **One-to-Many** relationship means one record in a table can be
associated with multiple records in another table.

**Example:** One Author can write many Books, but each Book belongs to
one Author.

``` text
       AUTHOR
    ------------
    id (PK)
    name
         |
         | 1
         |
         | Many
         |
        BOOK
    ------------
    id (PK)
    title
    author_id (FK)
```

### Implementation

``` python
class Author(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

    books = db.relationship(
        "Book",
        back_populates="author"
    )


class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))

    author_id = db.Column(
        db.Integer,
        db.ForeignKey("author.id")
    )

    author = db.relationship(
        "Author",
        back_populates="books"
    )
```

**Important concepts:** 1. `ForeignKey("author.id")` connects
`Book.author_id` to `Author.id`. 2. `relationship()` creates a
Python-level relationship between model objects; it does not itself
create a database column. 3. `back_populates` connects the relationship
attributes on both sides. 4. `author.books` accesses all books of an
author. 5. `book.author` accesses the author of a book.

## 6. Many-to-Many Relationship

A **Many-to-Many** relationship means multiple records in one table can
be associated with multiple records in another table.

**Example:** - One Student can enroll in multiple Courses. - One Course
can have multiple Students.

An additional **association table** connects both tables.

``` text
      STUDENT              COURSE
    ------------         ------------
    id (PK)              id (PK)
    name                 title
         \                /
          \              /
        STUDENT_COURSE
        ----------------
        student_id (FK)
        course_id (FK)
```

### Implementation

First, create the association table:

``` python
student_course = db.Table(
    "student_course",
    db.Column(
        "student_id",
        db.Integer,
        db.ForeignKey("student.id")
    ),
    db.Column(
        "course_id",
        db.Integer,
        db.ForeignKey("course.id")
    )
)
```

Then define the models:

``` python
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

    courses = db.relationship(
        "Course",
        secondary=student_course,
        back_populates="students"
    )


class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))

    students = db.relationship(
        "Student",
        secondary=student_course,
        back_populates="courses"
    )
```

**Important concepts:** 1. Association table connects the two tables. 2.
`secondary=student_course` tells SQLAlchemy to use that association
table. 3. `back_populates` connects both relationship attributes. 4.
`student.courses` accesses all courses of a student. 5.
`course.students` accesses all students enrolled in a course.

## 7. SQLAlchemy Queries

The following examples use modern Flask-SQLAlchemy query syntax.

### A. Insert records

``` python
student = Student(name="Anadi")
db.session.add(student)
db.session.commit()
```

### B. Fetch records

``` python
# Fetch all records
students = db.session.execute(
    db.select(Student)
).scalars().all()

# Fetch by primary key
student = db.session.get(Student, 1)

# Fetch the first matching record
student = db.session.execute(
    db.select(Student)
).scalars().first()

# Fetch one matching record or None
student = db.session.execute(
    db.select(Student).where(Student.id == 1)
).scalar_one_or_none()
```

### C. Filter records

``` python
# Equal to
db.select(Student).where(Student.name == "Anadi")

# Not equal to
db.select(Student).where(Student.name != "Anadi")

# Greater than / less than
db.select(Student).where(Student.age > 18)
db.select(Student).where(Student.age < 30)

# Multiple conditions (AND)
db.select(Student).where(
    Student.age > 18,
    Student.name == "Anadi"
)

# OR condition
from sqlalchemy import or_

db.select(Student).where(
    or_(Student.age < 18, Student.age > 60)
)

# IN condition
db.select(Student).where(
    Student.city.in_(["Indore", "Bhopal"])
)

# Pattern matching
db.select(Student).where(Student.name.like("A%"))

# NULL values
db.select(Student).where(Student.email.is_(None))
```

### D. Sorting and limiting

``` python
# Ascending order
db.select(Student).order_by(Student.name)

# Descending order
db.select(Student).order_by(Student.name.desc())

# Limit results
db.select(Student).limit(5)

# Skip the first 5 results
db.select(Student).offset(5)
```

### E. Update records

``` python
student = db.session.get(Student, 1)

student.name = "Rahul"

db.session.commit()
```

### F. Delete records

``` python
student = db.session.get(Student, 1)

db.session.delete(student)
db.session.commit()
```

## 8. JOIN Operations

A JOIN combines data from related tables in a query.

### Inner JOIN

``` python
books = db.session.execute(
    db.select(Book).join(Book.author)
).scalars().all()
```

### JOIN with filter

``` python
books = db.session.execute(
    db.select(Book)
    .join(Book.author)
    .where(Author.name == "Robert")
).scalars().all()
```

### Left Outer JOIN

``` python
authors = db.session.execute(
    db.select(Author).outerjoin(Author.books)
).scalars().all()
```

### Many-to-Many JOIN

``` python
students = db.session.execute(
    db.select(Student)
    .join(Student.courses)
    .where(Course.title == "Python")
).scalars().all()
```

## 9. Creating Related Records

### One-to-Many

``` python
author = Author(name="Robert")

book1 = Book(title="Python Basics", author=author)
book2 = Book(title="Advanced Python", author=author)

db.session.add(author)
db.session.commit()
```

The `author=author` assignment establishes the relationship. SQLAlchemy
sets the Foreign Key when the objects are persisted.

### Many-to-Many

``` python
student = Student(name="Anadi")

course1 = Course(title="Python")
course2 = Course(title="Machine Learning")

student.courses.append(course1)
student.courses.append(course2)

db.session.add(student)
db.session.commit()
```

You can also access related objects:

``` python
# All books written by an author
author.books

# Author of a book
book.author.name

# All courses of a student
student.courses

# All students in a course
course.students
```

## 10. SQLAlchemy in Flask Routes

Flask routes allow clients to interact with the database through HTTP
requests.

### Example: Create a Student and Related Courses

``` python
from flask import jsonify

@app.route("/add_student", methods=["POST"])
def create():
    student = Student(name="Anadi")

    course1 = Course(title="Python")
    course2 = Course(title="Machine Learning")

    student.courses.append(course1)
    student.courses.append(course2)

    db.session.add(student)
    db.session.commit()

    course_names = [c.title for c in student.courses]

    return jsonify({
        "student": student.name,
        "courses": course_names
    })
```

**Working:** 1. Flask receives a POST request. 2. A Student object is
created. 3. Two Course objects are created. 4. Courses are associated
with the student. 5. `db.session.add()` adds the student to the session.
6. `db.session.commit()` saves the transaction. 7. `student.courses`
retrieves the related courses. 8. `jsonify()` returns the response as
JSON.

In a real API, accept and validate request data rather than hardcoding
names. Handle database errors and call `db.session.rollback()` if a
transaction fails.

## 11. Quick Revision --- Important Syntax

  Operation                 SQLAlchemy syntax
  ------------------------- -----------------------------
  Create model              `class User(db.Model)`
  Define column             `db.Column()`
  Primary key               `primary_key=True`
  Foreign key               `db.ForeignKey()`
  Relationship              `db.relationship()`
  Add record                `db.session.add()`
  Save changes              `db.session.commit()`
  Fetch all                 `.scalars().all()`
  Fetch by ID               `db.session.get(Model, id)`
  Filter                    `.where()`
  Join                      `.join()`
  Update                    `obj.column = value`
  Delete                    `db.session.delete()`
  Add related object        `.append()`
  Undo failed transaction   `db.session.rollback()`

## 12. Important Differences

### One-to-Many vs Many-to-Many

-   **One-to-Many:** One record is associated with multiple records in
    another table. The Foreign Key is stored in the child table.
-   **Many-to-Many:** Multiple records from both tables can be
    associated. An association table stores the Foreign Keys.

### ForeignKey vs relationship

-   `ForeignKey()` creates a database-level connection between tables.
-   `relationship()` creates a Python-level connection between model
    objects.

### add() vs commit()

-   `add()` places an object in the session.
-   `commit()` saves the transaction to the database.

### where() vs join()

-   `where()` filters records based on conditions.
-   `join()` joins related tables in a query.

------------------------------------------------------------------------

## Final Revision Checklist

-   [ ] Configure Flask-SQLAlchemy.
-   [ ] Define models using `db.Model`.
-   [ ] Understand column types and constraints.
-   [ ] Create and manage database sessions.
-   [ ] Define one-to-many relationships using Foreign Keys and
    `back_populates`.
-   [ ] Define many-to-many relationships using an association table and
    `secondary`.
-   [ ] Insert, fetch, filter, update and delete records.
-   [ ] Query related objects and perform JOIN operations.
-   [ ] Create related records and query them inside Flask routes.

**Practice tip:** Write the Author--Book and Student--Course models from
memory once. If you can implement both without looking at the notes,
you've understood the core of SQLAlchemy models and relationships.
