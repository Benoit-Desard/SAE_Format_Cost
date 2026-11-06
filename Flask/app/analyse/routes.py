from flask import render_template, request
from flask_login import login_required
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

    departement_selectionne = request.args.get("departement", "")
    niveaux = ("BUT 1", "BUT 2", "BUT 3")
    departement_valide = departement_selectionne in noms_dep(connexion_bd)
    cours_par_niveau = {
        niveau: (
            cours_infos(connexion_bd, dep=departement_selectionne, niv=niveau)
            if departement_valide
            else {}
        )
        for niveau in niveaux
    }

    return render_template("analyse.html",
                            title="Analyse",
                            dep_noms=noms_dep(connexion_bd),
                            niv_noms=noms_niv(connexion_bd),
                            parc_noms=noms_parc(connexion_bd),
                            cours_par_niveau=cours_par_niveau,
                            departement_selectionne=departement_selectionne
                          )