from flask import Blueprint
analyse_bp = Blueprint('analyse', __name__, template_folder='templates')
from . import routes