import sqlalchemy
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import Connection
from sqlalchemy.orm import Session

import tables_ORM
from tables_ORM import Departement, Niveau, Semestre, Parcours, Cours, Dicipline, Appartenir

class InteractBD:
    def __init__(self, user: str, password: str, database: str):
        engine = self.__get_engine(user, password, database)
        
        tables_ORM.Base.metadata.drop_all(bind=engine)
        tables_ORM.Base.metadata.create_all(engine)

        self.session = Session(engine)

    def __get_engine(user: str, password: str, database: str) -> Connection:
        try:
            engine = sqlalchemy.create_engine('mysql://' + user + ':' + password + '@servinfo-maria/' + database)
            return engine
        except Exception:
            print("Erreur de connextion")


    def get_instance_with_pk(self, table_cible: type, pk_cible: int):
        try:
            return self.session.get(table_cible, pk_cible)
        except SQLAlchemyError:
            print("Clé incorrect")

    def insert_departement(self, code_dpt: str, nom_dpt: str):
        try:
            self.session.add(Departement(code_dpt, nom_dpt))
            self.session.commit()
        except SQLAlchemyError:
            self.session.rollback()
            print("Insertion impossible")

    def insert_niveau(self, id_niv: int, nom_niv: str, nb_apprenti: int, nb_initial: int, nb_etu: int):
        try:
            self.session.add(Niveau(id_niv, nom_niv, nb_apprenti, nb_initial, nb_etu))
            self.session.commit()
        except SQLAlchemyError:
            self.session.rollback()
            print("Insertion impossible")

    def insert_semestre(self, id_sem: int, nom_sem: str):
        try:
            self.session.add(Semestre(id_sem, nom_sem))
            self.session.commit()
        except SQLAlchemyError:
            self.session.rollback()
            print("Insertion impossible")

    def insert_parcours(self, id_parc: int, nom_parc: str):
        try:
            self.session.add(Parcours(id_parc, nom_parc))
            self.session.commit()
        except SQLAlchemyError:
            self.session.rollback()
            print("Insertion impossible")

    def insert_appartenir(self, id_niv: int, id_sem: int, id_parc: int):
        try:
            self.session.add(Appartenir(id_niv, id_sem, id_parc))
            self.session.commit()
        except SQLAlchemyError:
            self.session.rollback()
            print("Insertion impossible")

    def insert_cours_base(self, code_PN: str, mutualite: str, intitule: str):
        try:
            self.session.add(Appartenir(code_PN, mutualite, intitule, 0, 0, 0, "", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
            self.session.commit()
        except SQLAlchemyError:
            self.session.rollback()
            print("Insertion impossible")

    def insert_cours(self, code_PN: str, mutualite: str, intitule: str, nb_group_cm: int, nb_group_tp: int, nb_group_td: int,
                     remarque: str, nb_heure_cm: int, nb_heure_tp: int, nb_heure_td: int, nb_heure_autonom: int,
                     cout_cm: int, cout_tp: int, cout_td: int, cout_autonomie: int, cout_stage: int, cout_total: int,
                     id_parc: int, id_sem: int, id_niv: int):
        try:
            self.session.add(
                Appartenir(code_PN, mutualite, intitule, nb_group_cm, nb_group_tp, nb_group_td, remarque, nb_heure_cm, nb_heure_tp,
                           nb_heure_td, nb_heure_autonom, cout_cm, cout_tp, cout_td, cout_autonomie, cout_stage, cout_total, id_parc,
                           id_sem, id_niv)
            )
            self.session.commit()
        except SQLAlchemyError:
            self.session.rollback()
            print("Insertion impossible")

    def insert_dicipline(self, code_CNU: str, nom_dicipline: str):
        try:
            self.session.add(Dicipline(code_CNU, nom_dicipline))
            self.session.commit()
        except SQLAlchemyError:
            self.session.rollback()
            print("Insertion impossible")