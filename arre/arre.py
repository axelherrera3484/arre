from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL 
from flask_login import LoginManager, login_user, login_required, current_user
from config import Config
from werkzeug.security import generate_password_hash

arreApp = Flask(__name__)
arreApp.config.from_object(Config['development'])
db = MySQL(arreApp)

@arreApp.route("/")
def home():
    return render_template('home.html')

@arreApp.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        nombre = request.form['nombre']
        correo = request.form['correo']
        clave = request.form['clave']
        claveCifrada = generate_password_hash(clave)
        regUsuario = db.connection.cursor ()
        regUsuario.execute("INSERT INTO usuarios (nombre,correo,clave) VALUES (%s,%s, %s)", (nombre, correo, claveCifrada))
        db.connection.commit()
        regUsuario.close()
    return redirect(url_for (home))    

if __name__ == "__main__":
    arreApp.run(port=5000)
 