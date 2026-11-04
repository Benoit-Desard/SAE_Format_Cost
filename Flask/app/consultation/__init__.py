from flask import Blueprint
consultation_bp = Blueprint('consultation', __name__, template_folder='templates')
from . import routes