from .app import app
import os
import threading
import uuid
from pathlib import Path
import zipfile

import pandas as pd
from flask import jsonify, render_template, request, send_file
from werkzeug.utils import secure_filename

from sql.conversion import traiter_fichier
from sql import tables_ORM
from sql import interactBD as i

IMPORTATIONS = {}
VERROU_IMPORTATIONS = threading.Lock()

@app.route('/')
def home():
    return render_template("base.html", title = "Form@Cost'O")

CHEMIN_DONNEES = Path(__file__).resolve().parents[2] / "Datas"
EXTENSIONS_EXCEL_AUTORISEES = {".xls", ".xlsx", ".xlsm"}
SIGNATURE_EXCEL_BINAIRE = b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"


def est_fichier_excel(fichier, nom_fichier):
    """Vérifie qu'un fichier possède une structure Excel reconnue."""
    extension = Path(nom_fichier).suffix.lower()
    if extension not in EXTENSIONS_EXCEL_AUTORISEES:
        return False

    fichier.stream.seek(0)
    signature = fichier.stream.read(8)
    fichier.stream.seek(0)

    if extension == ".xls":
        return signature == SIGNATURE_EXCEL_BINAIRE

    if signature[:2] != b"PK":
        return False

    try:
        with zipfile.ZipFile(fichier.stream) as classeur:
            fichiers_du_classeur = set(classeur.namelist())
    except (OSError, zipfile.BadZipFile):
        return False
    finally:
        fichier.stream.seek(0)

    return (
        "[Content_Types].xml" in fichiers_du_classeur
        and "xl/workbook.xml" in fichiers_du_classeur
    )


@app.route("/insertion/")
def insertion():
    return render_template("insertion.html")


@app.route("/insertion/upload/", methods=["POST"])
def upload_files():
    fichiers = request.files.getlist("files")
    fichiers_rejetes = []
    chemins_fichiers = []

    CHEMIN_DONNEES.mkdir(parents=True, exist_ok=True)
    for fichier in fichiers:
        nom_fichier = secure_filename(fichier.filename or "")
        if not nom_fichier:
            continue
        if not est_fichier_excel(fichier, nom_fichier):
            fichiers_rejetes.append(nom_fichier)
            continue

        destination = CHEMIN_DONNEES / nom_fichier
        fichier.save(destination)
        chemins_fichiers.append(str(destination))

    if not chemins_fichiers:
        return jsonify({
            "erreur": "Aucun fichier Excel valide n'a été sélectionné.",
            "fichiers_rejetes": fichiers_rejetes,
        }), 400

    identifiant = str(uuid.uuid4())
    with VERROU_IMPORTATIONS:
        IMPORTATIONS[identifiant] = {
            "pourcentage": 0,
            "etape": "Import en attente...",
            "statut": "en_attente",
            "resultats": [],
            "fichiers_rejetes": fichiers_rejetes,
        }

    thread = threading.Thread(
        target=executer_importation,
        args=(identifiant, chemins_fichiers),
        daemon=True,
    )
    thread.start()

    return jsonify({"identifiant": identifiant})


def executer_importation(identifiant, chemins_fichiers):
    """Exécute un import en arrière-plan et actualise son état."""
    connexion_bd = None
    try:
        configuration_bd = {
            "user": app.config.get("DATABASE_USER"),
            "password": app.config.get("DATABASE_PASSWORD"),
            "database": app.config.get("DATABASE_NAME"),
        }
        parametres_manquants = [
            nom for nom, valeur in configuration_bd.items() if not valeur
        ]
        if parametres_manquants:
            raise RuntimeError(
                "Configuration de la base de données incomplète : "
                + ", ".join(parametres_manquants)
            )

        nombre_total_feuilles = 0
        feuilles_par_fichier = []
        for chemin in chemins_fichiers:
            feuilles = pd.ExcelFile(chemin).sheet_names
            feuilles_par_fichier.append((chemin, feuilles))
            nombre_total_feuilles += len(feuilles)

        connexion_bd = i.InteractBD(**configuration_bd)
        feuilles_traitees = 0

        for chemin, feuilles in feuilles_par_fichier:
            def mettre_a_jour(index, total, nom_fichier, nom_feuille, resultat):
                pourcentage = round(
                    (feuilles_traitees + index) * 100 / nombre_total_feuilles
                )
                with VERROU_IMPORTATIONS:
                    importation = IMPORTATIONS[identifiant]
                    importation["pourcentage"] = pourcentage
                    importation["etape"] = (
                        f"Feuille « {nom_feuille} » de {nom_fichier} traitée"
                    )
                    importation["resultats"].append(resultat)

            traiter_fichier(
                connexion_bd,
                chemin,
                feuilles,
                progression=mettre_a_jour,
            )
            feuilles_traitees += len(feuilles)

        with VERROU_IMPORTATIONS:
            IMPORTATIONS[identifiant]["pourcentage"] = 100
            IMPORTATIONS[identifiant]["etape"] = "Import terminé."
            IMPORTATIONS[identifiant]["statut"] = "termine"
    except Exception as erreur:
        with VERROU_IMPORTATIONS:
            IMPORTATIONS[identifiant]["statut"] = "erreur"
            IMPORTATIONS[identifiant]["etape"] = str(erreur)
    finally:
        if connexion_bd is not None:
            connexion_bd.close()


@app.route("/insertion/progression/<identifiant>")
def progression_importation(identifiant):
    with VERROU_IMPORTATIONS:
        importation = IMPORTATIONS.get(identifiant)
        if importation is None:
            return jsonify({"erreur": "Importation inconnue."}), 404
        return jsonify(importation)


@app.route("/insertion/template/")
def download_template():
    chemin_template = CHEMIN_DONNEES / "fichier_template.xlsx"
    return send_file(
        chemin_template,
        as_attachment=True,
        download_name="fichier_template.xlsx",
    )

# #? exemple
# lst_dep = [models.Departement(-1, "")]
# for x in range(20):
#     lst_dep.append(
#         models.Departement(x, "Departement " + str(x))
#     )

# lst_niveaux = [models.Niveau(-1, "", -1, -1, -1, -1)]
# for x in range(20):
#     lst_niveaux.append(
#         models.Niveau(x, "Niveau " + str(x), 100, 100, 100, x)
#     )

# lst_parcours = [models.Parcours(-1, "")]
# for x in range(20):
#     lst_parcours.append(
#         models.Parcours(x, "Parcours " + str(x))
#     )
# #?

@app.route('/consultation/')
def consultation():
    ibd = i.InteractBD("o22504126", "o22504126", "DBo22504126") #TODO: change for the connexion
    return render_template(
        "consultation.html",
        departements = ibd.get_departements(),
        niveaux = ibd.get_niveaux(),
        parcours = ibd.get_parcours()
    )

@app.route('/consultation/search/')
def consultation_search():
    ibd = i.InteractBD("o22504126", "o22504126", "DBo22504126") #TODO: change for the connexion
    return render_template(
        "consultation.search.html",
        #TODO: mettres infos
    )

# @app.route('/M3C/create/')
# def render_create_m3c():
#     return render_template("m3c.create.html")

if __name__ == "__main__":
    app.run()