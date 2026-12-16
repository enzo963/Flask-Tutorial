from flask import Flask, request, render_template

app = Flask(__name__)


@app.route('/')
def home():
    courses = ["Python", "JavaScript", "Java", "C++", "Ruby", "Go", "Swift", "Kotlin"]

    student = {"Name" : "Enzo",
            "Age" : 20,
            "Courses" : "Flask",
            "City" : "New York"}

    return render_template("index.html", courses=courses, student=student)

if __name__ == "__main__":
    app.run(debug=True)