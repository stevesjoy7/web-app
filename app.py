from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=['POST', 'GET'])
def login():
    mess = ''
    if request.method == 'POST':
        username = request.form['name']
        password = request.form['password']
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1234",
            database="students_login"
        )
        cursor = con.cursor()
        cursor.execute(
            "SELECT * from students WHERE name=%s AND password=%s", (username, password))
        user = cursor.fetchone()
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
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1234",
            database="students_login"
        )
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


app.run(debug=True)
