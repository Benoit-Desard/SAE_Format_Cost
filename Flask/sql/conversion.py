import os
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sql import interactBD
import pandas as pd
from getpass import getpass

def recherche_nom_col(df, nom_colonne):
    """
    Recherche le nom d'une colonne dans un DataFrame.
    Args:
        df (pd.DataFrame): Le DataFrame dans lequel rechercher la colonne.
        nom_colonne (str): Le nom de colonne à rechercher.
    Returns:
        str: Le nom de la colonne trouvée, ou None si aucune colonne n'est trouv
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
    Args:
        df (pd.DataFrame): Le DataFrame dans lequel rechercher les colonnes.
        nom_colonne (str): Le nom de colonne à rechercher.
    Returns:
        list: Une liste de noms de colonnes trouvés.
    """
    return [
        colonne
        for colonne in df.columns
        if str(nom_colonne).upper() in str(colonne).upper()
    ]

def recherche_colonne_pn(df):
    """
    Recherche la colonne contenant le numéro de ressource ou de SAE.
    Args:
        df (pd.DataFrame): Le DataFrame dans lequel rechercher la colonne.
    Returns:
        str: Le nom de la colonne trouvée, ou None si aucune colonne n'est trouv
    """
    return (
        recherche_nom_col(df, "PN")
        or recherche_nom_col(df, "N° Ressource ou SAE")
    )

def refactorisation_en_tete(chemin_fichier, nom_onglet, en_tete=[6, 7]):
    """
    Refactorise les en-têtes d'un DataFrame en supprimant les valeurs vides et en gérant les doublons.

    Args:
        chemin_fichier (str): Le chemin du fichier Excel.
        nom_onglet (str): Le nom de l'onglet à lire.
        en_tete (list): La ou les lignes à utiliser comme en-tête.

    Returns:
        pd.DataFrame: Le DataFrame avec les en-têtes refactorisés.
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
    Args:
        chemin_fichier (str): Le chemin du fichier Excel.
        nom_onglet (str): Le nom de l'onglet à lire.
        lignes_a_recuperer (int): Le nombre de lignes à récupérer pour le titre.
    Returns:
        list: Une liste de chaînes de caractères représentant le titre.
    """
    try:
        df = pd.read_excel(chemin_fichier, sheet_name=nom_onglet, header=None)
        premieres_lignes = df.iloc[0:lignes_a_recuperer]
        
        tous_textes = []
        for _, ligne in premieres_lignes.iterrows():
            for val in ligne.dropna():
                txt = str(val).strip()
                if txt and txt.casefold() != "effectif prévisionnel":
                    tous_textes.append(txt)
                if txt and "INFO" in txt.upper():
                    tous_textes.append("Informatique")
        return tous_textes
        
    except Exception as e:
        print(f"Erreur lors de la récupération des premières lignes : {e}")
        return None

def recuperer_tab_central_sql(chemin_fichier, nom_onglet, en_tete=[6, 7]):
    """
    Récupère le tableau central d'une feuille Excel.
    Args:
        chemin_fichier (str): Le chemin du fichier Excel.
        nom_onglet (str): Le nom de l'onglet à lire.
        en_tete (list): La ou les lignes à utiliser comme en-tête.
    Returns:
        list: Une liste de valeurs représentant le tableau central.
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
        return valeurs

    except Exception as e:
        print(f"Erreur lors de la récupération du tableau central : {e}")
        return None

def recuperer_tabl_compet_sql(chemin_fichier, nom_onglet, en_tete=[6, 7]):
    """
    Récupère le tableau complémentaire d'une feuille Excel.
    Args:
        chemin_fichier (str): Le chemin du fichier Excel.
        nom_onglet (str): Le nom de l'onglet à lire.
        en_tete (list): La ou les lignes à utiliser comme en-tête.
    Returns:
        list: Une liste de valeurs représentant le tableau complémentaire.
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
                return [ligne[colonne_apogee], ligne[colonne_intitules], ligne[colonne_nature], ligne[colonne_participe], ligne[colonne_ects]]

    except Exception as e:
        print(f"Erreur lors de la récupération du tableau complémentaire : {e}")
        return None

def insertion_informations_dep(base, tous_textes):
    """
    Insère les informations du département dans la base de données.
    Args:
        base: L'objet de base de données.
        tous_textes: Une liste de textes à analyser.
    Returns:
        L'objet inséré dans la base de données.
    """
    annee_univ = "Indéfinie"  # Valeur par défaut
    for texte in tous_textes:
        match = re.search(r"\d{4}\s*-\s*\d{4}", texte)
        if match:
            annee_univ = match.group().replace(" ", "")
            break
    conseil_g = "Indéfinie"
    for texte in tous_textes:
        if "conseil" in texte.casefold():
            partie = texte
            if ":" in partie:
                partie = partie.split(":", 1)[-1].strip()
            if "Parcours" in partie:
                partie = partie.split("Parcours")[0].strip()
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
            
            if len(partie) > 2:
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
    """
    Insère le département dans la base de données.
    Args:
        base: L'objet de base de données.
        tous_textes: Une liste de textes à analyser.
        id_info_dep: L'identifiant des informations du département.
        nom_fichier: Le nom du fichier pour déterminer le département si nécessaire.
    Returns:
        L'objet inséré dans la base de données.
    """
    nom_dep = "Indéfinie"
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

def insertion_niveau(base, tous_textes):
    """
    Insère le niveau dans la base de données.
    Args:
        base: L'objet de base de données.
        tous_textes: Une liste de textes à analyser.
        code_dpt: Le code du département.
    Returns:
        L'objet inséré dans la base de données.
    """
    nom_niv = "Indéfinie"
    for texte in tous_textes:
        if "BUT" in texte.upper():
            for niv_possible in ["1", "2", "3"]:
                if f"{niv_possible}" in texte:
                    nom_niv ="BUT " + niv_possible
                    break
            if nom_niv != "Indéfinie":
                break
    obj = base.insert_niveau(nom_niv=nom_niv)
    return obj

def insertion_contenir(base, id_niv, id_dep):
    """
    Insère la relation "contenir" dans la base de données.
    Args:
        base: L'objet de base de données.
        id_niv: L'identifiant du niveau.
        id_dep: L'identifiant du département.
    Returns:
        L'objet inséré dans la base de données.
    """
    obj = base.insert_contenir(id_niv=id_niv, id_dep=id_dep)
    return obj

def insertion_informations_niv(base, tous_textes, id_niv):
    """
    Insère les informations du niveau dans la base de données.
    Args:
        base: L'objet de base de données.
        tous_textes: Une liste de textes à analyser.
        id_niv: L'identifiant du niveau.
    Returns:
        L'objet inséré dans la base de données.
    """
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
    """
    Insère les semestres dans la base de données.
    Args:
        base: L'objet de base de données.
        tous_textes: Une liste de textes à analyser.
    Returns:
        L'objet inséré dans la base de données.
    """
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
    """
    Insère les informations du niveau dans la base de données.
    Args:
        base: L'objet de base de données.
        titre: Une liste de textes à analyser.
        id_niv: L'identifiant du niveau.
    Returns:
        L'objet inséré dans la base de données.
    """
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
    """
    Insère le parcours dans la base de données.
    Args:
        base: L'objet de base de données.
        titre: Une liste de textes à analyser.
    Returns:
        L'objet inséré dans la base de données.
    """
    nom_parc = "Indéfinie"
    for texte in titre:
        if "Parcours" in texte:
            nom_parc = texte
            break
    obj = base.insert_parcours(nom_parc=nom_parc)
    return obj

def insertion_appartenir(base, id_parc, id_sem, id_niv):
    """
    Insère la relation "appartenir" dans la base de données.
    Args:
        base: L'objet de base de données.
        id_parc: L'identifiant du parcours.
        id_sem: L'identifiant du semestre.
        id_niv: L'identifiant du niveau.
    Returns:
        L'objet inséré dans la base de données.
    """
    obj = base.insert_appartenir(id_parc=id_parc, id_sem=id_sem, id_niv=id_niv)
    return obj


def valeur_cellule(ligne, colonne):
    """
    Récupère la valeur d'une cellule dans une ligne donnée.
    Args:
        ligne (pd.Series): La ligne contenant la cellule.
        colonne (str): Le nom de la colonne de la cellule.
    Returns:
        str: La valeur de la cellule, ou None si la cellule est vide ou nulle
    """
    if colonne is None or pd.isna(ligne[colonne]):
        return None
    valeur = str(ligne[colonne]).strip()
    return valeur if valeur else None


def construire_valeur_heures(ligne, colonnes):
    """
    Construit une valeur de type "heures" à partir des colonnes spécifiées dans une ligne donnée.
    Args:
        ligne (pd.Series): La ligne contenant les colonnes.
        colonnes (list): La liste des noms de colonnes à utiliser pour construire la valeur.
    Returns:
        str: La valeur construite, ou "0" si aucune valeur n'est trouvée.
    """
    valeurs = []
    for colonne in colonnes:
        if colonne not in ligne.index:
            continue

        valeur = ligne[colonne]
        if pd.isna(valeur):
            continue

        valeurs.append(str(valeur))

    if not valeurs:
        return "0"

    return " / ".join(valeurs)


def insertion_competences_ues(base, df, id_parc, id_sem, id_niv):
    """
    Insère les compétences et les UEs dans la base de données à partir d'un DataFrame donné.
    Args:
        base: L'objet de base de données.
        df (pd.DataFrame): Le DataFrame contenant les données à insérer.
        id_parc (int): L'identifiant du parcours.
        id_sem (int): L'identifiant du semestre.
        id_niv (int): L'identifiant du niveau.
    Returns:
        list: La liste des codes des compétences insérées.
    """
    col_code = recherche_nom_col(df, "Apogée") or recherche_colonne_pn(df)
    col_nom = recherche_nom_col(df, "Intitulés")
    col_nature = recherche_nom_col(df, "Nature")
    competences = []
    ues = []

    for _, ligne in df.iterrows():
        code = valeur_cellule(ligne, col_code)
        nom = valeur_cellule(ligne, col_nom)
        nature = (valeur_cellule(ligne, col_nature) or "").upper()
        ects = valeur_cellule(ligne, recherche_nom_col(df, "ECTS"))
        if code is None:
            continue
        if " " in code:
            continue
        if nature == "COMP":
            cle_competence = (id_parc, id_sem, id_niv, code)
            if (
                base.get_by_pk(
                    interactBD.tables_ORM.Competence, cle_competence
                )
                is None
            ):
                base.insert_competence(
                    id_parc=id_parc,
                    id_sem=id_sem,
                    id_niv=id_niv,
                    code_comp=code,
                    nom_comp=nom,
                    ects_comp=ects,
                )
            competences.append(code)
        elif nature == "UE":
            if base.get_by_pk(interactBD.tables_ORM.UE, code) is None:
                base.insert_ue(code_ue=code, nom_ue=nom, ects_ue=ects)
            ues.append(code)

    for code_comp in competences:
        suffixe_comp = re.search(r"(\d+)$", code_comp)
        if suffixe_comp is None:
            continue
        for code_ue in ues:
            if not code_ue.endswith(suffixe_comp.group(1)):
                continue
            cle = (id_parc, id_sem, id_niv, code_comp, code_ue)
            if base.get_by_pk(interactBD.tables_ORM.Inclure, cle) is None:
                base.insert_inclure(
                    id_parc=id_parc,
                    id_sem=id_sem,
                    id_niv=id_niv,
                    code_comp=code_comp,
                    code_ue=code_ue,
                )

    return competences


def insertion_cours(base, chemin_fichier, feuille, id_parc, id_sem, id_niv):
    """
    Insère les cours dans la base de données à partir d'un fichier Excel et d'une feuille spécifiée.
    Args:
        base: L'objet de base de données.
        chemin_fichier (str): Le chemin vers le fichier Excel.
        feuille (str): Le nom de la feuille à utiliser.
    """
    df = refactorisation_en_tete(chemin_fichier, feuille)
    if df is None:
        return

    competences = insertion_competences_ues(
        base, df, id_parc=id_parc, id_sem=id_sem, id_niv=id_niv
    )
    col_pn = recherche_colonne_pn(df)
    col_intitules = recherche_nom_col(df, "Intitulés")
    col_nature = recherche_nom_col(df, "Nature")
    col_mutualise = recherche_nom_col(df, "Mutualisé")
    col_remarque = recherche_nom_col(df, "Remarques")
    col_cnu = recherche_nom_col(df, "CNU")
    col_session = recherche_nom_col(df, "Session")
    col_duree = recherche_nom_col(df, "Durée")
    col_type_epreuve = recherche_nom_col(df, "CC")
    cols_cpt = recherche_noms_col(df, "CPT")
    
    cols_cm = recherche_noms_col(df, "CM")
    cols_td = recherche_noms_col(df, "TD")
    cols_tp = recherche_noms_col(df, "TP")
    cols_autonomie = recherche_noms_col(df, "Autonom")

    for _, ligne in df.iterrows():
        pn = ligne[col_pn]
        nature = (valeur_cellule(ligne, col_nature) or "").upper()
        if pd.isna(pn):
            continue

        if nature in {"SEM", "COMP", "UE", "EC"}:
            continue

        intitule_source = valeur_cellule(ligne, col_intitules) or ""
        intitule_normalise = intitule_source.casefold()

        if "engagement etudiant" in intitule_normalise:
            continue

        if "engagement étudiant" in intitule_normalise:
            continue

        if "MALUS" in intitule_source.upper():
            continue

        intitule = intitule_source or "Indéfini"
        mutualite = valeur_cellule(ligne, col_mutualise) or ""
        remarque = valeur_cellule(ligne, col_remarque) or ""
        val_cm = construire_valeur_heures(ligne, cols_cm)
        val_td = construire_valeur_heures(ligne, cols_td)
        val_tp = construire_valeur_heures(ligne, cols_tp)
        val_autonomie = construire_valeur_heures(ligne, cols_autonomie)

        obj_heures = base.insert_nb_heure_resrc(
            nb_heure_cminit=val_cm,
            nb_heure_cmapp="0",
            nb_heure_tpinit=val_tp,
            nb_heure_tpapp="0",
            nb_heure_tdinit=val_td,
            nb_heure_tdapp="0",
            nb_heure_autonominit=val_autonomie,
            nb_heure_autonom_app="0",
        )

        obj_cours = base.insert_cours(
            id_parc=id_parc,
            id_sem=id_sem,
            id_niv=id_niv,
            code_pn=base.get_next_code_pn(),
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
                if not morceau_clean:
                    continue

                try:
                    code_cnu_int = int(float(morceau_clean))
                except (ValueError, TypeError):
                    continue

                discipline = base.get_by_pk(
                    interactBD.tables_ORM.Discipline,
                    code_cnu_int,
                )
                if discipline is None:
                    base.insert_discipline(code_cnu=code_cnu_int)

                base.insert_enseigner(
                    id_parc=id_parc,
                    id_sem=id_sem,
                    id_niv=id_niv,
                    code_pn=obj_cours.code_pn,
                    code_cnu=code_cnu_int,
                )

        poids_par_competence = {}
        for colonne_cpt in cols_cpt:
            poids = valeur_cellule(ligne, colonne_cpt)
            match = re.search(r"CPT\s*(\d+)", colonne_cpt, re.IGNORECASE)

            if poids is None or match is None:
                continue

            numero_competence = match.group(1)
            code_comp = None

            for code in competences:
                if code.endswith(numero_competence):
                    code_comp = code
                    break

            if code_comp is None:
                continue

            poids_precedent = poids_par_competence.get(code_comp)
            if poids_precedent is None:
                poids_par_competence[code_comp] = poids
            else:
                poids_par_competence[code_comp] = (
                    f"{poids_precedent} / {poids}"
                )

        for code_comp, poids in poids_par_competence.items():
            base.insert_lier(
                id_parc=id_parc,
                id_sem=id_sem,
                id_niv=id_niv,
                code_pn=obj_cours.code_pn,
                code_comp=code_comp,
                poids=poids,
            )

        nom_ep = valeur_cellule(ligne, col_session)
        duree_ep = valeur_cellule(ligne, col_duree)
        type_ep = valeur_cellule(ligne, col_type_epreuve)

        obj_epreuve = base.insert_epreuve(
            nom_ep=nom_ep or "",
            duree_ep=duree_ep or "",
            type_ep=type_ep or "",
        )
        base.insert_evaluer(
            id_parc=id_parc,
            id_sem=id_sem,
            id_niv=id_niv,
            code_pn=obj_cours.code_pn,
            code_ep=obj_epreuve.code_ep,
        )

def recup_insert_tabs(base, fichier, feuille):
    """Valide puis insère une feuille dans une transaction dédiée.
    Args:
        base: L'objet de base de données.
        fichier (str): Le chemin du fichier Excel.
        feuille (str): Le nom de la feuille à traiter.
    Returns:
        dict: Un dictionnaire contenant le résultat de l'opération.
    """
    resultat = {"fichier": fichier, "feuille": feuille, "valide": False}

    if not os.path.exists(fichier):
        resultat["message"] = "Fichier non trouvé."
        print(f"{feuille} : {resultat['message']}")
        return resultat

    print(f"\n--- Validation de la feuille : {feuille} ---")
    titre = recuperer_titre_feuille(fichier, feuille)
    tab_central = recuperer_tab_central_sql(fichier, feuille)
    tab_competence = recuperer_tabl_compet_sql(fichier, feuille)

    elements_invalides = []
    for nom, valeur in (("titre", titre),("tableau central", tab_central),("tableau compétences", tab_competence)):
        if valeur is None:
            elements_invalides.append(nom)

    if elements_invalides:
        resultat["message"] = (
            "Éléments invalides : " + ", ".join(elements_invalides) + "."
        )
        base.session.rollback()
        print(f"{feuille} : {resultat['message']}")
        return resultat

    try:
        print(f"--- Insertion de la feuille : {feuille} ---")
        id_inf_dep = insertion_informations_dep(base, titre)
        id_dep = insertion_dep(base, titre, id_inf_dep, nom_fichier=fichier)
        id_niv = insertion_niveau(base, titre)
        insertion_contenir(base, id_niv.id_niv, id_dep.code_dpt)
        insertion_informations_niv(base, titre, id_niv.id_niv)
        id_sem = insertion_semestre(base, titre)
        id_parc = insertion_parcours(base, titre)
        insertion_appartenir(base, id_parc.id_parc, id_sem.id_sem, id_niv.id_niv)
        insertion_cours(
            base,
            fichier,
            feuille,
            id_parc=id_parc.id_parc,
            id_sem=id_sem.id_sem,
            id_niv=id_niv.id_niv,
        )
        base.session.commit()
    except Exception as erreur:
        base.session.rollback()
        resultat["message"] = f"Erreur pendant l'insertion : {erreur}"
        print(f"{feuille} : {resultat['message']}")
        return resultat

    resultat.update(
        valide=True,
        message="Feuille validée et enregistrée en base.",
    )
    print(f"{feuille} : {resultat['message']}")
    return resultat


def traiter_fichiers(base, dossier):
    """Traite chaque fichier puis chaque feuille et retourne tous les résultats.
    Args:
        base: L'objet de base de données.
        dossier (str): Le chemin du dossier contenant les fichiers Excel.
    Returns:
        list: Une liste de dictionnaires contenant les résultats pour chaque feuille.
    """
    resultats = []
    extensions_excel = (".xlsx", ".xls", ".xlsm")

    for nom_fichier in sorted(os.listdir(dossier)):
        if not nom_fichier.lower().endswith(extensions_excel):
            continue

        chemin_fichier = os.path.join(dossier, nom_fichier)
        print(f"\n--- Traitement du fichier : {nom_fichier} ---")
        try:
            feuilles = pd.ExcelFile(chemin_fichier).sheet_names
        except Exception as erreur:
            resultats.append({
                "fichier": nom_fichier,
                "feuille": None,
                "valide": False,
                "message": f"Fichier Excel illisible : {erreur}",
            })
            continue

        resultats.extend(traiter_fichier(base, chemin_fichier, feuilles))

    return resultats


def traiter_fichier(base, chemin_fichier, feuilles=None, progression=None):
    """Traite uniquement le fichier fourni et chacune de ses feuilles.
    Args:
        base: L'objet de base de données.
        chemin_fichier (str): Le chemin du fichier Excel.
        feuilles (list): La liste des feuilles à traiter. Si None, toutes les feuilles seront traitées.
        progression (callable): Une fonction de rappel pour suivre la progression du traitement. Elle doit accepter les arguments (index, nombre_feuilles, nom_fichier, feuille, resultat).
    Returns:
        list: Une liste de dictionnaires contenant les résultats pour chaque feuille."""
    nom_fichier = os.path.basename(chemin_fichier)
    if feuilles is None:
        try:
            feuilles = pd.ExcelFile(chemin_fichier).sheet_names
        except Exception as erreur:
            return [{
                "fichier": nom_fichier,
                "feuille": None,
                "valide": False,
                "message": f"Fichier Excel illisible : {erreur}",
            }]

    resultats = []
    nombre_feuilles = len(feuilles)
    for index, feuille in enumerate(feuilles, start=1):
        resultat = recup_insert_tabs(base, chemin_fichier, feuille)
        resultat["fichier"] = nom_fichier
        resultats.append(resultat)
        if progression is not None:
            progression(index, nombre_feuilles, nom_fichier, feuille, resultat)
    return resultats


if __name__ == "__main__":
    user = input("Entrez votre nom d'utilisateur : ")
    mdp = getpass("Entrez votre mot de passe : ")
    nom_db = input("Entrez le nom de la base de données : ")
    input_file = input("Entrez le chemin des fichiers Excel : ")
    base = interactBD.InteractBD(user, mdp, nom_db)
    try:
        traiter_fichiers(base, input_file)
    finally:
        base.close()
