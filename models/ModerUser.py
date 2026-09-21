from models.User import User

class ModerUser(User):
    @classmethod
    def singin(self, db, usuario):
        try:
            selUsuario = db.connection.cursor()
            selUsuario.execute("SELECT * FROM usuarios WHERE correo = %s", (usuario.correo,))
            u = selUsuario.fetchone()
            if u is not None:
                return User(u[0], u[1], u[2], User.validarClave(u[3], usuario.clave), u[4])
            else:
                return None
        except Exception as ex:
            raise Exception(ex)    

@classmethod
    def get_by_id(self, db, id):
        try:
            selUsuario = db.connection.cursor()
            selUsuario.execute("SELECT * FROM usuarios WHERE id = %s", (id,))
            u = selUsuario.fetchone()
            if u is not None:
                return User(u[0], u[1], u[2], U[3], u[4])
            else:
                return None
        except Exception as ex:
            raise Exception(ex)    
                                