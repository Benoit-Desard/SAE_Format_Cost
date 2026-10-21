from email.mime import base
import os
import re
import interactBD
import pandas as pd
from getpass import getpass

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
    Récupère le titre d'une feuille Excel de manière robuste en cherchant les mots-clés.
    """
    try:
        df = pd.read_excel(chemin_fichier, sheet_name=nom_onglet, header=None)
        premieres_lignes = df.iloc[0:lignes_a_recuperer]
        
        # Récupération de toutes les valeurs textuelles non vides des premières lignes
        tous_textes = []
        for _, ligne in premieres_lignes.iterrows():
            for val in ligne.dropna():
                txt = str(val).strip()
                if txt and txt.casefold() != "effectif prévisionnel":
                    tous_textes.append(txt)
        return tous_textes
        
    except Exception as e:
        print(f"Erreur lors de la récupération des premières lignes : {e}")
        return None

def recuperer_tab_central_sql(chemin_fichier, nom_onglet, en_tete=[6, 7]):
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
        valeurs = []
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
        return valeurs

    except Exception as e:
        print(f"Erreur lors de la récupération du tableau central : {e}")
        return None

def recuperer_tabl_compet_sql(chemin_fichier, nom_onglet, en_tete=[6, 7]):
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
                return [ligne[colonne_apogee], ligne[colonne_intitules], ligne[colonne_nature], ligne[colonne_participe], ligne[colonne_ects]]

    except Exception as e:
        print(f"Erreur lors de la récupération du tableau complémentaire : {e}")
        return None

def recuperer_tab_total_heure(chemin_fichier, nom_onglet, en_tete=[6, 7]):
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
                return valeurs

    except Exception as e:
        print(f"Erreur lors de la récupération du total des heures : {e}")
        return None

def recuperer_tab_condition_validation(chemin_fichier, nom_onglet, en_tete=[6, 7]):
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
                    return [ligne[colonne_intitules]]
                else:
                    print(ligne[colonne_intitules], ligne[colonne_nature])
                    return [ligne[colonne_intitules], ligne[colonne_nature]]
    except Exception as e:
        print(f"Erreur lors de la récupération de la condition de validation : {e}")
        return None

def insertion_informations_dep(base, tous_textes):
    annee_univ = "Indéfinie"  # Valeur par défaut
    for texte in tous_textes:
        match = re.search(r"\d{4}\s*-\s*\d{4}", texte)
        if match:
            annee_univ = match.group().replace(" ", "")
            break
    # 2. Recherche du Conseil de Gestion (recherche de la date ou du mot "Conseil")
    conseil_g = "Indéfinie"  # Valeur par défaut fréquente
    for texte in tous_textes:
        if "conseil" in texte.casefold():
            # On nettoie si le texte contient "Conseil de gestion du..." ou un préfixe
            partie = texte
            if ":" in partie:
                partie = partie.split(":", 1)[-1].strip()
            # On retire la mention "Parcours" si elle est collée sur la même ligne
            if "Parcours" in partie:
                partie = partie.split("Parcours")[0].strip()
            # Nettoyage des chiffres parasites en début (ex: "130 avril" -> "30 avril")
            partie = re.sub(r"^\d(\d{2}\s)", r"\1", partie)
            if len(partie) > 3:
                conseil_g = partie
                break
    cfvu = "Indéfinie"
    for texte in tous_textes:
        if "cfvu" in texte.casefold():
            partie = texte
            if "CFVU du" in partie:
                partie = partie.split("CFVU du", 1)[-1].strip()
            elif ":" in partie:
                partie = partie.split(":", 1)[-1].strip()
            
            # Si la ligne contient des infos de parcours avec, on garde l'info utile qui suit "CFVU du" ou après le ":"
            if len(partie) > 2:
                # Nettoyage d'éventuels caractères parasites de début
                cfvu = partie.lstrip(": ").strip()
            cfvu = re.sub(r"^(\d)(\d{2})\b", r"\2", cfvu)
            break
    obj = base.insert_informations_dep(
        annee_univ=annee_univ,
        conseil_g=conseil_g,
        cfvu=cfvu,
    )
    return obj

def insertion_dep(base, tous_textes, id_info_dep, nom_fichier=""):
    nom_dep = "Indéfinie"
    
    # 1. Recherche intelligente dans les textes extraits
    for texte in tous_textes:
        if "BUT" in texte.upper():
            for dept_possible in ["Chimie", "GEA", "Informatique", "QLIO", "INFO"]:
                if dept_possible.casefold() in texte.casefold():
                    nom_dep = dept_possible
                    break
            if nom_dep != "Indéfinie":
                break
    if nom_dep == "Indéfinie":
        nom_f_upper = nom_fichier.upper()
        if "CHIMIE" in nom_f_upper:
            nom_dep = "Chimie"
        elif "GEA" in nom_f_upper:
            nom_dep = "GEA"
        elif ("INFO" or "RACDV") in nom_f_upper:
            nom_dep = "Informatique"
        elif "QLIO" in nom_f_upper:
            nom_dep = "QLIO"
    obj = base.insert_departement(nom_dep=nom_dep, id_info_dep=id_info_dep.id_info_dep)
    return obj

def insertion_niveau(base, tous_textes, code_dpt):
    nom_niv = "Indéfinie"
    for texte in tous_textes:
        if "BUT" in texte.upper():
            for niv_possible in ["1", "2", "3"]:
                if f"{niv_possible}" in texte:
                    nom_niv ="BUT " + niv_possible
                    break
            if nom_niv != "Indéfinie":
                break
    obj = base.insert_niveau(nom_niv=nom_niv, code_dpt=code_dpt)
    return obj

def insertion_contenir(base, id_niv, id_dep):
    obj = base.insert_contenir(id_niv=id_niv, id_dep=id_dep)
    return obj

def insertion_informations_niv(base, tous_textes, id_niv):
    vdi = "Indéfinie"
    for texte in tous_textes:
        if "V.D.I." in texte.upper():
            vdi = texte.split("V.D.I.")[-1].strip()
            break
    vet = "Indéfinie"
    for texte in tous_textes:
        if "V.E.T." in texte.upper():
            vet = texte.split("V.E.T.")[-1].strip()
            break
    obj = base.insert_informations_niv(vdi=vdi, vet=vet, id_niv=id_niv)
    return obj

def insertion_semestre(base, tous_textes):
    nom_semestre = []
    for texte in tous_textes:
        if "BUT" in texte.upper():
            for niv_possible in ["1", "2", "3"]:
                if f"{niv_possible}" in texte:
                    if niv_possible == "1":
                        nom_semestre = ["Semestre 1", "Semestre 2"]
                    elif niv_possible == "2":
                        nom_semestre = ["Semestre 3", "Semestre 4"]
                    elif niv_possible == "3":
                        nom_semestre = ["Semestre 5", "Semestre 6"]
                    break
    for nom_sem in nom_semestre:
        obj = base.insert_semestre(nom_sem=nom_sem)
    return obj

def insertion_informations_niv(base, titre, id_niv):
    vdi = "Indéfinie"
    for texte in titre:
        if "V.D.I." in texte.upper():
            vdi = texte.split("V.D.I.")[-1].strip()
            break
    vet = "Indéfinie"
    for texte in titre:
        if "V.E.T." in texte.upper():
            vet = texte.split("V.E.T.")[-1].strip()
            break
            
    obj = base.insert_informations_niv(vdi=vdi, vet=vet, id_niv=id_niv)
    return obj

def insertion_parcours(base, titre):
    nom_parc = "Indéfinie"
    for texte in titre:
        if "Parcours" in texte:
            nom_parc = texte
            break
    obj = base.insert_parcours(nom_parc=nom_parc)
    return obj

def insertion_appartenir(base, id_parc, id_sem, id_niv):
    obj = base.insert_appartenir(id_parc=id_parc, id_sem=id_sem, id_niv=id_niv)
    return obj

def insertion_cours(base, chemin_fichier, feuille):
    df = refactorisation_en_tete(chemin_fichier, feuille)
    if df is None:
        return

    col_pn = recherche_colonne_pn(df)
    col_intitules = recherche_nom_col(df, "Intitulés")
    col_mutualise = recherche_nom_col(df, "Mutualisé")
    col_remarque = recherche_nom_col(df, "Remarques")
    col_cnu = recherche_nom_col(df, "CNU") # Recherche de la colonne CNU
    
    cols_cm = recherche_noms_col(df, "CM")
    cols_td = recherche_noms_col(df, "TD")
    cols_tp = recherche_noms_col(df, "TP")
    cols_autonomie = recherche_noms_col(df, "Autonom")
    cols_total = recherche_noms_col(df, "Total")

    for _, ligne in df.iterrows():
        if not pd.isna(ligne[col_pn]):
            intitule = str(ligne[col_intitules]) if col_intitules and not pd.isna(ligne[col_intitules]) else "Indéfini"
            mutualite = str(ligne[col_mutualise]) if col_mutualise and not pd.isna(ligne[col_mutualise]) else ""
            remarque = str(ligne[col_remarque]) if col_remarque and not pd.isna(ligne[col_remarque]) else ""
            val_cm = " / ".join(str(ligne[c]) for c in cols_cm if c in df.columns and not pd.isna(ligne[c])) if cols_cm else "0"
            val_td = " / ".join(str(ligne[c]) for c in cols_td if c in df.columns and not pd.isna(ligne[c])) if cols_td else "0"
            val_tp = " / ".join(str(ligne[c]) for c in cols_tp if c in df.columns and not pd.isna(ligne[c])) if cols_tp else "0"
            val_autonomie = " / ".join(str(ligne[c]) for c in cols_autonomie if c in df.columns and not pd.isna(ligne[c])) if cols_autonomie else "0"

            obj_heures = base.insert_nb_heure_resrc(
                nb_heure_cminit=val_cm,
                nb_heure_cmapp="0",
                nb_heure_tpinit=val_tp,
                nb_heure_tpapp="0",
                nb_heure_tdinit=val_td,
                nb_heure_tdapp="0",
                nb_heure_autonominit=val_autonomie,
                nb_heure_autonom_app="0"
            )

            obj_cours = base.insert_cours(
                mutualite=mutualite,
                intitule=intitule,
                nb_group_cm=val_cm,
                nb_group_tp=val_tp,
                nb_group_td=val_td,
                remarque=remarque,
                id_nb_hrsrc=obj_heures.id_nb_hrsrc,
            )

            if col_cnu and not pd.isna(ligne[col_cnu]):
                brut_cnu = str(ligne[col_cnu])
                morceaux = re.split(r"[,/]", brut_cnu)
                for morceau in morceaux:
                    morceau_clean = morceau.strip()
                    if morceau_clean:
                        try:
                            code_cnu_int = int(float(morceau_clean))
                            if not base.get_by_pk(interactBD.tables_ORM.Discipline, code_cnu_int):
                                base.insert_discipline(code_cnu=code_cnu_int)
                            base.insert_enseigner(code_pn=obj_cours.code_pn, code_cnu=code_cnu_int)
                        except (ValueError, TypeError):
                            continue

def recup_insert_tabs(base, fichier, feuille):
    """
    Teste la récupération des tableaux sur un fichier Excel.
    """
    if os.path.exists(fichier):

        print("\n--- Récupération du titre de la feuille ---")
        titre = recuperer_titre_feuille(
            chemin_fichier=fichier,
            nom_onglet=feuille
        )
        print("\n--- Récupération du tableau central de la feuille ---")
        tab_central = recuperer_tab_central_sql(
            chemin_fichier=fichier,
            nom_onglet=feuille
        )
        print("\n--- Récupération du tableau complétences de la feuille ---")
        tab_completence = recuperer_tabl_compet_sql(
            chemin_fichier=fichier  ,
            nom_onglet=feuille
        )
        print("\n--- Récupération des conditions de validation de la feuille ---")
        tab_condition = recuperer_tab_condition_validation(
            chemin_fichier=fichier,
            nom_onglet=feuille
        )
        print("\n--- Récupération du total des heures de la feuille ---")
        tab_total = recuperer_tab_total_heure(
            chemin_fichier=fichier,
            nom_onglet=feuille
        )

        if titre == None:
            print("Erreur lors de la récupération du titre de la feuille.")
            return
        if tab_central == None:
            print("Erreur lors de la récupération du tableau central.")
            return
        if tab_completence == None:
            print("Erreur lors de la récupération du tableau complétences.")
            return
        if tab_total == None:
            print("Erreur lors de la récupération du total des heures.")
            return
        if tab_condition == None:
            print("Erreur lors de la récupération des conditions de validation.")
            return
        
        id_inf_dep = insertion_informations_dep(base, titre)
        id_dep = insertion_dep(base, titre, id_inf_dep, nom_fichier=fichier)
        id_niv = insertion_niveau(base, titre, code_dpt=id_dep.code_dpt)
        insertion_contenir(base, id_niv.id_niv, id_dep.code_dpt)
        id_inf_niv = insertion_informations_niv(base, titre, id_niv.id_niv)
        id_sem = insertion_semestre(base, titre)
        id_parc = insertion_parcours(base, titre)
        insertion_appartenir(base, id_parc.id_parc, id_sem.id_sem, id_niv.id_niv)
        insertion_cours(base, chemin_fichier, feuille)

    else:
        print("Fichier non trouvé.")

#user = input("Entrez votre nom d'utilisateur : ")
mdp = getpass("Entrez votre mot de passe : ")
#nom_db = input("Entrez le nom de la base de données : ")
#input_file = input("Entrez le chemin des fichiers Excel : ")
user = "o22502525"
nom_db = "DBo22502525"
input_file = "Data/"
base = interactBD.InteractBD(user, mdp, nom_db)
for fichier in os.listdir(input_file):
    if fichier.endswith('.xlsx'):
        chemin_fichier = os.path.join(input_file, fichier)
        print(f"\n--- Traitement du fichier : {fichier} ---")
        for feuille in pd.ExcelFile(chemin_fichier).sheet_names:
            print(f"\n--- Traitement de la feuille : {feuille} ---")
            recup_insert_tabs(base, chemin_fichier, feuille)
