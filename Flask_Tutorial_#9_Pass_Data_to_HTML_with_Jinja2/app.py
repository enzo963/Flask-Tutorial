from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def Home():
    name = "Enzo"
    course = "Flask"
    city = "New York"
    age = 22    
    return render_template('index.html', name=name, course=course, city=city, age=age)

if __name__ == "__main__":
    app.run(debug=True)
