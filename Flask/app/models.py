from dataclasses import dataclass

from flask_login import UserMixin

from . import app
from .app import login_manager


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
        return None
    return DatabaseUser(
        username=connection.username,
        database=connection.database,
    )
