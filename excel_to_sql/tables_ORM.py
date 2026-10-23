from sqlalchemy import ForeignKey, Integer, String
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
    cours: Mapped["Cours"] = relationship(back_populates="appartenances")


class Cours(Base):
    __tablename__ = "Cours"

    code_pn: Mapped[int] = mapped_column("Code_PN", Integer, primary_key=True)
    id_parc: Mapped[int] = mapped_column(
        "id_Parc", Integer, ForeignKey("Appartenir.id_Parc"), primary_key=True
    )
    id_sem: Mapped[int] = mapped_column(
        "id_Sem", Integer, ForeignKey("Appartenir.id_Sem"), primary_key=True
    )
    id_niv: Mapped[int] = mapped_column(
        "id_Niv", Integer, ForeignKey("Appartenir.id_Niv"), primary_key=True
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

    heures: Mapped["NbHeureResrc"] = relationship(back_populates="cours")
    disciplines: Mapped[list["Enseigner"]] = relationship(
        back_populates="cours", cascade="all, delete-orphan"
    )
    appartenances: Mapped["Appartenir"] = relationship(back_populates="cours")

class Discipline(Base):
    __tablename__ = "Discipline"

    code_cnu: Mapped[int] = mapped_column("code_CNU", Integer, primary_key=True)

    enseignements: Mapped[list["Enseigner"]] = relationship(
        back_populates="discipline", cascade="all, delete-orphan"
    )


class Enseigner(Base):
    __tablename__ = "Enseigner"

    code_pn: Mapped[int] = mapped_column(
        "Code_PN", Integer, ForeignKey("Cours.Code_PN"), primary_key=True
    )
    code_cnu: Mapped[int] = mapped_column(
        "code_CNU", Integer, ForeignKey("Discipline.code_CNU"), primary_key=True
    )

    cours: Mapped["Cours"] = relationship(back_populates="disciplines")
    discipline: Mapped["Discipline"] = relationship(back_populates="enseignements")


class InformationsDep(Base):
    __tablename__ = "Informations_Dep"

    id_info_dep: Mapped[int] = mapped_column(
        "id_Info_Dep", Integer, primary_key=True
    )
    annee_univ: Mapped[str | None] = mapped_column("Annee_Univ", String(42))
    conseil_g: Mapped[str | None] = mapped_column("Conseil_G", String(42))
    cfvu: Mapped[str | None] = mapped_column("CFVU", String(42))

    departement: Mapped["Departement"] = relationship(back_populates="informations")


class InformationsNiv(Base):
    __tablename__ = "Informations_Niv"

    id_info_niv: Mapped[int] = mapped_column(
        "id_Info_Niv", Integer, primary_key=True
    )
    vdi: Mapped[str | None] = mapped_column("VDI", String(42))
    vet: Mapped[str | None] = mapped_column("VET", String(42))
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
        "nb_Heure_CMinit", String(42)
    )
    nb_heure_cmapp: Mapped[str | None] = mapped_column(
        "nb_Heure_CMApp", String(42)
    )
    nb_heure_tpinit: Mapped[str | None] = mapped_column(
        "nb_Heure_TPinit", String(42)
    )
    nb_heure_tpapp: Mapped[str | None] = mapped_column(
        "nb_Heure_TPApp", String(42)
    )
    nb_heure_tdinit: Mapped[str | None] = mapped_column(
        "nb_Heure_TDInit", String(42)
    )
    nb_heure_tdapp: Mapped[str | None] = mapped_column(
        "nb_Heure_TDApp", String(42)
    )
    nb_heure_autonominit: Mapped[str | None] = mapped_column(
        "nb_Heure_Autonominit", String(42)
    )
    nb_heure_autonom_app: Mapped[str | None] = mapped_column(
        "nb_Heure_Autonom_App", String(42)
    )

    cours: Mapped[list["Cours"]] = relationship(back_populates="heures")


class Niveau(Base):
    __tablename__ = "Niveau"

    id_niv: Mapped[int] = mapped_column("id_Niv", Integer, primary_key=True)
    nom_niv: Mapped[str | None] = mapped_column("nom_Niv", String(42))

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
    nom_parc: Mapped[str | None] = mapped_column("nom_Parc", String(42))

    appartenances: Mapped[list["Appartenir"]] = relationship(
        back_populates="parcours"
    )


class Semestre(Base):
    __tablename__ = "Semestre"

    id_sem: Mapped[int] = mapped_column("id_Sem", Integer, primary_key=True)
    nom_sem: Mapped[str | None] = mapped_column("nom_Sem", String(42))

    appartenances: Mapped[list["Appartenir"]] = relationship(
        back_populates="semestre"
    )

class Departement(Base):
    __tablename__ = "Departement"

    code_dpt: Mapped[int] = mapped_column("code_Dpt", Integer, primary_key=True)
    nom_dep: Mapped[str | None] = mapped_column("nom_Dep", String(42))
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

Dicipline = Discipline
