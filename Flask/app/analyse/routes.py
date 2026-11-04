from flask import current_app, flash, redirect, render_template, request, url_for
from .. import app
from . import analyse_bp

@analyse_bp.route('/analyse/')
def analyse():
    return render_template("analyse.html",
                           title="Analyse")