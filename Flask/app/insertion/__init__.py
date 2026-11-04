from flask import Blueprint
insertion_bp = Blueprint('insertion', __name__, template_folder='templates')
from . import routes