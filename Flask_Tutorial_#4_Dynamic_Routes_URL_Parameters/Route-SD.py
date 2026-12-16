from flask import Flask 

app = Flask(__name__)


@app.route("/")
def home():
    return "Home Page"


@app.route("/user")
def user():
    return "This is the user page."


@app.route("/users/<name>")
def users(name):
    return f"Hello, {name}!"


@app.route("/student/<name>/<course>")
def student(name, course):
    return f"{name} is lerning {course} course."


if __name__ == "__main__":
    app.run(debug=True)


