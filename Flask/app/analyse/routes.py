from flask import render_template, request, login_required
from .. import app
from . import analyse_bp
from sql import interactBD as i
from .services import cours_infos, noms_dep, noms_niv, noms_parc

@analyse_bp.route('/analyse/', methods=["GET"])
@login_required
def analyse():
    # Connextion à la BD
    connexion_active = getattr(app, "database_connection", None)
    connexion_bd = i.InteractBD(connexion_active.engine)

    test = ""
    if request.args:
        cours = cours_infos(connexion_bd, request.args.get("departement"), request.args.get("niveaux"), request.args.get("parcours"))
        test = str(cours == cours_infos(connexion_bd))
    else:
        cours = cours_infos(connexion_bd)
        test = "pas de formulaire"

    return render_template("analyse.html",
                            title="Analyse",
                            dep_noms=noms_dep(connexion_bd),
                            niv_noms=noms_niv(connexion_bd),
                            parc_noms=noms_parc(connexion_bd),
                            les_cours=cours,
                            le_test=test
                          )