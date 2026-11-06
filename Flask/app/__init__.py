from .app import app, login_manager
from app.analyse import analyse_bp
from app.connexion import connexion_bp
from app.consultation import consultation_bp
from app.insertion import insertion_bp


def register_routes(application):
    application.register_blueprint(connexion_bp)
    application.register_blueprint(consultation_bp)
    application.register_blueprint(insertion_bp)
    application.register_blueprint(analyse_bp)


register_routes(app)
login_manager.init_app(app)


def create_app(config_class="config"):
    application = Flask(__name__)
    application.config.from_object(config_class)

    register_routes(application)
    login_manager.init_app(application)

    from . import models

    return application
