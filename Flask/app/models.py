from dataclasses import dataclass

from flask import current_app, session
from flask_login import UserMixin
from sqlalchemy import URL, create_engine
from sqlalchemy.exc import SQLAlchemyError

from . import app
from .app import DatabaseConnection, login_manager


@dataclass
class DatabaseUser(UserMixin):
    username: str
    database: str

    def get_id(self):
        return self.username


@login_manager.user_loader
def load_user(connection_id):
    connection = app.database_connection
    if connection is None:
        credentials = session.get("database_credentials")
        if not isinstance(credentials, (list, tuple)) or len(credentials) != 3:
            return None

        username, password, database = credentials
        try:
            engine = create_engine(
                URL.create(
                    drivername="mysql+pymysql",
                    username=username,
                    password=password,
                    host=current_app.config["DATABASE_HOST"],
                    port=current_app.config["DATABASE_PORT"],
                    database=database,
                ),
                pool_pre_ping=True,
                connect_args={"connect_timeout": current_app.config["DATABASE_CONNECT_TIMEOUT"]},
            )
            with engine.connect():
                pass
        except SQLAlchemyError:
            if "engine" in locals():
                engine.dispose()
            session.pop("database_credentials", None)
            return None

        connection = DatabaseConnection(engine, username, database)
        app.database_connection = connection

    return DatabaseUser(
        username=connection.username,
        database=connection.database,
    )
