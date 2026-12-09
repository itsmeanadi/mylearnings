from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/students')
def students():

    names = ["Anadi","Daksh"]
    age = 21

    return render_template(
        'students.html',
        names=names,
        age=age
    )

if __name__ == '__main__':
    app.run(debug=True)