from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL
from config import Config

arreApp = Flask(__name__)
arreApp.config.from_object(Config['development'])
db = MySQL(arreApp)

@arreApp.route("/")
def home():
    return render_template('home.html')

@arreApp.route("/login", methods=["GET", "POST"])
def signin():
    if request.method == "POST":
        nombr

if __name__ == "__main__":
    app.run(debug=True)
