from models.entities.User import User


class ModelUser:
    @classmethod
    def signin(cls, db, usuario):
        try:
            selUsuario = db.connection.cursor()
            selUsuario.execute("SELECT * FROM usuario WHERE correo = %s", (usuario.correo,))
            u = selUsuario.fetchone()
            selUsuario.close()
            if u is not None:
                return User(u[0], u[1], u[2], User.validarClave(u[3], usuario.clave), u[4])
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def get_by_id(cls, db, idusuario):
        try:
            selUsuario = db.connection.cursor()
            selUsuario.execute("SELECT * FROM usuario WHERE idusuario = %s", (idusuario,))
            u = selUsuario.fetchone()
            selUsuario.close()
            if u is not None:
                return User(u[0], u[1], u[2], u[3], u[4])
            else:
                return None
        except Exception as ex:
            raise Exception(ex)
                                