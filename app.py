from flask import Flask, render_template
from flask_scss import Scss
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/page1")
def page1():
    return render_template("test_p1.html")

@app.route("/page2")
def page2():
    return render_template("test_p2.html")






if __name__ == "__main__":
    app.run(debug=True)