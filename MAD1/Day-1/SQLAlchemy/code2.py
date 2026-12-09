from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///college.db"

db = SQLAlchemy(app)

class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    students = db.relationship(
        "Student",
        back_populates="department"
    )


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    department_id = db.Column(db.Integer, db.ForeignKey("department.id"))

    department = db.relationship(
        "Department",
        back_populates="students"
    )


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