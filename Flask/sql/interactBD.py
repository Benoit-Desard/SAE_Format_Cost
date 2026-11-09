import os
from typing import Any, TypeVar

import sqlalchemy
from sqlalchemy import URL, select
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session

from sql import tables_ORM
from sql.tables_ORM import (
    Appartenir,
    Competence,
    Cours,
    Departement,
    Discipline,
    Epreuve,
    Enseigner,
    Evaluer,
    Inclure,
    InformationsDep,
    InformationsNiv,
    Lier,
    NbHeureResrc,
    Niveau,
    Parcours,
    Semestre,
    UE,
    Contenir
)


Model = TypeVar("Model")


class InteractBD:
    def __init__(
        self,
        user: str | Engine,
        password: str | None = None,
        database: str | None = None,
    ):
        if isinstance(user, Engine):
            engine = user
        else:
            if password is None or database is None:
                raise ValueError(
                    "Le mot de passe et le nom de la base sont requis."
                )
            engine = self.__get_engine(user, password, database)
        tables_ORM.Base.metadata.create_all(engine)
        self.session = Session(engine)

    @staticmethod
    def __get_engine(user: str, password: str, database: str) -> Engine:
        """
        Crée et retourne un moteur SQLAlchemy pour se connecter à la base de données.
        Args:
            user (str): Le nom d'utilisateur pour la base de données.
            password (str): Le mot de passe pour la base de données.
            database (str): Le nom de la base de données.
        Returns:
            Engine: Un moteur SQLAlchemy configuré pour se connecter à la base de données.
        """
        return sqlalchemy.create_engine(
            URL.create(
                drivername="mysql+pymysql",
                username=user,
                password=password,
                host=os.environ.get("DATABASE_HOST", "servinfo-maria"),
                port=int(os.environ.get("DATABASE_PORT", "3306")),
                database=database,
            ),
            pool_pre_ping=True,
        )

    def get_all(self, table: type[Model]) -> list[Model]:
        """
        Récupère toutes les instances d'une table donnée.
        Args:
            table (type[Model]): La classe de modèle SQLAlchemy représentant la table.
        Returns:
            list[Model]: Une liste de toutes les instances de la table.
        """
        return list(self.session.scalars(select(table)).all())

    def get_by_pk(self, table: type[Model], primary_key: Any) -> Model | None:
        """
        Récupère une instance d'une table donnée en utilisant sa clé primaire.
        Args:
            table (type[Model]): La classe de modèle SQLAlchemy représentant la table.
            primary_key (Any): La valeur de la clé primaire de l'instance à récupérer.
        Returns:
            Model | None: L'instance correspondante si trouvée, sinon None.
        """
        return self.session.get(table, primary_key)

    def get_appartenir(self) -> list[Appartenir]:
        """
        Récupère toutes les instances de la table Appartenir.
        Returns:
            list[Appartenir]: Une liste de toutes les instances de la table Appartenir.
        """
        return self.get_all(Appartenir)

    def get_cours(
        self, dep: str | None = "", niv: str | None = "", parc: str | None = ""
    ) -> list[Cours]:
        """
        Récupère les cours correspondant aux filtres facultatifs.
        Returns:
            list[Cours]: Une liste de toutes les instances de la table Cours.
        """
        dep = "" if dep is None else dep
        niv = "" if niv is None else niv
        parc = "" if parc is None else parc
        
        if not (dep or niv or parc):
            return self.get_all(Cours)

        stmt = select(Cours).join(Cours.appartenance)
        filters = []
        niveau_joined = False

        if dep:
            stmt = (
                stmt.join(Appartenir.niveau)
                .join(Niveau.contenir)
                .join(Contenir.departement)
            )
            filters.append(Departement.nom_dep == dep)
            niveau_joined = True
        if niv:
            if not niveau_joined:
                stmt = stmt.join(Appartenir.niveau)
            filters.append(Niveau.nom_niv == niv)
        if parc:
            stmt = stmt.join(Appartenir.parcours)
            filters.append(Parcours.nom_parc == parc)

        return self.session.execute(stmt.where(*filters).distinct()).scalars().all()

    def get_competence(
        self, dep: str | None = "", niv: str | None = "", parc: str | None = ""
    ) -> list[Competence]:
        """
        Récupère les competence correspondant aux filtres facultatifs.
        Returns:
            list[Competence]: Une liste de toutes les instances de la table Competence.
        """
        dep = "" if dep is None else dep
        niv = "" if niv is None else niv
        parc = "" if parc is None else parc
        
        if not (dep or niv or parc):
            return self.get_all(Competence)

        stmt = select(Competence).join(Competence.appartenance)
        filters = []
        niveau_joined = False

        if dep:
            stmt = (
                stmt.join(Appartenir.niveau)
                .join(Niveau.contenir)
                .join(Contenir.departement)
            )
            filters.append(Departement.nom_dep == dep)
            niveau_joined = True
        if niv:
            if not niveau_joined:
                stmt = stmt.join(Appartenir.niveau)
            filters.append(Niveau.nom_niv == niv)
        if parc:
            stmt = stmt.join(Appartenir.parcours)
            filters.append(Parcours.nom_parc == parc)

        return self.session.execute(stmt.where(*filters).distinct()).scalars().all()

    def get_ue_competence(self, code_comp: str) -> list[str]:
        """
            Récupère les noms des UE liées à une compétence.
        """
        stmt = (
            select(UE.nom_ue)
            .join(UE.competences)
            .where(Inclure.code_comp == code_comp)
            .distinct()
        )
        return list(self.session.scalars(stmt).all())

    def get_departements(self) -> list[Departement]:
        """
        Récupère toutes les instances de la table Departement.
        Returns:
            list[Departement]: Une liste de toutes les instances de la table Departement.
        """
        return self.get_all(Departement)

    def get_disciplines(self) -> list[Discipline]:
        """
        Récupère toutes les instances de la table Discipline.
        Returns:
            list[Discipline]: Une liste de toutes les instances de la table Discipline.
        """
        return self.get_all(Discipline)

    def get_epreuves(self) -> list[Epreuve]:
        """
        Récupère toutes les instances de la table Epreuve.
        Returns:
            list[Epreuve]: Une liste de toutes les instances de la table Epreuve.
        """
        return self.get_all(Epreuve)

    def get_enseigner(self) -> list[Enseigner]:
        """
        Récupère toutes les instances de la table Enseigner.
        Returns:
            list[Enseigner]: Une liste de toutes les instances de la table Enseigner.
        """
        return self.get_all(Enseigner)

    def get_evaluer(self) -> list[Evaluer]:
        """
        Récupère toutes les instances de la table Evaluer.
        Returns:
            list[Evaluer]: Une liste de toutes les instances de la table Evaluer.
        """
        return self.get_all(Evaluer)

    def get_inclure(self) -> list[Inclure]:
        """
        Récupère toutes les instances de la table Inclure.
        Returns:
            list[Inclure]: Une liste de toutes les instances de la table Inclure.
        """
        return self.get_all(Inclure)

    def get_informations_dep(self) -> list[InformationsDep]:
        """
        Récupère toutes les instances de la table InformationsDep.
        Returns:
            list[InformationsDep]: Une liste de toutes les instances de la table InformationsDep.
        """
        return self.get_all(InformationsDep)

    def get_informations_niv(self) -> list[InformationsNiv]:
        """
        Récupère toutes les instances de la table InformationsNiv.
        Returns:
            list[InformationsNiv]: Une liste de toutes les instances de la table InformationsNiv.
        """
        return self.get_all(InformationsNiv)

    def get_lier(self) -> list[Lier]:
        """
        Récupère toutes les instances de la table Lier.
        Returns:
            list[Lier]: Une liste de toutes les instances de la table Lier.
        """
        return self.get_all(Lier)

    def get_nb_heure_resrc(self) -> list[NbHeureResrc]:
        """
        Récupère toutes les instances de la table NbHeureResrc.
        Returns:
            list[NbHeureResrc]: Une liste de toutes les instances de la table NbHeureResrc.
        """
        return self.get_all(NbHeureResrc)

    def get_niveaux(self) -> list[Niveau]:
        """
        Récupère toutes les instances de la table Niveau.
        Returns:
            list[Niveau]: Une liste de toutes les instances de la table Niveau.
        """
        return self.get_all(Niveau)

    def get_parcours(self) -> list[Parcours]:
        """
        Récupère toutes les instances de la table Parcours.
        Returns:
            list[Parcours]: Une liste de toutes les instances de la table Parcours.
        """
        return self.get_all(Parcours)

    def get_semestres(self) -> list[Semestre]:
        """
        Récupère toutes les instances de la table Semestre.
        Returns:
            list[Semestre]: Une liste de toutes les instances de la table Semestre.
        """
        return self.get_all(Semestre)

    def get_ues(self) -> list[UE]:
        """
        Récupère toutes les instances de la table UE.
        Returns:
            list[UE]: Une liste de toutes les instances de la table UE.
        """
        return self.get_all(UE)

    def insert(self, table: type[Model], **values: Any) -> Model:
        """
        Insère une nouvelle instance dans la table spécifiée avec les valeurs fournies.
        Args:
            table (type[Model]): La classe de modèle SQLAlchemy représentant la table.
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            Model: L'instance nouvellement créée et insérée dans la table.
        """
        instance = table(**values)
        self.session.add(instance)
        self.session.flush()
        self.session.refresh(instance)
        return instance

    def insert_appartenir(self, id_parc: int, id_sem: int, id_niv: int) -> Appartenir:
        """
        Insère une nouvelle instance dans la table Appartenir avec les valeurs fournies.
        Args:
            id_parc (int): L'identifiant du parcours.
            id_sem (int): L'identifiant du semestre.
            id_niv (int): L'identifiant du niveau.
        Returns:
            Appartenir: L'instance nouvellement créée et insérée dans la table Appartenir.
        """
        return self.insert(Appartenir, id_parc=id_parc, id_sem=id_sem, id_niv=id_niv)

    def insert_cours(self, **values: Any) -> Cours:
        """
        Insère une nouvelle instance dans la table Cours avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            Cours: L'instance nouvellement créée et insérée dans la table Cours.
        """
        return self.insert(Cours, **values)

    def get_next_code_pn(self) -> int:
        cours = self.get_cours()
        if not cours:
            return 1
        return max(cours_existant.code_pn for cours_existant in cours) + 1

    def insert_competence(self, **values: Any) -> Competence:
        """
        Insère une nouvelle instance dans la table Competence avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            Competence: L'instance nouvellement créée et insérée dans la table Competence.
        """
        return self.insert(Competence, **values)

    def insert_departement(self, **values: Any) -> Departement:
        """
        Insère une nouvelle instance dans la table Departement avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            Departement: L'instance nouvellement créée et insérée dans la table Departement.
        """
        return self.insert(Departement, **values)

    def insert_discipline(self, **values: Any) -> Discipline:
        """
        Insère une nouvelle instance dans la table Discipline avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            Discipline: L'instance nouvellement créée et insérée dans la table Discipline.
        """
        return self.insert(Discipline, **values)

    def insert_epreuve(self, **values: Any) -> Epreuve:
        """
        Insère une nouvelle instance dans la table Epreuve avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            Epreuve: L'instance nouvellement créée et insérée dans la table Epreuve.
        """
        return self.insert(Epreuve, **values)

    def insert_enseigner(self, id_parc: int, id_sem: int, id_niv: int, code_pn: int, code_cnu: int
    ) -> Enseigner:
        """
        Insère une nouvelle instance dans la table Enseigner avec les valeurs fournies.
        Args:
            code_pn (int): Le code du professeur.
            code_cnu (int): Le code de la compétence.
        Returns:
            Enseigner: L'instance nouvellement créée et insérée dans la table Enseigner.
        """
        return self.insert(
            Enseigner,
            id_parc=id_parc,
            id_sem=id_sem,
            id_niv=id_niv,
            code_pn=code_pn,
            code_cnu=code_cnu,
        )

    def insert_evaluer(
        self, id_parc: int, id_sem: int, id_niv: int, code_pn: int, code_ep: int
    ) -> Evaluer:
        """
        Insère une nouvelle instance dans la table Evaluer avec les valeurs fournies.
        Args:
            code_pn (int): Le code du professeur.
            code_ep (int): Le code de l'épreuve.
        Returns:
            Evaluer: L'instance nouvellement créée et insérée dans la table Evaluer.
        """
        return self.insert(
            Evaluer,
            id_parc=id_parc,
            id_sem=id_sem,
            id_niv=id_niv,
            code_pn=code_pn,
            code_ep=code_ep,
        )

    def insert_inclure(
        self,
        id_parc: int,
        id_sem: int,
        id_niv: int,
        code_comp: str,
        code_ue: str,
    ) -> Inclure:
        """
        Insère une nouvelle instance dans la table Inclure avec les valeurs fournies.
        Args:
            id_parc (int): L'identifiant du parcours.
            id_sem (int): L'identifiant du semestre.
            id_niv (int): L'identifiant du niveau.
            code_comp (str): Le code de la compétence.
            code_ue (str): Le code de l'UE.
        Returns:
            Inclure: L'instance nouvellement créée et insérée dans la table Inclure.
        """
        return self.insert(
            Inclure,
            id_parc=id_parc,
            id_sem=id_sem,
            id_niv=id_niv,
            code_comp=code_comp,
            code_ue=code_ue,
        )

    def insert_informations_dep(self, **values: Any) -> InformationsDep:
        """
        Insère une nouvelle instance dans la table InformationsDep avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            InformationsDep: L'instance nouvellement créée et insérée dans la table InformationsDep.
        """
        return self.insert(InformationsDep, **values)

    def insert_informations_niv(self, **values: Any) -> InformationsNiv:
        """
        Insère une nouvelle instance dans la table InformationsNiv avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            InformationsNiv: L'instance nouvellement créée et insérée dans la table InformationsNiv.
        """
        return self.insert(InformationsNiv, **values)

    def insert_lier(
        self,
        id_parc: int,
        id_sem: int,
        id_niv: int,
        code_pn: int,
        code_comp: str,
        poids: Any,
    ) -> Lier:
        """
        Insère une nouvelle instance dans la table Lier avec les valeurs fournies.
        Args:
            code_pn (int): Le code du professeur.
            code_comp (str): Le code de la compétence.
            poids (Any): Le poids associé à la relation.
        Returns:
            Lier: L'instance nouvellement créée et insérée dans la table Lier.
        """
        return self.insert(
            Lier,
            id_parc=id_parc,
            id_sem=id_sem,
            id_niv=id_niv,
            code_pn=code_pn,
            code_comp=code_comp,
            poids=poids,
        )

    def insert_nb_heure_resrc(self, **values: Any) -> NbHeureResrc:
        """
        Insère une nouvelle instance dans la table NbHeureResrc avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            NbHeureResrc: L'instance nouvellement créée et insérée dans la table NbHeureResrc.
        """
        return self.insert(NbHeureResrc, **values)

    def insert_niveau(self, **values: Any) -> Niveau:
        """
        Insère une nouvelle instance dans la table Niveau avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            Niveau: L'instance nouvellement créée et insérée dans la table Niveau.
        """
        return self.insert(Niveau, **values)

    def insert_parcours(self, **values: Any) -> Parcours:
        """
        Insère une nouvelle instance dans la table Parcours avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            Parcours: L'instance nouvellement créée et insérée dans la table Parcours.
        """
        return self.insert(Parcours, **values)

    def insert_semestre(self, **values: Any) -> Semestre:
        """
        Insère une nouvelle instance dans la table Semestre avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            Semestre: L'instance nouvellement créée et insérée dans la table Semestre.
        """
        return self.insert(Semestre, **values)

    def insert_ue(self, **values: Any) -> UE:
        """
        Insère une nouvelle instance dans la table UE avec les valeurs fournies.
        Args:
            **values (Any): Les valeurs à insérer dans la nouvelle instance.
        Returns:
            UE: L'instance nouvellement créée et insérée dans la table UE.
        """
        return self.insert(UE, **values)

    def insert_contenir(self, id_niv: int, id_dep: int) -> tables_ORM.Contenir:
        """
        Insère une nouvelle instance dans la table Contenir avec les valeurs fournies.
        Args:
            id_niv (int): L'identifiant du niveau.
            id_dep (int): L'identifiant du département.
        Returns:
            Contenir: L'instance nouvellement créée et insérée dans la table Contenir.
        """
        return self.insert(tables_ORM.Contenir, id_niv=id_niv, id_dep=id_dep)

    def close(self) -> None:
        """
        Ferme la session de la base de données.
        """
        self.session.close()
