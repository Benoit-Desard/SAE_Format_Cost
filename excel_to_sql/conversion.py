import os
import pandas as pd

def recherche_nom_col(df, nom_colonne):
    """
    Recherche le nom d'une colonne dans un DataFrame.
    """
    colonne = next(
    (
        colonne
        for colonne in df.columns
        if str(nom_colonne).upper() in str(colonne).upper()
    ),
    None,
    )
    return colonne

def recherche_noms_col(df, nom_colonne):
    """
    Recherche tous les noms de colonnes contenant un nom spécifique dans un DataFrame.
    """
    return [
        colonne
        for colonne in df.columns
        if str(nom_colonne).upper() in str(colonne).upper()
    ]

def recherche_colonne_pn(df):
    """
    Recherche la colonne contenant le numéro de ressource ou de SAE.
    """
    return (
        recherche_nom_col(df, "PN")
        or recherche_nom_col(df, "N° Ressource ou SAE")
    )

def refactorisation_en_tete(chemin_fichier, nom_onglet, en_tete=[6, 7]):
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

        entetes_uniques = []
        noms_utilises = set()
        occurrences = {}
        for entete in entetes:
            occurrence = occurrences.get(entete, 0)
            nom_unique = entete if occurrence == 0 else f"{entete}_{occurrence}"
            while nom_unique in noms_utilises:
                occurrence += 1
                nom_unique = f"{entete}_{occurrence}"
            occurrences[entete] = occurrence + 1
            noms_utilises.add(nom_unique)
            entetes_uniques.append(nom_unique)

        df.columns = entetes_uniques
        return df
    except Exception as e:
        print(f"Erreur lors de la refactorisation des en-têtes : {e}")
        return None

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
        lignes_separees = []
        for ligne in lignes:
            if len(ligne) == 1:
                lignes_separees.append(ligne[0])
            else:
                lignes_separees.append(" ".join(str(valeur) for valeur in ligne))
        for ligne in lignes_separees:
            print(ligne)
        return lignes_separees
        
    except Exception as e:
        print(f"Erreur lors de la récupération des premières lignes : {e}")
        return None

def insertion_tab_central_sql(chemin_fichier, nom_onglet, en_tete=[6, 7]):
    """
    Récupère le tableau central d'une feuille Excel.
    """
    try:
        df = refactorisation_en_tete(chemin_fichier, nom_onglet, en_tete)

        colonne_apogee = recherche_nom_col(df, "Apogée")
        colonne_pn = recherche_colonne_pn(df)
        colonne_intitules = recherche_nom_col(df, "Intitulés")
        colonne_nature = recherche_nom_col(df, "Nature")
        colonne_cnu = recherche_nom_col(df, "CNU")
        colonne_participe = recherche_nom_col(df, "Participe")
        colonne_mutualise = recherche_nom_col(df, "Mutualisé")
        colonne_cm = recherche_nom_col(df, "CM")
        colonne_td = recherche_noms_col(df, "TD")
        colonne_tp = recherche_noms_col(df, "TP")
        colonne_autonomie = recherche_noms_col(df, "Autonom")
        colonne_total = recherche_nom_col(df, "Total")
        colonne_ects = recherche_nom_col(df, "ECTS")
        colonne_cpt = recherche_noms_col(df, "CPT")
        colonne_cc_ct = recherche_nom_col(df, "CC")
        colonnes_session = recherche_noms_col(df, "Session")
        colonne_remarque = recherche_nom_col(df, "Remarques")
        for _, ligne in df.iterrows():
            if not pd.isna(ligne[colonne_pn]):
                valeurs = [
                    ligne[colonne_apogee],
                    ligne[colonne_pn],
                    ligne[colonne_intitules],
                    ligne[colonne_nature],
                    ligne[colonne_cnu],
                    ligne[colonne_participe],
                    ligne[colonne_mutualise],
                    ligne[colonne_cm],
                ]
                valeurs.extend(
                    f"{ligne[col]}"
                    for col in colonne_td
                )
                valeurs.extend(
                    f"{ligne[col]}"
                    for col in colonne_tp
                )
                valeurs.extend(
                    f"{ligne[col]}"
                    for col in colonne_autonomie
                )
                valeurs.extend([
                    ligne[colonne_total],
                    ligne[colonne_ects],
                ])
                valeurs.extend(
                    f"{ligne[col]}"
                    for col in colonne_cpt
                )
                valeurs.append(ligne[colonne_cc_ct])

                valeurs.extend(
                    f"{ligne[col]}"
                    for col in colonnes_session
                )
                valeurs.append(ligne[colonne_remarque])

                print(" ".join(str(valeur) for valeur in valeurs))

    except Exception as e:
        print(f"Erreur lors de la récupération du tableau central : {e}")
        return None

def insertion_tabl_compet_sql(chemin_fichier, nom_onglet, en_tete=[6, 7]):
    """
    Récupère le tableau complémentaire d'une feuille Excel.
    """
    try:
        df = refactorisation_en_tete(chemin_fichier, nom_onglet, en_tete)
        if df is None:
            return None

        colonne_apogee = recherche_nom_col(df, "Apogée")
        colonne_pn = recherche_colonne_pn(df)
        colonne_nature = recherche_nom_col(df, "Nature")
        colonne_participe = recherche_nom_col(df, "Participe aux charges")
        colonne_ects = recherche_nom_col(df, "ECTS")
        colonne_intitules = recherche_nom_col(df, "Intitulés")
        
        for _, ligne in df.iterrows():
            if pd.isna(ligne[colonne_pn]) and (ligne[colonne_nature] == "COMP" or ligne[colonne_nature] == "UE"):
                print(ligne[colonne_apogee], ligne[colonne_intitules], ligne[colonne_nature], ligne[colonne_participe], ligne[colonne_ects])

    except Exception as e:
        print(f"Erreur lors de la récupération du tableau complémentaire : {e}")
        return None

def insertion_tab_total_heure(chemin_fichier, nom_onglet, en_tete=[6, 7]):
    """
    Récupère le total des heures d'une feuille Excel.
    """
    try:
        df = refactorisation_en_tete(chemin_fichier, nom_onglet, en_tete)
        if df is None:
            return None

        colonne_pn = recherche_colonne_pn(df)
        colonne_cnu = recherche_nom_col(df, "CNU")
        colonne_cm = recherche_nom_col(df, "CM")
        colonne_td = recherche_noms_col(df, "TD")
        colonne_tp = recherche_noms_col(df, "TP")
        colonne_autonomie = recherche_noms_col(df, "Autonom")
        colonne_total = recherche_nom_col(df, "Total")

        for _, ligne in df.iterrows():
            if pd.isna(ligne[colonne_pn]) and ligne[colonne_cnu] == "Total heures :":
                valeurs = [ligne[colonne_cm]]
                valeurs.extend(
                    f"{ligne[col]}"
                    for col in colonne_td
                )
                valeurs.extend(
                    f"{ligne[col]}"
                    for col in colonne_tp
                )
                valeurs.extend(
                    f"{ligne[col]}"
                    for col in colonne_autonomie
                )
                valeurs.append(ligne[colonne_total])
                print(" ".join(str(valeur) for valeur in valeurs))

    except Exception as e:
        print(f"Erreur lors de la récupération du total des heures : {e}")
        return None

def insertion_tab_condition_validation(chemin_fichier, nom_onglet, en_tete=[6, 7]):
    try:
        df = refactorisation_en_tete(chemin_fichier, nom_onglet, en_tete)
        if df is None:
            return None

        colonne_apogee = recherche_nom_col(df, "Apogée")
        colonne_pn = recherche_colonne_pn(df)
        colonne_intitules = recherche_nom_col(df, "Intitulés")
        colonne_nature = recherche_nom_col(df, "Nature")

        for _, ligne in df.iterrows():
            if pd.isna(ligne[colonne_pn]) and pd.isna(ligne[colonne_apogee]) and pd.notna(ligne[colonne_intitules]) and "SEMESTRE" not in str(ligne[colonne_intitules]):
                if pd.isna(ligne[colonne_nature]):
                    print(ligne[colonne_intitules])
                else:
                    print(ligne[colonne_intitules], ligne[colonne_nature])
    except Exception as e:
        print(f"Erreur lors de la récupération de la condition de validation : {e}")
        return None
        
def tester_recup_tab_sur_fichier(fichier_exemple, feuille_exemple):
    """
    Teste la récupération des tableaux sur un fichier Excel.
    """
    if os.path.exists(fichier_exemple):

        print("\n--- Récupération du titre de la feuille ---")
        res = recuperer_titre_feuille(
            chemin_fichier=fichier_exemple,
            nom_onglet=feuille_exemple
        )
        if res == None:
            print("Erreur lors de la récupération du titre de la feuille.")
            return


        print("\n--- Récupération du tableau central de la feuille ---")
        insertion_tab_central_sql(
            chemin_fichier=fichier_exemple,
            nom_onglet=feuille_exemple
        )
        if res == None:
            print("Erreur lors de la récupération du tableau central.")
            return

        print("\n--- Récupération du tableau complémentaire de la feuille ---")
        insertion_tabl_compet_sql(
            chemin_fichier=fichier_exemple,
            nom_onglet=feuille_exemple
        )
        if res == None:
            print("Erreur lors de la récupération du tableau complémentaire.")
            return

        print("\n--- Récupération du total des heures de la feuille ---")
        insertion_tab_total_heure(
            chemin_fichier=fichier_exemple,
            nom_onglet=feuille_exemple
        )
        if res == None:
            print("Erreur lors de la récupération du total des heures.")
            return

        print("\n--- Récupération des conditions de validation de la feuille ---")
        insertion_tab_condition_validation(
            chemin_fichier=fichier_exemple,
            nom_onglet=feuille_exemple
        )
        if res == None:
            print("Erreur lors de la récupération des conditions de validation.")
            return

    else:
        print("Fichier non trouvé.")

#dossier_fichiers = 'Data' if os.path.exists('Data') else '.'
#fichier_exemple = os.path.join(dossier_fichiers, '2026_2027_M3C_BUT1_BUT2_BUT3_GEA.xlsx')
#feuille_exemple = 'BUT1'
#for fichier in os.listdir(dossier_fichiers):
#    if fichier.endswith('.xlsx'):
#        chemin_fichier = os.path.join(dossier_fichiers, fichier)
#        print(f"\n--- Traitement du fichier : {fichier} ---")
#        for feuille in pd.ExcelFile(chemin_fichier).sheet_names:
#            print(f"\n--- Traitement de la feuille : {feuille} ---")
#            tester_recup_tab_sur_fichier(chemin_fichier, feuille)

