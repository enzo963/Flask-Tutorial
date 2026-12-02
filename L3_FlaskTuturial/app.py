from flask import Flask 

app = Flask(__name__)


@app.route("/")
def home():
    return "Home Page"

@app.route("/about")
def about():
    return "This is the about page."

@app.route("/content")

def content():
    return "This is the content page."

if __name__ == "__main__":
    app.run(debug=True)

