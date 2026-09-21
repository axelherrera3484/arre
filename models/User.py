from workalendar. security import check_password_hash
from flask_login import UserMixin

class User(UserMixin):
    def __init__(self, id, nombre, clave, correo, perfil) -> None:
        self.id = id
        self.nombre = nombre
        self.clave = clave
        self.correo = correo
        self.perfil = perfil

    @classmethod
    def validarClave(self, claveCifrada, clave):
        return check_password_hash(claveCifrada, clave)