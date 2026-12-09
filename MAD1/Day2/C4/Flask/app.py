from flask import Flask, render_template

app = Flask(__name__)
students = [
    {"id": 1, "name": "Anadi", "marks": 85, "course": "Python"},
    {"id": 2, "name": "Rahul", "marks": 32, "course": "Flask"},
    {"id": 3, "name": "Priya", "marks": 91, "course": "ML"}
]
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/students')
def students():
    students = students.query.all()

    return render_template(
        'students.html',
        students=students
    )

if __name__ == '__main__':
    app.run(debug=True)