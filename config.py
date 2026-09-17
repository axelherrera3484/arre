class Config:
    SECRET_KEY = 'gtavcs08'
    DEBUG = True

    class DevelopmentConfig (Config):
        MYSQL_HOST = 'localhost'
        MYSQL_USER = 'root'
        MYSQL_PASSWORD = 'mysql'
        MYSQL_DATABASE = 'arre'

        config = {
            'development': DevelopmentConfig
        }
        