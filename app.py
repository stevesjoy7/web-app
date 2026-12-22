from flask import Flask, render_template, request, redirect, url_for
import psycopg2
import os
app = Flask(__name__)
DATABASE_URL = os.environ.get("DATABASE_URL")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=['POST', 'GET'])
def login():
    mess = ''
    if request.method == 'POST':
        username = request.form['name']
        password = request.form['password']
        con = psycopg2.connect(DATABASE_URL)
        cursor = con.cursor()
        cursor.execute(
            "SELECT * from students WHERE name=%s AND password=%s", (username, password))
        user = cursor.fetchone()
        cursor.close()
        con.close()
        if user:
            return render_template("dashboard.html")
        else:
            mess = "Invalid User"

    return render_template("index.html", data=mess)


@app.route("/signup", methods=['POST', 'GET'])
def Signup():
    if request.method == 'POST':

        username = request.form['name']
        password = request.form['password']
        con = psycopg2.connect(DATABASE_URL)
        cursor = con.cursor()
        query = """
            INSERT INTO students (name, password)
            VALUES (%s, %s)
            """
        cursor.execute(query, (username, password))
        con.commit()
        con.close()
        return redirect(url_for('login'))

    return render_template("signup.html")


if __name__ == "__main__":
    app.run(debug=True)
