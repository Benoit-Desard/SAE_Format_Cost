import os
import pandas as pd

def recuperer_titre_feuille(chemin_fichier, nom_onglet, lignes_a_recuperer=6):
    """
    Récupère le titre d'une feuille Excel.
    """
    try:
        df = pd.read_excel(chemin_fichier, sheet_name=nom_onglet, header=None)
        premieres_lignes = df.iloc[0:lignes_a_recuperer]
        lignes = []
        for _, ligne in premieres_lignes.iterrows():
            valeurs = ligne.dropna().tolist()
            if (
                len(valeurs) == 1
                and str(valeurs[0]).strip().rstrip(":").strip().casefold()
                == "effectif prévisionnel"
            ):
                continue
            lignes.append(valeurs)
        return lignes
        
    except Exception as e:
        print(f"Erreur lors de la récupération des premières lignes : {e}")
        return None

def insertion_tab_central_sql(chemin_fichier, nom_onglet, en_tete=[6, 7]):
    """
    Récupère le tableau central d'une feuille Excel.
    """
    try:
        df = pd.read_excel(
            chemin_fichier,
            sheet_name=nom_onglet,
            header=en_tete,
        )
        entetes = []
        for entete in df.columns:
            valeurs = [
                str(valeur).strip()
                for valeur in entete
                if not pd.isna(valeur)
                and str(valeur).strip()
                and not str(valeur).startswith("Unnamed:")
            ]
            entetes.append(valeurs[-1] if valeurs else "")
        df.columns = entetes

        for _, ligne in df.iterrows():
            if not pd.isna(ligne["N° PN"]):
                print(ligne["code Apogée"], ligne["N° PN"], ligne["Intitulé"])

    except Exception as e:
        print(f"Erreur lors de la récupération du tableau central : {e}")
        return None
#
#def inertion_tableau_comp_sql(chemin_fichier, nom_onglet):
#    """
#    Récupère le tableau complémentaire d'une feuille Excel.
#    """
#    try:
#        df = pd.read_excel(
#            chemin_fichier,
#            sheet_name=nom_onglet,
#            header=[6, 7],
#        )
#        entetes = []
#        for entete in df.columns:
#            valeurs = [
#                str(valeur).strip()
#                for valeur in entete
#                if not pd.isna(valeur)
#                and str(valeur).strip()
#                and not str(valeur).startswith("Unnamed:")
#            ]
#            entetes.append(valeurs[-1] if valeurs else "")
#        df.columns = entetes
#
#        for _, ligne in df.iterrows():
#            if not pd.isna(ligne["Apogée"]) and :
#                print(ligne["code Apogée"], ligne["N° PN"], ligne["Intitulé"])
#
#    except Exception as e:
#        print(f"Erreur lors de la récupération du tableau complémentaire : {e}")
#        return None
#

dossier_fichiers = 'Data' if os.path.exists('Data') else '.'
fichier_exemple = os.path.join(dossier_fichiers, '2026-2027_M3C_BUT1_BUT2_BUT3_CHIMIE.xlsx')
feuille_exemple = 'BUT1 chimie'

if os.path.exists(fichier_exemple):
    ligne_recherchee = 0
    colonne_recherchee = 0

    print("\n--- Récupération du tableau central de la feuille 'BUT1 chimie' ---")
    insertion_tab_central_sql(
        chemin_fichier=fichier_exemple,
        nom_onglet=feuille_exemple
    )


else:
    print("Fichier non trouvé.")