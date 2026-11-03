import os

basedir = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = "'XP`B.6Jg71:j5iK\a*\ral\r58z;'"

DATABASE_USER = os.getenv("DB_USER")
DATABASE_PASSWORD = os.getenv("DB_PASSWORD")
DATABASE_NAME = os.getenv("DB_NAME")
