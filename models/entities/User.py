from werkzeug.security import check_password_hash
from flask_login import UserMixin


class User(UserMixin):
    def __init__(self, idusuario, nombre, correo, clave, perfil) -> None:
        self.id = idusuario
        self.nombre = nombre
        self.correo = correo
        self.clave = clave
        self.perfil = perfil

    @classmethod
    def validarClave(cls, claveCifrada, clave):
        return check_password_hash(claveCifrada, clave)