from pathlib import Path

CHEMIN_DONNEES = Path(__file__).resolve().parents[2] / "data" # Répertoire de stockage des fichiers Excel
EXTENSIONS_EXCEL_AUTORISEES = {".xls", ".xlsx", ".xlsm"} # Extensions de fichiers Excel autorisées
SIGNATURE_EXCEL_BINAIRE = b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1" # Signature binaire pour les fichiers Excel au format binaire (xls)
