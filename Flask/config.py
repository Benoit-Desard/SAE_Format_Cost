import os
basedir = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = "'XP`B.6Jg71:j5iK\a*\ral\r58z;'"
DATABASE_USER = os.environ.get("DB_USER")
DATABASE_PASSWORD = os.environ.get("DB_PASSWORD")
DATABASE_NAME = os.environ.get("DB_NAME")
DATABASE_HOST = os.environ.get("DATABASE_HOST", "servinfo-maria")
DATABASE_PORT = int(os.environ.get("DATABASE_PORT", "3306"))
DATABASE_CONNECT_TIMEOUT = int(os.environ.get("DATABASE_CONNECT_TIMEOUT", "5"))