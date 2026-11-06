from sqlalchemy import ForeignKey, ForeignKeyConstraint, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass


class Appartenir(Base):
    __tablename__ = "Appartenir"

    id_parc: Mapped[int] = mapped_column(
        "id_Parc", Integer, ForeignKey("Parcours.id_Parc"), primary_key=True
    )
    id_sem: Mapped[int] = mapped_column(
        "id_Sem", Integer, ForeignKey("Semestre.id_Sem"), primary_key=True
    )
    id_niv: Mapped[int] = mapped_column(
        "id_Niv", Integer, ForeignKey("Niveau.id_Niv"), primary_key=True
    )

    parcours: Mapped["Parcours"] = relationship(back_populates="appartenances")
    semestre: Mapped["Semestre"] = relationship(back_populates="appartenances")
    niveau: Mapped["Niveau"] = relationship(back_populates="appartenances")
    cours: Mapped[list["Cours"]] = relationship(back_populates="appartenance")
    competences: Mapped[list["Competence"]] = relationship(
        back_populates="appartenance"
    )


class Cours(Base):
    __tablename__ = "Cours"

    id_parc: Mapped[int] = mapped_column("id_Parc", Integer, primary_key=True)
    id_sem: Mapped[int] = mapped_column("id_Sem", Integer, primary_key=True)
    id_niv: Mapped[int] = mapped_column("id_Niv", Integer, primary_key=True)
    code_pn: Mapped[int] = mapped_column(
        "Code_PN", Integer, primary_key=True, autoincrement=False
    )
    mutualite: Mapped[str | None] = mapped_column("Mutualite", String(255))
    intitule: Mapped[str | None] = mapped_column("Intitule", String(255))
    nb_group_cm: Mapped[str | None] = mapped_column("nb_Group_CM", String(255))
    nb_group_tp: Mapped[str | None] = mapped_column("nb_Group_TP", String(255))
    nb_group_td: Mapped[str | None] = mapped_column("nb_Group_TD", String(255))
    remarque: Mapped[str | None] = mapped_column("Remarque", String(255))
    id_nb_hrsrc: Mapped[int] = mapped_column(
        "id_Nb_HRsrc",
        Integer,
        ForeignKey("Nb_Heure_Resrc.id_Nb_HRsrc"),
    )
    __table_args__ = (
        ForeignKeyConstraint(
            ["id_Parc", "id_Sem", "id_Niv"],
            ["Appartenir.id_Parc", "Appartenir.id_Sem", "Appartenir.id_Niv"],
        ),
    )

    appartenance: Mapped["Appartenir"] = relationship(back_populates="cours")
    heures: Mapped["NbHeureResrc"] = relationship(back_populates="cours")
    disciplines: Mapped[list["Enseigner"]] = relationship(
        back_populates="cours", cascade="all, delete-orphan"
    )
    evaluation: Mapped["Evaluer | None"] = relationship(
        back_populates="cours", cascade="all, delete-orphan"
    )
    competences_liees: Mapped[list["Lier"]] = relationship(
        back_populates="cours", cascade="all, delete-orphan"
    )


class Competence(Base):
    __tablename__ = "Competence"

    id_parc: Mapped[int] = mapped_column("id_Parc", Integer, primary_key=True)
    id_sem: Mapped[int] = mapped_column("id_Sem", Integer, primary_key=True)
    id_niv: Mapped[int] = mapped_column("id_Niv", Integer, primary_key=True)
    code_comp: Mapped[str] = mapped_column(
        "Code_Comp", String(255), primary_key=True
    )
    nom_comp: Mapped[str | None] = mapped_column("Nom_Comp", String(255))
    ects_comp: Mapped[str | None] = mapped_column("ECTS_Comp", String(255))
    __table_args__ = (
        ForeignKeyConstraint(
            ["id_Parc", "id_Sem", "id_Niv"],
            ["Appartenir.id_Parc", "Appartenir.id_Sem", "Appartenir.id_Niv"],
        ),
    )

    appartenance: Mapped["Appartenir"] = relationship(
        back_populates="competences"
    )
    cours_lies: Mapped[list["Lier"]] = relationship(
        back_populates="competence", cascade="all, delete-orphan"
    )
    ues: Mapped[list["Inclure"]] = relationship(
        back_populates="competence", cascade="all, delete-orphan"
    )


class UE(Base):
    __tablename__ = "UE"

    code_ue: Mapped[str] = mapped_column("Code_UE", String(255), primary_key=True)
    nom_ue: Mapped[str | None] = mapped_column("Nom_UE", String(255))
    ects_ue: Mapped[str | None] = mapped_column("ECTS_UE", String(255))

    competences: Mapped[list["Inclure"]] = relationship(
        back_populates="ue", cascade="all, delete-orphan"
    )


class Epreuve(Base):
    __tablename__ = "Epreuve"

    code_ep: Mapped[int] = mapped_column(
        "Code_Ep", Integer, primary_key=True, autoincrement=True
    )
    nom_ep: Mapped[str | None] = mapped_column("Nom_Ep", String(255))
    duree_ep: Mapped[str | None] = mapped_column("Duree_Ep", String(255))
    type_ep: Mapped[str | None] = mapped_column("Type_Ep", String(255))

    cours_evalues: Mapped[list["Evaluer"]] = relationship(
        back_populates="epreuve", cascade="all, delete-orphan"
    )


class Evaluer(Base):
    __tablename__ = "Evaluer"

    id_parc: Mapped[int] = mapped_column("id_Parc", Integer, primary_key=True)
    id_sem: Mapped[int] = mapped_column("id_Sem", Integer, primary_key=True)
    id_niv: Mapped[int] = mapped_column("id_Niv", Integer, primary_key=True)
    code_pn: Mapped[int] = mapped_column(
        "Code_PN", Integer, primary_key=True
    )
    code_ep: Mapped[int] = mapped_column(
        "Code_Ep", Integer, ForeignKey("Epreuve.Code_Ep"), nullable=False
    )
    __table_args__ = (
        ForeignKeyConstraint(
            ["id_Parc", "id_Sem", "id_Niv", "Code_PN"],
            [
                "Cours.id_Parc",
                "Cours.id_Sem",
                "Cours.id_Niv",
                "Cours.Code_PN",
            ],
        ),
    )

    cours: Mapped["Cours"] = relationship(back_populates="evaluation")
    epreuve: Mapped["Epreuve"] = relationship(back_populates="cours_evalues")


class Lier(Base):
    __tablename__ = "Lier"

    id_parc: Mapped[int] = mapped_column("id_Parc", Integer, primary_key=True)
    id_sem: Mapped[int] = mapped_column("id_Sem", Integer, primary_key=True)
    id_niv: Mapped[int] = mapped_column("id_Niv", Integer, primary_key=True)
    code_pn: Mapped[int] = mapped_column(
        "Code_PN", Integer, primary_key=True
    )
    code_comp: Mapped[str] = mapped_column(
        "Code_Comp", String(255), primary_key=True
    )
    poids: Mapped[str | None] = mapped_column("poids", String(255))
    __table_args__ = (
        ForeignKeyConstraint(
            ["id_Parc", "id_Sem", "id_Niv", "Code_PN"],
            [
                "Cours.id_Parc",
                "Cours.id_Sem",
                "Cours.id_Niv",
                "Cours.Code_PN",
            ],
        ),
        ForeignKeyConstraint(
            ["id_Parc", "id_Sem", "id_Niv", "Code_Comp"],
            [
                "Competence.id_Parc",
                "Competence.id_Sem",
                "Competence.id_Niv",
                "Competence.Code_Comp",
            ],
        ),
    )

    cours: Mapped["Cours"] = relationship(back_populates="competences_liees")
    competence: Mapped["Competence"] = relationship(back_populates="cours_lies")


class Inclure(Base):
    __tablename__ = "Inclure"

    id_parc: Mapped[int] = mapped_column("id_Parc", Integer, primary_key=True)
    id_sem: Mapped[int] = mapped_column("id_Sem", Integer, primary_key=True)
    id_niv: Mapped[int] = mapped_column("id_Niv", Integer, primary_key=True)
    code_comp: Mapped[str] = mapped_column(
        "Code_Comp", String(255), primary_key=True
    )
    code_ue: Mapped[str] = mapped_column(
        "Code_UE", String(255), ForeignKey("UE.Code_UE"), primary_key=True
    )
    __table_args__ = (
        ForeignKeyConstraint(
            ["id_Parc", "id_Sem", "id_Niv", "Code_Comp"],
            [
                "Competence.id_Parc",
                "Competence.id_Sem",
                "Competence.id_Niv",
                "Competence.Code_Comp",
            ],
        ),
    )

    competence: Mapped["Competence"] = relationship(back_populates="ues")
    ue: Mapped["UE"] = relationship(back_populates="competences")

class Discipline(Base):
    __tablename__ = "Discipline"

    code_cnu: Mapped[int] = mapped_column("code_CNU", Integer, primary_key=True)

    enseignements: Mapped[list["Enseigner"]] = relationship(
        back_populates="discipline", cascade="all, delete-orphan"
    )


class Enseigner(Base):
    __tablename__ = "Enseigner"

    id_parc: Mapped[int] = mapped_column("id_Parc", Integer, primary_key=True)
    id_sem: Mapped[int] = mapped_column("id_Sem", Integer, primary_key=True)
    id_niv: Mapped[int] = mapped_column("id_Niv", Integer, primary_key=True)
    code_pn: Mapped[int] = mapped_column(
        "Code_PN", Integer, primary_key=True
    )
    code_cnu: Mapped[int] = mapped_column(
        "code_CNU", Integer, ForeignKey("Discipline.code_CNU"), primary_key=True
    )
    __table_args__ = (
        ForeignKeyConstraint(
            ["id_Parc", "id_Sem", "id_Niv", "Code_PN"],
            [
                "Cours.id_Parc",
                "Cours.id_Sem",
                "Cours.id_Niv",
                "Cours.Code_PN",
            ],
        ),
    )

    cours: Mapped["Cours"] = relationship(back_populates="disciplines")
    discipline: Mapped["Discipline"] = relationship(back_populates="enseignements")


class InformationsDep(Base):
    __tablename__ = "Informations_Dep"

    id_info_dep: Mapped[int] = mapped_column(
        "id_Info_Dep", Integer, primary_key=True
    )
    annee_univ: Mapped[str | None] = mapped_column("Annee_Univ", String(255))
    conseil_g: Mapped[str | None] = mapped_column("Conseil_G", String(255))
    cfvu: Mapped[str | None] = mapped_column("CFVU", String(255))

    departement: Mapped["Departement"] = relationship(back_populates="informations")


class InformationsNiv(Base):
    __tablename__ = "Informations_Niv"

    id_info_niv: Mapped[int] = mapped_column(
        "id_Info_Niv", Integer, primary_key=True
    )
    vdi: Mapped[str | None] = mapped_column("VDI", String(255))
    vet: Mapped[str | None] = mapped_column("VET", String(255))
    id_niv: Mapped[int] = mapped_column(
        "id_Niv", Integer, ForeignKey("Niveau.id_Niv")
    )

    niveau: Mapped["Niveau"] = relationship(back_populates="informations")


class NbHeureResrc(Base):
    __tablename__ = "Nb_Heure_Resrc"

    id_nb_hrsrc: Mapped[int] = mapped_column(
        "id_Nb_HRsrc", Integer, primary_key=True
    )
    nb_heure_cminit: Mapped[str | None] = mapped_column(
        "nb_Heure_CMinit", String(255)
    )
    nb_heure_cmapp: Mapped[str | None] = mapped_column(
        "nb_Heure_CMApp", String(255)
    )
    nb_heure_tpinit: Mapped[str | None] = mapped_column(
        "nb_Heure_TPinit", String(255)
    )
    nb_heure_tpapp: Mapped[str | None] = mapped_column(
        "nb_Heure_TPApp", String(255)
    )
    nb_heure_tdinit: Mapped[str | None] = mapped_column(
        "nb_Heure_TDInit", String(255)
    )
    nb_heure_tdapp: Mapped[str | None] = mapped_column(
        "nb_Heure_TDApp", String(255)
    )
    nb_heure_autonominit: Mapped[str | None] = mapped_column(
        "nb_Heure_Autonominit", String(255)
    )
    nb_heure_autonom_app: Mapped[str | None] = mapped_column(
        "nb_Heure_Autonom_App", String(255)
    )

    cours: Mapped[list["Cours"]] = relationship(back_populates="heures")


class Niveau(Base):
    __tablename__ = "Niveau"

    id_niv: Mapped[int] = mapped_column("id_Niv", Integer, primary_key=True)
    nom_niv: Mapped[str | None] = mapped_column("nom_Niv", String(255))

    informations: Mapped[list["InformationsNiv"]] = relationship(
        back_populates="niveau"
    )
    appartenances: Mapped[list["Appartenir"]] = relationship(
        back_populates="niveau"
    )
    contenir: Mapped[list["Contenir"]] = relationship(
        back_populates="niveau"
    )

class Parcours(Base):
    __tablename__ = "Parcours"

    id_parc: Mapped[int] = mapped_column("id_Parc", Integer, primary_key=True)
    nom_parc: Mapped[str | None] = mapped_column("nom_Parc", String(255))

    appartenances: Mapped[list["Appartenir"]] = relationship(
        back_populates="parcours"
    )


class Semestre(Base):
    __tablename__ = "Semestre"

    id_sem: Mapped[int] = mapped_column("id_Sem", Integer, primary_key=True)
    nom_sem: Mapped[str | None] = mapped_column("nom_Sem", String(255))

    appartenances: Mapped[list["Appartenir"]] = relationship(
        back_populates="semestre"
    )

class Departement(Base):
    __tablename__ = "Departement"

    code_dpt: Mapped[int] = mapped_column("code_Dpt", Integer, primary_key=True)
    nom_dep: Mapped[str | None] = mapped_column("nom_Dep", String(255))
    id_info_dep: Mapped[int] = mapped_column(
        "id_Info_Dep",
        Integer,
        ForeignKey("Informations_Dep.id_Info_Dep"),
        unique=True,
    )

    informations: Mapped["InformationsDep"] = relationship(
        back_populates="departement"
    )
    contenir: Mapped[list["Contenir"]] = relationship(
        back_populates="departement" # <-- Doit pointer vers l'attribut 'departement' dans Contenir
    )


class Contenir(Base):
    __tablename__ = "Contenir"

    id_niv: Mapped[int] = mapped_column(
        "id_Niv", Integer, ForeignKey("Niveau.id_Niv"), primary_key=True
    )
    id_dep: Mapped[int] = mapped_column(
        "id_Dep", Integer, ForeignKey("Departement.code_Dpt"), primary_key=True
    )

    niveau: Mapped["Niveau"] = relationship(back_populates="contenir")
    departement: Mapped["Departement"] = relationship(back_populates="contenir") # <-- Le back_populates doit correspondre au nom de la relation dans Departement ('contenir')