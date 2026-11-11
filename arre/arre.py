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

 @arreApp.route('/sUsuario/<int:id>', methods=['GET', 'POST'])
@login_required
def sUsuario(id):
    if current_user.perfil == 'A':
        nombre = request.form['nombre']
        correo = request.form['correo']
        perfil = request.form['perfil']
        acUsuario = db.connection.cursor()
        acUsuario.execute("UPDATE usuarios SET nombre=%s, correo=%s, perfil=%s WHERE id=%s", (nombre, correo, perfil, id))
        db.connection.commit()
        acUsuario.close()
        flash('Usuario actualizado exitosamente')
        return redirect(url_for('home'))
    return render_template('sUsuario.html')
    else:
        render_template('home.html')


@arreApp.route('/iUsuario/<int:id>', methods=['GET', 'POST'])
@login_required
def iUsuario(id):
    if current_user.perfil == 'A':
        nombre = request.form['nombre']
        correo = request.form['correo']
        perfil = request.form['perfil']
        clave = request.form['clave']
        claveCifrada = generate_password_hash(clave)
        regUsuario = db.connection.cursor()
        regUsuario.execute("INSERT INTO usuarios (nombre, correo, perfil, clave) VALUES (%s, %s, %s, %s)", (nombre, correo, perfil, claveCifrada))
        db.connection.commit()
        flash('Usuario insertado exitosamente')
        regUsuario.close()
        return redirect(url_for('home'))
    else:
        render_template('home.html')




@arreApp.route('/iUsuario/<int:id>', methods=['GET', 'POST'])
@login_required
def iUsuario(id):
    if current_user.perfil == 'A':
        deUsuario = db.connection.cursor()
        deUsuario.execute("DELETE FROM usuarios WHERE id=%s", (id,))
        db.connection.commit()
        deUsuario.close()
        flash('Usuario eliminado exitosamente')
        else:
            render_template('home.html')












