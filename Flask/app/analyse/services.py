import unicodedata
from sql import interactBD as i


def nom_dep_affichage(nom_dep: str | None) -> str | None:
    if nom_dep is not None and nom_dep.strip().casefold() in {"info", "informatique"}:
        return "Informatique"
    return nom_dep


def noms_dep(interact_with_BD: i.InteractBD) -> set[str]:
    les_departements = interact_with_BD.get_departements()
    out = set()
    for dep in les_departements:
        nom = nom_dep_affichage(dep.nom_dep)
        if nom is not None:
            out.add(nom)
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
) -> dict[int, dict[str, int | str | None]]:
    """
    Organise les informations des cours dans un dictionnaire indexé par code PN.
    """
    id_deps = None
    if dep:
        id_deps = {
            departement.code_dpt
            for departement in interact_with_BD.get_departements()
            if nom_dep_affichage(departement.nom_dep) == dep
        }

    id_niveaux = None
    if niv:
        id_niveaux = {
            niveau.id_niv
            for niveau in interact_with_BD.get_niveaux()
            if niveau.nom_niv == niv
            and (
                id_deps is None
                or any(
                    appartenance.id_dep in id_deps
                    for appartenance in niveau.contenir
                )
            )
        }
    elif id_deps is not None:
        id_niveaux = {
            appartenance.id_niv
            for niveau in interact_with_BD.get_niveaux()
            for appartenance in niveau.contenir
            if appartenance.id_dep in id_deps
        }

    les_cours = interact_with_BD.get_cours()

    out = dict()
    for cour in les_cours:
        if id_niveaux is not None and cour.id_niv not in id_niveaux:
            continue

        les_infos = {
            "id_parc": cour.id_parc,
            "id_sem": cour.id_sem,
            "id_niv": cour.id_niv,
            "code_pn": cour.code_pn,
            "mutualite": cour.mutualite,
            "intitule": cour.intitule,
            "nb_group_cm": cour.nb_group_cm,
            "nb_group_tp": cour.nb_group_tp,
            "nb_group_td": cour.nb_group_td,
            "remarque": cour.remarque,
        }
        out[cour.code_pn] = les_infos
    return out
