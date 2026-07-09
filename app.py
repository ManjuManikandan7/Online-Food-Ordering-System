from flask import Flask, render_template, request, redirect
from database import execute_query

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        query = "INSERT INTO users(name, email, password) VALUES(%s, %s, %s)"
        values = (name, email, password)

        execute_query(query, values)

        return redirect("/login")

    return render_template("register.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/menu")
def menu():
    return render_template("menu.html")

if __name__ == "__main__":
    app.run(debug=True)

from database import fetch_data

@app.route("/menu")
def menu():
    query = "SELECT * FROM food_items"
    foods = fetch_data(query)
    return render_template("menu.html", foods=foods)