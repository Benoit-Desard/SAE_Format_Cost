import zipfile
from pathlib import Path

from .constantes import (
    EXTENSIONS_EXCEL_AUTORISEES,
    SIGNATURE_EXCEL_BINAIRE,
)


def est_fichier_excel(fichier, nom_fichier):
    """
    Vérifie qu'un fichier possède une structure Excel reconnue.
    Args:
        fichier: Le fichier à vérifier.
        nom_fichier (str): Le nom du fichier.

    Returns:
        bool: True si le fichier est un Excel valide, False sinon.
    """
    # Vérifie l'extension du fichier
    extension = Path(nom_fichier).suffix.lower()
    if extension not in EXTENSIONS_EXCEL_AUTORISEES:
        return False

    # Vérifie la signature binaire du fichier
    fichier.stream.seek(0)
    signature = fichier.stream.read(8)
    fichier.stream.seek(0)

    # Vérifie la signature binaire pour les fichiers Excel au format binaire (xls)
    if extension == ".xls":
        return signature == SIGNATURE_EXCEL_BINAIRE

    # Vérifie la signature pour les fichiers Excel au format Open (xlsx, xlsm)
    if signature[:2] != b"PK":
        return False

    try:
        # Vérifie la structure interne du fichier Excel (xlsx, xlsm)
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
