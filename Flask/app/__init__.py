from flask import Flask, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from .app import app, login_manager
from app.analyse import analyse_bp
from app.connexion import connexion_bp
from app.consultation import consultation_bp
from app.insertion import insertion_bp


def configure_access_control(application):
    @application.before_request
    def enforce_access_control():
        if request.endpoint == "static":
            return None

        if request.endpoint == "connexion.login":
            if current_user.is_authenticated:
                return redirect(url_for("consultation.consultation"))
            return None

        if not current_user.is_authenticated:
            return redirect(url_for("connexion.login", next=request.full_path))

        return None


def register_routes(application):
    application.register_blueprint(connexion_bp)
    application.register_blueprint(consultation_bp)
    application.register_blueprint(insertion_bp)
    application.register_blueprint(analyse_bp)


register_routes(app)
login_manager.init_app(app)
configure_access_control(app)


def create_app(config_class="config"):
    application = Flask(__name__)
    application.config.from_object(config_class)

    register_routes(application)
    login_manager.init_app(application)
    configure_access_control(application)

    from . import models

    return application
