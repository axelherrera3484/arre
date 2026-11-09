from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL 
from flask_login import LoginManager, login_user, login_required, current_user
from config import Config
from werkzeug.security import generate_password_hash
from models.User import User
from models.ModerUser import ModerUser

arreApp = Flask(__name__)
arreApp.config.from_object(Config['development'])
db = MySQL(arreApp)
adminUsuarios = LoginManager(arreApp)

@adminUsuarios.user_loader
def agregarUsuario(id):
    return ModerUser.get_by_id(db, id)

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

@arreApp.route('/signin', methods=['GET', 'POST'])
def signin():
    if request.method == 'POST':
        usuario = User(0, None, request.form['correo'], request.form['clave'], None)
        usuarioAutenticado = ModerUser.singin(db, usuario)
        if usuarioAutenticado is not None:
            if usuarioAutenticado.clave:
                login_user(usuarioAutenticado)
                if usuarioAutenticado.perfil == 'A':
                    return render_template('admin.html')
                else:
                    return render_template('user.html')
            else:
                flash('Contraseña incorrecta')
                redirect(url_for('home'))
        else:
            flash('Usuario no encontrado')
            redirect(url_for('home'))
    else:
        render_template('home.html')

if __name__ == "__main__":
    arreApp.run(port=5000)

 @arreApp.route('/sUsuario', methods=['GET', 'POST'])
@login_required
def sUsuario():
    if current_user.is_authenticated:
        if request.method == 'POST':
            nombre = request.form['nombre']
            correo = request.form['correo']
            clave = request.form['clave']
            claveCifrada = generate_password_hash(clave)
            regUsuario = db.connection.cursor()
        regUsuario.execute("INSERT INTO usuarios (nombre, correo, clave) VALUES (%s, %s, %s)", (nombre, correo, claveCifrada))
        db.connection.commit()
        regUsuario.close()
        flash('Usuario registrado exitosamente')
        return redirect(url_for('home'))
    return render_template('sUsuario.html')