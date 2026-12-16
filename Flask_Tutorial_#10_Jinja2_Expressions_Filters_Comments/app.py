from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def Home():
    first_name = "Enzo"
    last_name = "Miller"
    lecture = "Flask"
    course = ["Python",
            "Flask",
            "FASTapi",
            "Django",
            "JavaScript"]
    
    city = "New York"
    price = 500    
    return render_template('index.html', first_name=first_name, last_name=last_name, course=course, city=city, price=price, lecture=lecture)

if __name__ == "__main__":
    app.run(debug=True)
