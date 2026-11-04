from flask import current_app, flash, redirect, render_template, request, session, url_for
from flask_login import current_user, login_user, logout_user
from sqlalchemy import URL, create_engine
from sqlalchemy.exc import SQLAlchemyError

from .. import app
from ..app import DatabaseConnection
from ..models import DatabaseUser
from . import connexion_bp


@connexion_bp.route("/login/", methods=("GET", "POST"))
def login():
    if current_user.is_authenticated:
        return redirect(url_for("consultation.consultation"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        database = request.form.get("database", "").strip()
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
        try:
            with engine.connect():
                pass
        except SQLAlchemyError:
            engine.dispose()
            flash("Connexion impossible : identifiant, mot de passe ou base de données invalide.", "error")
        else:
            app.database_connection = DatabaseConnection(engine, username, database)
            session["database_credentials"] = (username, password, database)
            login_user(DatabaseUser(username, database))
            return redirect(url_for("consultation.consultation"))

    return render_template("connexion.html",
                           title="Connexion",
                           next_url=request.args.get("next", ""))


@connexion_bp.route("/logout/")
def logout():
    connexion = getattr(app, "database_connection", None)
    if connexion is not None:
        connexion.engine.dispose()
        app.database_connection = None
    session.pop("database_credentials", None)
    logout_user()
    return redirect(url_for("connexion.login"))