import os
import csv
from datetime import datetime
from io import BytesIO
from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from flask_mysqldb import MySQL
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_mail import Mail, Message
from werkzeug.security import generate_password_hash
from werkzeug.utils import secure_filename
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from config import config
from models.entities.User import User
from models.ModelUser import ModelUser

arreApp = Flask(__name__)
arreApp.config.from_object(config['development'])
arreApp.config['UPLOAD_FOLDER'] = os.path.join('static', 'img')

db = MySQL(arreApp)
mail = Mail(arreApp)
adminUsuarios = LoginManager(arreApp)
adminUsuarios.login_view = 'home'


@adminUsuarios.user_loader
def agregarUsuario(idusuario):
    return ModelUser.get_by_id(db, idusuario)


def obtenerProductos():
    cur = db.connection.cursor()
    cur.execute("SELECT * FROM producto ORDER BY idproducto DESC")
    productos = cur.fetchall()
    cur.close()
    return productos


@arreApp.route("/")
def home():
    producto = obtenerProductos()
    return render_template('home.html', producto=producto)


@arreApp.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        nombre = request.form['nombre']
        correo = request.form['correo']
        clave = request.form['clave']
        claveCifrada = generate_password_hash(clave)
        regUsuario = db.connection.cursor()
        try:
            regUsuario.execute(
                "INSERT INTO usuario (nombre, correo, clave, perfil) VALUES (%s, %s, %s, %s)",
                (nombre, correo, claveCifrada, 'U')
            )
            db.connection.commit()
            try:
                mensaje = Message(
                    subject='Bienvenido a ARRE - Joyería Contemporánea',
                    recipients=[correo]
                )
                mensaje.html = f"""
                <div style="font-family: Arial, sans-serif; max-width: 600px; margin: auto; border: 1px solid #e5e5e5;">
                    <div style="background-color: #151313; padding: 24px; text-align: center;">
                        <h1 style="color: #e5c991; margin: 0; letter-spacing: 4px;">ARRE</h1>
                    </div>
                    <div style="padding: 28px; color: #151313;">
                        <h2>¡Hola, {nombre}!</h2>
                        <p>Gracias por registrarte en <strong>ARRE</strong>. Tu cuenta se ha creado correctamente.</p>
                        <p>Ya puedes iniciar sesión con tu correo <strong>{correo}</strong> para explorar nuestras colecciones para dama y caballero.</p>
                    </div>
                </div>
                """
                mail.send(mensaje)
            except Exception:
                pass
            flash('Cuenta creada exitosamente.', 'success')
        except Exception:
            db.connection.rollback()
            flash('El correo ya se encuentra registrado.', 'danger')
        finally:
            regUsuario.close()
    return redirect(url_for('home'))


@arreApp.route('/signin', methods=['GET', 'POST'])
def signin():
    if request.method == 'POST':
        usuario = User(0, None, request.form['correo'], request.form['clave'], None)
        usuarioAutenticado = ModelUser.signin(db, usuario)
        if usuarioAutenticado is not None:
            if usuarioAutenticado.clave:
                login_user(usuarioAutenticado)
                if usuarioAutenticado.perfil == 'A':
                    return redirect(url_for('admin_home'))
                else:
                    return redirect(url_for('user_home'))
            else:
                flash('Contraseña incorrecta.', 'danger')
        else:
            flash('Usuario no encontrado.', 'danger')
    return redirect(url_for('home'))


@arreApp.route('/signout')
@login_required
def signout():
    logout_user()
    return redirect(url_for('home'))


@arreApp.route('/admin')
@login_required
def admin_home():
    if current_user.perfil != 'A':
        return redirect(url_for('user_home'))
    producto = obtenerProductos()
    cur = db.connection.cursor()
    cur.execute("SELECT COUNT(*) FROM usuario")
    total_usuarios = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM producto")
    total_productos = cur.fetchone()[0]
    cur.close()
    return render_template(
        'home_admin.html',
        producto=producto,
        total_usuarios=total_usuarios,
        total_productos=total_productos
    )


@arreApp.route('/user')
@login_required
def user_home():
    producto = obtenerProductos()
    return render_template('home_user.html', producto=producto)


@arreApp.route('/sUsuario', methods=['GET', 'POST'])
@login_required
def sUsuario():
    if current_user.perfil != 'A':
        return redirect(url_for('home'))
    cur = db.connection.cursor()
    cur.execute("SELECT * FROM usuario ORDER BY idusuario ASC")
    usuarios = cur.fetchall()
    cur.close()
    return render_template('users.html', usuarios=usuarios)


@arreApp.route('/iUsuario', methods=['POST'])
@login_required
def iUsuario():
    if current_user.perfil == 'A':
        nombre = request.form['nombre']
        correo = request.form['correo']
        perfil = request.form['perfil']
        claveCifrada = generate_password_hash(request.form['clave'])
        regUsuario = db.connection.cursor()
        try:
            regUsuario.execute(
                "INSERT INTO usuario (nombre, correo, clave, perfil) VALUES (%s, %s, %s, %s)",
                (nombre, correo, claveCifrada, perfil)
            )
            db.connection.commit()
            flash('Usuario registrado.', 'success')
        except Exception:
            db.connection.rollback()
            flash('Error al registrar usuario.', 'danger')
        finally:
            regUsuario.close()
    return redirect(url_for('sUsuario'))


@arreApp.route('/uUsuario/<int:idusuario>', methods=['POST'])
@login_required
def uUsuario(idusuario):
    if current_user.perfil == 'A':
        nombre = request.form['nombre']
        correo = request.form['correo']
        perfil = request.form['perfil']
        clave = request.form.get('clave', '').strip()
        acUsuario = db.connection.cursor()
        if clave:
            acUsuario.execute(
                "UPDATE usuario SET nombre=%s, correo=%s, perfil=%s, clave=%s WHERE idusuario=%s",
                (nombre, correo, perfil, generate_password_hash(clave), idusuario)
            )
        else:
            acUsuario.execute(
                "UPDATE usuario SET nombre=%s, correo=%s, perfil=%s WHERE idusuario=%s",
                (nombre, correo, perfil, idusuario)
            )
        db.connection.commit()
        acUsuario.close()
        flash('Usuario actualizado.', 'success')
    return redirect(url_for('sUsuario'))


@arreApp.route('/dUsuario/<int:idusuario>', methods=['POST', 'GET'])
@login_required
def dUsuario(idusuario):
    if current_user.perfil == 'A':
        deUsuario = db.connection.cursor()
        deUsuario.execute("DELETE FROM usuario WHERE idusuario=%s", (idusuario,))
        db.connection.commit()
        deUsuario.close()
        flash('Usuario eliminado.', 'success')
    return redirect(url_for('sUsuario'))


@arreApp.route('/sProducto', methods=['GET'])
@login_required
def sProducto():
    if current_user.perfil != 'A':
        return redirect(url_for('home'))
    return render_template('producto.html', productos=obtenerProductos())


@arreApp.route('/iProducto', methods=['POST'])
@login_required
def iProducto():
    if current_user.perfil == 'A':
        nombre = request.form['nombre']
        tipo = request.form['tipo']
        precio = float(request.form['precio'])
        stock = float(request.form['stock'])
        descripcion = request.form['descripcion']
        archivo = request.files.get('imagen')
        nombre_imagen = 'default.jpg'
        if archivo and archivo.filename != '':
            nombre_imagen = secure_filename(archivo.filename)
            os.makedirs(arreApp.config['UPLOAD_FOLDER'], exist_ok=True)
            archivo.save(os.path.join(arreApp.config['UPLOAD_FOLDER'], nombre_imagen))
        cur = db.connection.cursor()
        cur.execute(
            "INSERT INTO producto (nombre, tipo, precio, stock, descripcion, imagen, idusuario) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            (nombre, tipo, precio, stock, descripcion, nombre_imagen, current_user.id)
        )
        db.connection.commit()
        cur.close()
        flash('Joya registrada.', 'success')
    return redirect(url_for('sProducto'))


@arreApp.route('/uProducto/<int:idproducto>', methods=['POST'])
@login_required
def uProducto(idproducto):
    if current_user.perfil == 'A':
        nombre = request.form['nombre']
        tipo = request.form['tipo']
        precio = float(request.form['precio'])
        stock = float(request.form['stock'])
        descripcion = request.form['descripcion']
        archivo = request.files.get('imagen')
        cur = db.connection.cursor()
        if archivo and archivo.filename != '':
            nombre_imagen = secure_filename(archivo.filename)
            os.makedirs(arreApp.config['UPLOAD_FOLDER'], exist_ok=True)
            archivo.save(os.path.join(arreApp.config['UPLOAD_FOLDER'], nombre_imagen))
            cur.execute(
                "UPDATE producto SET nombre=%s, tipo=%s, precio=%s, stock=%s, descripcion=%s, imagen=%s WHERE idproducto=%s",
                (nombre, tipo, precio, stock, descripcion, nombre_imagen, idproducto)
            )
        else:
            cur.execute(
                "UPDATE producto SET nombre=%s, tipo=%s, precio=%s, stock=%s, descripcion=%s WHERE idproducto=%s",
                (nombre, tipo, precio, stock, descripcion, idproducto)
            )
        db.connection.commit()
        cur.close()
        flash('Joya actualizada.', 'success')
    return redirect(url_for('sProducto'))


@arreApp.route('/dProducto/<int:idproducto>', methods=['POST', 'GET'])
@login_required
def dProducto(idproducto):
    if current_user.perfil == 'A':
        cur = db.connection.cursor()
        cur.execute("DELETE FROM producto WHERE idproducto=%s", (idproducto,))
        db.connection.commit()
        cur.close()
        flash('Joya eliminada.', 'success')
    return redirect(url_for('sProducto'))


@arreApp.route('/cargarCSV', methods=['POST'])
@login_required
def cargarCSV():
    if current_user.perfil == 'A':
        archivo = request.files.get('archivo_csv')
        if archivo and archivo.filename.endswith('.csv'):
            contenido = archivo.read().decode('utf-8').splitlines()
            lector = csv.DictReader(contenido)
            cur = db.connection.cursor()
            for fila in lector:
                cur.execute(
                    "INSERT INTO producto (nombre, tipo, precio, stock, descripcion, imagen, idusuario) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                    (
                        fila['nombre'],
                        fila['tipo'],
                        float(fila['precio']),
                        float(fila['stock']),
                        fila['descripcion'],
                        fila.get('imagen', 'default.jpg'),
                        current_user.id
                    )
                )
            db.connection.commit()
            cur.close()
            flash('Catálogo importado desde CSV.', 'success')
        else:
            flash('Selecciona un archivo CSV válido.', 'danger')
    return redirect(url_for('sProducto'))


@arreApp.route('/pdfUsuarios')
@login_required
def pdfUsuarios():
    if current_user.perfil != 'A':
        return redirect(url_for('home'))
    cur = db.connection.cursor()
    cur.execute("SELECT idusuario, nombre, correo, perfil FROM usuario ORDER BY idusuario ASC")
    usuarios = cur.fetchall()
    cur.close()

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    pdf.setTitle("Reporte de Usuarios - ARRE")
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 750, "ARRE - Reporte de Usuarios")
    pdf.setFont("Helvetica", 10)
    pdf.drawString(50, 730, f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    pdf.line(50, 720, 560, 720)

    y = 695
    pdf.setFont("Helvetica-Bold", 10)
    pdf.drawString(50, y, "ID")
    pdf.drawString(95, y, "Nombre")
    pdf.drawString(285, y, "Correo")
    pdf.drawString(480, y, "Perfil")
    y -= 18

    pdf.setFont("Helvetica", 10)
    for u in usuarios:
        if y < 60:
            pdf.showPage()
            y = 750
            pdf.setFont("Helvetica", 10)
        pdf.drawString(50, y, f"#{u[0]}")
        pdf.drawString(95, y, str(u[1])[:30])
        pdf.drawString(285, y, str(u[2])[:32])
        pdf.drawString(480, y, "Admin" if u[3] == 'A' else "Cliente")
        y -= 18

    pdf.save()
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name="usuarios_arre.pdf", mimetype="application/pdf")


@arreApp.route('/pdfProductos')
@login_required
def pdfProductos():
    if current_user.perfil != 'A':
        return redirect(url_for('home'))
    productos = obtenerProductos()

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    pdf.setTitle("Inventario de Joyería - ARRE")
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 750, "ARRE - Inventario de Joyería")
    pdf.setFont("Helvetica", 10)
    pdf.drawString(50, 730, f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    pdf.line(50, 720, 560, 720)

    y = 695
    pdf.setFont("Helvetica-Bold", 10)
    pdf.drawString(50, y, "ID")
    pdf.drawString(90, y, "Pieza")
    pdf.drawString(290, y, "Colección")
    pdf.drawString(395, y, "Precio")
    pdf.drawString(495, y, "Stock")
    y -= 18

    pdf.setFont("Helvetica", 10)
    for p in productos:
        if y < 60:
            pdf.showPage()
            y = 750
            pdf.setFont("Helvetica", 10)
        pdf.drawString(50, y, f"#{p[0]}")
        pdf.drawString(90, y, str(p[1])[:34])
        pdf.drawString(290, y, str(p[2]))
        pdf.drawString(395, y, f"${p[3]:,.2f}")
        pdf.drawString(495, y, str(int(p[4])))
        y -= 18

    pdf.save()
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name="joyeria_arre.pdf", mimetype="application/pdf")


if __name__ == "__main__":
    arreApp.run(port=5000, debug=True)



