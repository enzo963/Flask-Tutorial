from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def home():
    is_logged_in = True  # Change this to True to simulate a logged-in user
    mark = 80
    return render_template("index.html", is_logged_in=is_logged_in, mark=mark)

if __name__ == "__main__":
    app.run(debug=True)




