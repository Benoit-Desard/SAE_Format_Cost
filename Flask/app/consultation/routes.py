from flask import current_app, flash, redirect, render_template, request, url_for
from .. import app
from . import consultation_bp

@consultation_bp.route('/')
@consultation_bp.route('/consultation/')
def consultation():
    return render_template("consultation.html",
                           title="Consultation")