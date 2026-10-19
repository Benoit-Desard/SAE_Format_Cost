import os
import pandas as pd

def recuperer_valeur_case_brute(chemin_fichier, nom_onglet, ligne_idx, colonne_idx):
    """
    Lit le fichier Excel de manière brute (sans supprimer les premières lignes) 
    pour accéder à n'importe quelle cellule du fichier via ses coordonnées [ligne, colonne].
    """
    try:
        df = pd.read_excel(chemin_fichier, sheet_name=nom_onglet, header=None)
        valeur = df.iloc[ligne_idx, colonne_idx]
        
        print(f"Coordonnées brutes -> Ligne : {ligne_idx} | Colonne : {colonne_idx}")
        return valeur
        
    except Exception as e:
        print(f"Erreur lors de la sélection de la case : {e}")
        return None

def recuperer_titre_feuille(chemin_fichier, nom_onglet):
    """
    Récupère le contenu non vide des 6 premières lignes d'une feuille Excel.
    """
    try:
        df = pd.read_excel(chemin_fichier, sheet_name=nom_onglet, header=None)
        six_premieres_lignes = df.iloc[0:6]
        lignes = []
        for _, ligne in six_premieres_lignes.iterrows():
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

def recuperer_entete_feuille(chemin_fichier, nom_onglet):
    """
    Récupère l'entête d'une feuille Excel.
    """
    try:
        df = pd.read_excel(chemin_fichier, sheet_name=nom_onglet, header=[6, 7])
        entetes = []
        for entete in df.columns:
            valeurs = [
                valeur
                for valeur in entete
                if not pd.isna(valeur)
                and str(valeur).strip()
                and not str(valeur).startswith("Unnamed:")
            ]
            if valeurs:
                entetes.append(valeurs[-1])
        df.columns = entetes
        return df
        
    except Exception as e:
        print(f"Erreur lors de la récupération des premières lignes : {e}")
        return None

def recuperer_tab_central(chemin_fichier, nom_onglet):
    """
    Récupère le tableau central d'une feuille Excel.
    """
    try:
        df = pd.read_excel(
            chemin_fichier,
            sheet_name=nom_onglet,
            header=[6, 7],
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
                print(ligne["code Apogée"], ligne["N° PN"], ligne["Intitulés"])
        return df

    except Exception as e:
        print(f"Erreur lors de la récupération du tableau central : {e}")
        return None

dossier_fichiers = 'Data' if os.path.exists('Data') else '.'
fichier_exemple = os.path.join(dossier_fichiers, '2026-2027_M3C_BUT1_BUT2_BUT3_CHIMIE.xlsx')
feuille_exemple = 'BUT1 chimie'

if os.path.exists(fichier_exemple):
    ligne_recherchee = 0
    colonne_recherchee = 0
    """
    print(f"--- Recherche de la case brute [{ligne_recherchee}, {colonne_recherchee}] ---")
    
    resultat = recuperer_valeur_case_brute(
        chemin_fichier=fichier_exemple,
        nom_onglet=feuille_exemple,
        ligne_idx=ligne_recherchee,
        colonne_idx=colonne_recherchee
    )
    
    print(f"Valeur trouvée dans la case : {resultat}")

    print("\n--- Récupération des 6 premières lignes de la feuille 'BUT1 chimie' ---")
    titres = recuperer_titre_feuille(
        chemin_fichier=fichier_exemple,
        nom_onglet=feuille_exemple
    )
    print ("Titres récupérés :")
    for idx, titre in enumerate(titres):
        print(f"Ligne {idx} : {titre}")

    print("\n--- Récupération de l'entête de la feuille 'BUT1 chimie' ---")
    entetes = recuperer_entete_feuille(
        chemin_fichier=fichier_exemple,
        nom_onglet=feuille_exemple
    )
    print ("Entêtes récupérées :")
    for idx, entete in enumerate(entetes):
        print(f"Ligne {idx} : {entete}")"""

    print("\n--- Récupération du tableau central de la feuille 'BUT1 chimie' ---")
    recuperer_tab_central(
        chemin_fichier=fichier_exemple,
        nom_onglet=feuille_exemple
    )
else:
    print("Fichier non trouvé.")