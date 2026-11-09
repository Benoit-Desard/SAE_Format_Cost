from sql import interactBD as i

import unicodedata

def noms_dep(interact_with_BD:type[i.InteractBD]) -> list[str]:
    les_departements = interact_with_BD.get_departements()
    out = set()
    for dep in les_departements:
        out.add(dep.nom_dep)
    return out

def noms_niv(interact_with_BD:type[i.InteractBD]) -> list[str]:
    les_niveaux = interact_with_BD.get_niveaux()
    out = set()
    for niv in les_niveaux:
        out.add(niv.nom_niv)
    return out

def supprimer_accents(texte: str) -> str:
    normalized = unicodedata.normalize("NFD", texte)
    return "".join(c for c in normalized if unicodedata.category(c) != "Mn")

def noms_parc(interact_with_BD:type[i.InteractBD]) -> list[str]:
    les_parc = interact_with_BD.get_parcours()
    out = set()
    for parc in les_parc:
        if parc.nom_parc != "Indéfinie":
            out.add(supprimer_accents(parc.nom_parc))
    return out

def cours_infos(interact_with_BD:type[i.InteractBD], dep="", niv="", parc="") -> dict[str, dict[str, str]]:
    """
        Organise les information de tout les cour en dictonnaire qui lie les 'codes pn' à un autre dictionnaire qui lie chaque infos à une clé.
    """
    les_cours = interact_with_BD.get_cours(dep, niv, parc)
    out = dict()
    for cour in les_cours:
        les_infos = dict()
        les_infos["mutualite"] = cour.mutualite
        les_infos["intitule"] = cour.intitule
        les_infos["nb_group_cm"] = cour.nb_group_cm
        les_infos["nb_group_tp"] = cour.nb_group_tp
        les_infos["nb_group_td"] = cour.nb_group_td
        les_infos["remarque"] = cour.remarque
        out[cour.code_pn] = les_infos
    return out

def competence_infos(interact_with_BD:type[i.InteractBD], dep="", niv="", parc="") -> dict[str, list[str]]:
    out = dict()
    les_competances = interact_with_BD.get_competence(dep, niv, parc)
    for competance in les_competances:
        out[competance.nom_comp] = interact_with_BD.get_ue_competence(competance.code_comp)
    return out