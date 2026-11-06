from .app import app, login_manager
from app.connexion import connexion_bp
from app.consultation import consultation_bp
from app.insertion import insertion_bp
from app.analyse import analyse_bp

app.register_blueprint(connexion_bp)
app.register_blueprint(consultation_bp)
app.register_blueprint(insertion_bp)
app.register_blueprint(analyse_bp)

login_manager.init_app(app)