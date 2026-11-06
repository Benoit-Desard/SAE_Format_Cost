import unicodedata

from sql import interactBD as i


def noms_dep(interact_with_BD: i.InteractBD) -> set[str]:
    les_departements = interact_with_BD.get_departements()
    out = set()
    for dep in les_departements:
        out.add(dep.nom_dep)
    return out


def noms_niv(interact_with_BD: i.InteractBD) -> set[str]:
    les_niveaux = interact_with_BD.get_niveaux()
    out = set()
    for niv in les_niveaux:
        out.add(niv.nom_niv)
    return out


def supprimer_accents(texte: str) -> str:
    normalized = unicodedata.normalize("NFD", texte)
    return "".join(c for c in normalized if unicodedata.category(c) != "Mn")


def noms_parc(interact_with_BD: i.InteractBD) -> set[str]:
    les_parc = interact_with_BD.get_parcours()
    out = set()
    for parc in les_parc:
        if parc.nom_parc != "Indéfinie":
            out.add(supprimer_accents(parc.nom_parc))
    return out


def cours_infos(
    interact_with_BD: i.InteractBD, dep="", niv="", parc=""
) -> dict[str, dict[str, str]]:
    """
    Organise les informations des cours dans un dictionnaire indexé par code PN.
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
