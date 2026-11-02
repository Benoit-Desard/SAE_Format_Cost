from sqlalchemy import Column, Integer, Text, ForeignKey, Table
from sqlalchemy.orm import registry
from sqlalchemy.orm import relationship

mapper_registry = registry()
Base = mapper_registry.generate_base()

# Table qui sert comme table de relation
enseigner = Table(
    "enseigner",
    Base.metadata,
    Column("Cours", ForeignKey("COURS.codePN")),
    Column("Dicipline", ForeignKey("DICIPLINE.codeCNU"))
)

class Departement(Base):
    __tablename__ = "DEPARTEMENT"

    code_dpt = Column("codeDpt", Text, primary_key=True)
    nom_dep = Column("nomDep", Text)

    les_niv_dep = relationship("Niveau", back_populates="le_dep")

    def __init__(self, code_dpt: str, nom_dep: str):
        self.code_dpt = code_dpt
        self.nom_dep = nom_dep

    def get_code(self):
        return self.code_dpt

    def get_nom(self):
        return self.nom_dep

    def set_nom(self, nom: str):
        self.nom_dep = nom

    def __str__(self) -> str:
        return "Code: " + self.code_dpt + " | Nom: " + self.nom_dep

    def __repr__(self) -> str:
        return self.__str__()


class Appartenir(Base):
    __tablename__ = "APPARTENIR"

    id_niv = Column(
        "Niveau",Integer, ForeignKey("NIVEAU.idNiv"), primary_key=True
    )
    id_sem = Column(
        "Semestre", Integer, ForeignKey("SEMESTRE.idSem"), primary_key=True
    )
    id_parc = Column(
        "Parcours", Integer, ForeignKey("PARCOURS.idParc"), primary_key=True
    )

    le_niveau = relationship("Niveau", back_populates="appartenance")
    le_semestre = relationship("Semestre", back_populates="appartenance")
    le_parcours = relationship("Parcours", back_populates="appartenance")


class Niveau(Base):
    __tablename__ = "NIVEAU"

    id_niv = Column("idNiv", Integer, primary_key=True)
    nom_niv = Column("nomNiv", Text)
    nb_apprenti = Column("nbApprenti", Integer)
    nb_initial = Column("nbInitial", Integer)
    nb_etu = Column("nbEtu", Integer)
    code_dpt = Column(
        "codeDpt", Text, ForeignKey("DEPARTEMENT.codeDpt")
    )

    le_dep = relationship("Departement", back_populates="les_niv_dep")

    appartenance = relationship("Appartenir", back_populates="le_niveau")

    les_cour_niv = relationship("Cours", back_populates="le_niveau")

    def __init__(self, id_niv: int, nom_niv: str, nb_apprenti: int,
                 nb_initial: int, nb_etu: int, code_dpt: str):
        self.id_niv = id_niv
        self.nom_niv = nom_niv
        self.nb_apprenti = nb_apprenti
        self.nb_initial = nb_initial
        self.nb_etu = nb_etu
        self.code_dpt = code_dpt

    def get_id_niv(self) -> int:
        return self.id_niv

    def get_nom_niv(self) -> str:
        return self.nom_niv

    def set_nom_niv(self, nom_niv: str):
        self.nom_niv = nom_niv

    def get_nb_apprenti(self) -> int:
        return self.nb_apprenti

    def set_nb_apprenti(self, nb_apprenti: int):
        self.nb_apprenti = nb_apprenti

    def get_nb_initial(self) -> int:
        return self.nb_initial

    def set_nb_initial(self, nb_initial: int):
        self.nb_initial = nb_initial

    def get_nb_etu(self) -> int:
        return self.nb_etu

    def set_nb_etu(self, nb_etu: int):
        self.nb_etu = nb_etu

    def get_code_dpt(self) -> str:
        return self.code_dpt

    def set_code_dpt(self, code_dpt: str):
        self.code_dpt = code_dpt

    def __str__(self) -> str:
        return (
            f"ID: {self.id_niv}"
            f" | Nom: {self.nom_niv}"
            f" | Nb apprenti: {self.nb_apprenti}"
            f" | Nb initial: {self.nb_initial}"
            f" | Nb étudiant: {self.nb_etu}"
        )

    def __repr__(self) -> str:
        return self.__str__()


class Semestre(Base):
    __tablename__ = "SEMESTRE"

    id_sem = Column("idSem", Integer, primary_key=True)
    nom_sem = Column("nomSem", Text)

    appartenance = relationship("Appartenir", back_populates="le_semestre")

    les_cour_sem = relationship("Cours", back_populates="le_semestre")

    def __init__(self, id_sem: int, nom_sem: str):
        self.id_sem = id_sem
        self.nom_sem = nom_sem

    def get_id_sem(self) -> int:
        return self.id_sem

    def set_id_sem(self, id_sem: int):
        self.id_sem = id_sem

    def get_nom_sem(self) -> str:
        return self.nom_sem

    def set_nom_sem(self, nom_sem: str):
        self.nom_sem = nom_sem

    def __str__(self) -> str:
        return f"ID: {self.id_sem} | Nom: {self.nom_sem}"

    def __repr__(self) -> str:
        return self.__str__()


class Parcours(Base):
    __tablename__ = "PARCOURS"

    id_parc = Column("idParc", Integer, primary_key=True)
    nom_parc = Column("nomParc", Text)

    appartenance = relationship("Appartenir", back_populates="le_parcours")

    les_cour_parc = relationship("Cours", back_populates="les_parc_cour")

    def __init__(self, id_parc: int, nom_parc: str):
        self.id_parc = id_parc
        self.nom_parc = nom_parc

    def get_id_parc(self) -> int:
        return self.id_parc

    def set_id_parc(self, id_parc: int):
        self.id_parc = id_parc

    def get_nom_parc(self) -> str:
        return self.nom_parc

    def set_nom_parc(self, nom_parc: str):
        self.nom_parc = nom_parc

    def __str__(self) -> str:
        return f"ID: {self.id_parc} | Nom: {self.nom_parc}"

    def __repr__(self) -> str:
        return self.__str__()


class Cours(Base):
    __tablename__ = "COURS"

    code_pn = Column("codePN", Text, primary_key=True)
    mutualite = Column(Text)
    intitule = Column(Text)

    nb_group_cm = Column("nbGroupCM", Integer)
    nb_group_tp = Column("nbGroupTP", Integer)
    nb_group_td = Column("nbGroupTD", Integer)

    remarque = Column(Text)

    nb_heure_cm = Column("nbHeureCM", Integer)
    nb_heure_tp = Column("nbHeureTP", Integer)
    nb_heure_td = Column("nbHeureTD", Integer)
    nb_heure_autonom = Column("nbHeureAutonom", Integer)

    cout_cm = Column("coutCM", Integer)
    cout_tp = Column("coutTP", Integer)
    cout_td = Column("coutTD", Integer)
    cout_autonomie = Column("coutAutonomie", Integer)
    cout_stage = Column("coutStage", Integer)
    cout_total = Column("coutTotal", Integer)

    id_parc = Column(
        "idParc", Integer, ForeignKey("PARCOURS.idParc")
    )
    id_sem = Column(
        "idSem", Integer, ForeignKey("SEMESTRE.idSem")
    )
    id_niv = Column(
        "idNiv", Integer, ForeignKey("NIVEAU.idNiv")
    )

    les_parc_cour = relationship("Parcours", back_populates="les_cour_parc")
    le_semestre = relationship("Semestre", back_populates="les_cour_sem")
    le_niveau = relationship("Niveau", back_populates="les_cour_niv")

    les_diciplines = relationship(
        "Dicipline",
        back_populates="les_cours",
        secondary=enseigner
    )

    def __init__(self, code_pn: str, mutualite: str, intitule: str, nb_group_cm: int, nb_group_tp: int, nb_group_td: int,
                 remarque: str, nb_heure_cm: int, nb_heure_tp: int, nb_heure_td: int, nb_heure_autonom: int,
                 cout_cm: int, cout_tp: int, cout_td: int, cout_autonomie: int, cout_stage: int, cout_total: int,
                 id_parc: int, id_sem: int, id_niv: int):
        self.code_pn = code_pn
        self.mutualite = mutualite
        self.intitule = intitule
        self.nb_group_cm = nb_group_cm
        self.nb_group_tp = nb_group_tp
        self.nb_group_td = nb_group_td
        self.remarque = remarque
        self.nb_heure_cm = nb_heure_cm
        self.nb_heure_tp = nb_heure_tp
        self.nb_heure_td = nb_heure_td
        self.nb_heure_autonom = nb_heure_autonom
        self.cout_cm = cout_cm
        self.cout_tp = cout_tp
        self.cout_td = cout_td
        self.cout_autonomie = cout_autonomie
        self.cout_stage = cout_stage
        self.cout_total = cout_total
        self.id_parc = id_parc
        self.id_sem = id_sem
        self.id_niv = id_niv

    def get_code_pn(self) -> str:
        return self.code_pn

    def set_code_pn(self, code_pn: str):
        self.code_pn = code_pn

    def get_mutualite(self) -> str:
        return self.mutualite

    def set_mutualite(self, mutualite: str):
        self.mutualite = mutualite

    def get_intitule(self) -> str:
        return self.intitule

    def set_intitule(self, intitule: str):
        self.intitule = intitule

    def get_nb_group_cm(self) -> int:
        return self.nb_group_cm

    def set_nb_group_cm(self, nb_group_cm: int):
        self.nb_group_cm = nb_group_cm

    def get_nb_group_tp(self) -> int:
        return self.nb_group_tp

    def set_nb_group_tp(self, nb_group_tp: int):
        self.nb_group_tp = nb_group_tp

    def get_nb_group_td(self) -> int:
        return self.nb_group_td

    def set_nb_group_td(self, nb_group_td: int):
        self.nb_group_td = nb_group_td

    def get_remarque(self) -> str:
        return self.remarque

    def set_remarque(self, remarque: str):
        self.remarque = remarque

    def get_nb_heure_cm(self) -> int:
        return self.nb_heure_cm

    def set_nb_heure_cm(self, nb_heure_cm: int):
        self.nb_heure_cm = nb_heure_cm

    def get_nb_heure_tp(self) -> int:
        return self.nb_heure_tp

    def set_nb_heure_tp(self, nb_heure_tp: int):
        self.nb_heure_tp = nb_heure_tp

    def get_nb_heure_td(self) -> int:
        return self.nb_heure_td

    def set_nb_heure_td(self, nb_heure_td: int):
        self.nb_heure_td = nb_heure_td

    def get_nb_heure_autonom(self) -> int:
        return self.nb_heure_autonom

    def set_nb_heure_autonom(self, nb_heure_autonom: int):
        self.nb_heure_autonom = nb_heure_autonom

    def get_cout_cm(self) -> int:
        return self.cout_cm

    def set_cout_cm(self, cout_cm: int):
        self.cout_cm = cout_cm

    def get_cout_tp(self) -> int:
        return self.cout_tp

    def set_cout_tp(self, cout_tp: int):
        self.cout_tp = cout_tp

    def get_cout_td(self) -> int:
        return self.cout_td

    def set_cout_td(self, cout_td: int):
        self.cout_td = cout_td

    def get_cout_autonomie(self) -> int:
        return self.cout_autonomie

    def set_cout_autonomie(self, cout_autonomie: int):
        self.cout_autonomie = cout_autonomie

    def get_cout_stage(self) -> int:
        return self.cout_stage

    def set_cout_stage(self, cout_stage: int):
        self.cout_stage = cout_stage

    def get_cout_total(self) -> int:
        return self.cout_total

    def set_cout_total(self, cout_total: int):
        self.cout_total = cout_total

    def get_id_parc(self) -> int:
        return self.id_parc

    def set_id_parc(self, id_parc: int):
        self.id_parc = id_parc

    def get_id_sem(self) -> int:
        return self.id_sem

    def set_id_sem(self, id_sem: int):
        self.id_sem = id_sem

    def get_id_niv(self) -> int:
        return self.id_niv

    def set_id_niv(self, id_niv: int):
        self.id_niv = id_niv

    def __str__(self) -> str:
        return f"Code PN: {self.code_pn} | Intitulé: {self.intitule}"

    def __repr__(self) -> str:
        return self.__str__()


class Dicipline(Base):
    __tablename__ = "DICIPLINE"

    code_CNU = Column("codeCNU", Text, primary_key=True)
    nom_dicipline = Column("nomDicipline", Text)

    les_cours = relationship(
        "Cours",
        back_populates="les_diciplines",
        secondary=enseigner
    )

    def __init__(self,code_CNU: str, nom_dicipline: str):
        self.code_CNU = code_CNU
        self.nom_dicipline = nom_dicipline

    def get_code_CNU(self) -> str:
        return self.code_CNU

    def set_code_CNU(self, code_CNU: str):
        self.code_CNU = code_CNU

    def get_nom_dicipline(self) -> str:
        return self.nom_dicipline

    def set_nom_dicipline(self, nom_dicipline: str):
        self.nom_dicipline = nom_dicipline

    def __str__(self) -> str:
        return f"Code CNU: {self.code_CNU} | Nom: {self.nom_dicipline}"

    def __repr__(self) -> str:
        return self.__str__()
