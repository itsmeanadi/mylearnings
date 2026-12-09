@app.route("/add_student" ,methods=["POST"])

def create():
    student = Student(name= "Anadi")
    course1 = Course(title="Python")
    course2 = Course(title="Machine Learning")

    student.courses.append(course1)
    student.courses.append(course2)

    db.session.add(student)
    db.session.commit()

    # Get course names
    course_names = [c.title for c in student.courses]

    return jsonify({
        "student": student.name,
        "courses": course_names
    })