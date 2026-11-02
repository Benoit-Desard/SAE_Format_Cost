from typing import Any, TypeVar

import sqlalchemy
from sqlalchemy import select
from sqlalchemy.engine import Engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from Application.src.sql import tables_ORM
from Application.src.sql.tables_ORM import (
    Appartenir,
    Cours,
    Departement,
    Discipline,
    Enseigner,
    InformationsDep,
    InformationsNiv,
    NbHeureResrc,
    Niveau,
    Parcours,
    Semestre,
)


Model = TypeVar("Model")


class InteractBD:
    def __init__(self, user: str, password: str, database: str):
        engine = self.__get_engine(user, password, database)
        tables_ORM.Base.metadata.create_all(engine)
        self.session = Session(engine)

    @staticmethod
    def __get_engine(user: str, password: str, database: str) -> Engine:
        return sqlalchemy.create_engine(
            f"mysql://{user}:{password}@servinfo-maria/{database}"
        )

    def get_all(self, table: type[Model]) -> list[Model]:
        return list(self.session.scalars(select(table)).all())

    def get_by_pk(self, table: type[Model], primary_key: Any) -> Model | None:
        return self.session.get(table, primary_key)

    def get_instance_with_pk(
        self, table_cible: type[Model], pk_cible: Any
    ) -> Model | None:
        return self.get_by_pk(table_cible, pk_cible)

    def get_appartenir(self) -> list[Appartenir]:
        return self.get_all(Appartenir)

    def get_cours(self) -> list[Cours]:
        return self.get_all(Cours)

    def get_departements(self) -> list[Departement]:
        return self.get_all(Departement)

    def get_disciplines(self) -> list[Discipline]:
        return self.get_all(Discipline)

    def get_enseigner(self) -> list[Enseigner]:
        return self.get_all(Enseigner)

    def get_informations_dep(self) -> list[InformationsDep]:
        return self.get_all(InformationsDep)

    def get_informations_niv(self) -> list[InformationsNiv]:
        return self.get_all(InformationsNiv)

    def get_nb_heure_resrc(self) -> list[NbHeureResrc]:
        return self.get_all(NbHeureResrc)

    def get_niveaux(self) -> list[Niveau]:
        return self.get_all(Niveau)

    def get_parcours(self) -> list[Parcours]:
        return self.get_all(Parcours)

    def get_semestres(self) -> list[Semestre]:
        return self.get_all(Semestre)

    def insert(self, table: type[Model], **values: Any) -> Model:
        instance = table(**values)
        try:
            self.session.add(instance)
            self.session.commit()
            self.session.refresh(instance)
            return instance
        except SQLAlchemyError:
            self.session.rollback()
            raise

    def insert_appartenir(
        self, id_parc: int, id_sem: int, id_niv: int
    ) -> Appartenir:
        return self.insert(
            Appartenir, id_parc=id_parc, id_sem=id_sem, id_niv=id_niv
        )

    def insert_cours(self, **values: Any) -> Cours:
        return self.insert(Cours, **values)

    def insert_departement(self, **values: Any) -> Departement:
        return self.insert(Departement, **values)

    def insert_discipline(self, **values: Any) -> Discipline:
        return self.insert(Discipline, **values)

    def insert_enseigner(self, code_pn: int, code_cnu: int) -> Enseigner:
        return self.insert(Enseigner, code_pn=code_pn, code_cnu=code_cnu)

    def insert_informations_dep(self, **values: Any) -> InformationsDep:
        return self.insert(InformationsDep, **values)

    def insert_informations_niv(self, **values: Any) -> InformationsNiv:
        return self.insert(InformationsNiv, **values)

    def insert_nb_heure_resrc(self, **values: Any) -> NbHeureResrc:
        return self.insert(NbHeureResrc, **values)

    def insert_niveau(self, **values: Any) -> Niveau:
        return self.insert(Niveau, **values)

    def insert_parcours(self, **values: Any) -> Parcours:
        return self.insert(Parcours, **values)

    def insert_semestre(self, **values: Any) -> Semestre:
        return self.insert(Semestre, **values)

    def insert_contenir(self, id_niv: int, id_dep: int) -> tables_ORM.Contenir:
        return self.insert(tables_ORM.Contenir, id_niv=id_niv, id_dep=id_dep)

    def close(self) -> None:
        self.session.close()
