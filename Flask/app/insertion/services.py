import threading
import uuid

import pandas as pd
from werkzeug.utils import secure_filename

from sql.conversion import traiter_fichier
from sql import interactBD as i

from .. import app
from .constantes import CHEMIN_DONNEES
from .validation import est_fichier_excel


IMPORTATIONS = {} # Dictionnaire pour suivre l'état des importations en cours
VERROU_IMPORTATIONS = threading.Lock() # Verrou pour synchroniser l'accès au dictionnaire IMPORTATIONS


def preparer_upload(fichiers):
    """
    Enregistre les fichiers Excel valides et prépare un import.
    Args:
        fichiers (list): Liste des fichiers téléchargés.
    Returns:
        tuple: (identifiant, chemins_fichiers) si des fichiers valides sont trouvés, sinon (None, fichiers_rejetes).
    """
    fichiers_rejetes = []
    chemins_fichiers = []

    # Crée le répertoire de stockage des fichiers Excel s'il n'existe pas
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

    # Si aucun fichier valide n'a été trouvé, retourne None et la liste des fichiers rejetés
    if not chemins_fichiers:
        return None, fichiers_rejetes

    # Génère un identifiant unique pour l'importation (permet de lui assigner un état) et initialise son état dans le dictionnaire IMPORTATIONS
    identifiant = str(uuid.uuid4())
    with VERROU_IMPORTATIONS:
        IMPORTATIONS[identifiant] = {
            "pourcentage": 0,
            "etape": "Import en attente...",
            "statut": "en_attente",
            "resultats": [],
            "fichiers_rejetes": fichiers_rejetes,
        }

    return (identifiant, chemins_fichiers), fichiers_rejetes


def lancer_importation(identifiant, chemins_fichiers):
    """
    Lance l'importation des fichiers Excel en arrière-plan.
    Args:
        identifiant (str): Identifiant unique de l'importation.
        chemins_fichiers (list): Liste des chemins des fichiers Excel à importer.
    """
    thread = threading.Thread(
        target=executer_importation,
        args=(identifiant, chemins_fichiers),
        daemon=True,
    )
    thread.start()


def executer_importation(identifiant, chemins_fichiers):
    """
    Exécute un import en arrière-plan et actualise son état.
    Args:
        identifiant (str): Identifiant unique de l'importation.
        chemins_fichiers (list): Liste des chemins des fichiers Excel à importer.
    """
    connexion_bd = None
    try:
        # Vérification de la configuration de la base de données
        connexion_active = getattr(app, "database_connection", None)
        configuration_bd = {
            "user": app.config.get("DATABASE_USER"),
            "password": app.config.get("DATABASE_PASSWORD"),
            "database": app.config.get("DATABASE_NAME"),
        }
        # Si aucune connexion active n'est trouvée et que des paramètres de configuration sont manquants, lever une exception
        if connexion_active is None and any(valeur is None for valeur in configuration_bd.values()):
            parametres_manquants = []
            for nom, valeur in configuration_bd.items():
                if not valeur:
                    parametres_manquants.append(nom)
            raise RuntimeError("Configuration de la base de données incomplète : "+ ", ".join(parametres_manquants))
        
        # Calcul du nombre total de feuilles à traiter pour la barre de progression
        nombre_total_feuilles = 0
        feuilles_par_fichier = []
        for chemin in chemins_fichiers:
            feuilles = pd.ExcelFile(chemin).sheet_names
            feuilles_par_fichier.append((chemin, feuilles))
            nombre_total_feuilles += len(feuilles)

        # Initialisation de la connexion à la base de données
        if connexion_active is not None:
            connexion_bd = i.InteractBD(connexion_active.engine)
        else:
            connexion_bd = i.InteractBD(**configuration_bd)

        feuilles_traitees = 0
        for chemin, feuilles in feuilles_par_fichier:
            def mettre_a_jour(
                index,
                total,
                nom_fichier,
                nom_feuille,
                resultat,
            ):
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

        # Mise à jour finale de l'état de l'importation
        with VERROU_IMPORTATIONS:
            IMPORTATIONS[identifiant]["pourcentage"] = 100
            IMPORTATIONS[identifiant]["etape"] = "Import terminé."
            IMPORTATIONS[identifiant]["statut"] = "termine"
    except Exception as erreur:
        # Mise à jour de l'état de l'importation en cas d'erreur
        with VERROU_IMPORTATIONS:
            IMPORTATIONS[identifiant]["statut"] = "erreur"
            IMPORTATIONS[identifiant]["etape"] = str(erreur)
    finally:
        if connexion_bd is not None:
            connexion_bd.close()


def recuperer_progression(identifiant):
    """
    Récupère l'état actuel d'une importation.
    Args:
        identifiant (str): Identifiant unique de l'importation.
    Returns:
        dict: Détails de la progression de l'importation ou None si l'identifiant est inconnu.
    """
    with VERROU_IMPORTATIONS:
        return IMPORTATIONS.get(identifiant)
