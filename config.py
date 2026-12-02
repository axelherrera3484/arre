class Config:
    SECRET_KEY = 'gtavcs08'
    DEBUG = True


class DevelopmentConfig(Config):
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = ''
    MYSQL_DB = 'arre'
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'axel.herrera3484@alumnos.udg.mx'
    MAIL_PASSWORD = 'zffvfpundtubgmwg'
    MAIL_DEFAULT_SENDER = ('ARRE Joyería', 'axel.herrera3484@alumnos.udg.mx')


config = {
    'development': DevelopmentConfig
}