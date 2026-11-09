from flask import current_app, flash, redirect, render_template, request, url_for
from flask_login import login_required
from .. import app
from . import consultation_bp

from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

from sql import interactBD as i
from sql import tables_ORM as ORM

from .bibli_util import cours_infos, noms_dep, noms_niv, noms_parc, competence_infos

@consultation_bp.route('/')
@consultation_bp.route('/consultation/', methods=["GET"])
@login_required
def consultation():
    # Connextion à la BD
    connexion_active = getattr(app, "database_connection", None)
    connexion_bd = i.InteractBD(connexion_active.engine)

    if request.args:
        cours = cours_infos(connexion_bd, request.args.get("departement"), request.args.get("niveaux"), request.args.get("parcours"))
        competences = competence_infos(connexion_bd, request.args.get("departement"), request.args.get("niveaux"), request.args.get("parcours"))
    else:
        cours = cours_infos(connexion_bd)
        competences = competence_infos(connexion_bd)

    return render_template("consultation.html",
                            title="Consultation",
                            dep_noms=noms_dep(connexion_bd),
                            niv_noms=noms_niv(connexion_bd),
                            parc_noms=noms_parc(connexion_bd),
                            les_cours=cours,
                            les_comp=competences
                        )