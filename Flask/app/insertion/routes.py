from flask import jsonify, render_template, request, send_file
from flask_login import login_required

from . import insertion_bp
from .constantes import CHEMIN_DONNEES
from .services import (lancer_importation,preparer_upload,recuperer_progression,)


@insertion_bp.route("/insertion/")
@login_required
def insertion():
    """
    Route pour la page d'insertion de fichiers Excel.
    """
    return render_template("insertion.html", title="Insertion")


@insertion_bp.route("/insertion/upload/", methods=["POST"])
@login_required
def upload_files():
    """
    Route pour le téléchargement et la préparation des fichiers Excel.
    Returns:
        JSON: Identifiant de l'importation si des fichiers valides sont trouvés, sinon une erreur avec les fichiers rejetés.
    """
    fichiers = request.files.getlist("files")
    resultat, fichiers_rejetes = preparer_upload(fichiers)

    if resultat is None:
        return jsonify({
            "erreur": "Aucun fichier Excel valide n'a été sélectionné.",
            "fichiers_rejetes": fichiers_rejetes,
        }), 400

    identifiant, chemins_fichiers = resultat
    lancer_importation(identifiant, chemins_fichiers)
    return jsonify({"identifiant": identifiant})


@insertion_bp.route("/insertion/progression/<identifiant>")
@login_required
def progression_importation(identifiant):
    """
    Route pour récupérer la progression de l'importation d'un fichier Excel.
    Args:
        identifiant (str): Identifiant unique de l'importation.
    Returns:
        JSON: Détails de la progression de l'importation ou une erreur si l'identifiant est inconnu.
    """
    importation = recuperer_progression(identifiant)
    if importation is None:
        return jsonify({"erreur": "Importation inconnue."}), 404
    return jsonify(importation)


@insertion_bp.route("/insertion/template/")
@login_required
def download_template():
    """
    Route pour télécharger le fichier template Excel.
    Returns:
        Fichier template Excel en téléchargement.
    """
    chemin_template = CHEMIN_DONNEES / "fichier_template.xlsx"
    return send_file(
        chemin_template,
        as_attachment=True,
        download_name="fichier_template.xlsx",
    )
