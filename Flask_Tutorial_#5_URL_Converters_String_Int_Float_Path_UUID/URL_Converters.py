from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Home Page"


@app.route("/user/<username>")
def user(name):
    return f"User ID: {name}"

@app.route("/price/<float:amount>")
def amount(amount):
    return f"Price: {amount}"


@app.route("/files/<path>:<file_path>")
def files(path):
    return f"File path : {path}"


if __name__ == "__main__":
    app.run(debug=True)



