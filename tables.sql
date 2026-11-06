SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS Appartenir;
DROP TABLE IF EXISTS Enseigner;
DROP TABLE IF EXISTS Evaluer;
DROP TABLE IF EXISTS Lier;
DROP TABLE IF EXISTS Inclure;
DROP TABLE IF EXISTS Informations_Niv;
DROP TABLE IF EXISTS Cours;
DROP TABLE IF EXISTS Epreuve;
DROP TABLE IF EXISTS UE;
DROP TABLE IF EXISTS Competence;
DROP TABLE IF EXISTS Niveau;
DROP TABLE IF EXISTS Departement;
DROP TABLE IF EXISTS Nb_Heure_Resrc;
DROP TABLE IF EXISTS Discipline;
DROP TABLE IF EXISTS Informations_Dep;
DROP TABLE IF EXISTS Parcours;
DROP TABLE IF EXISTS Semestre;
DROP TABLE IF EXISTS Contenir;

SET FOREIGN_KEY_CHECKS = 1;

CREATE TABLE Appartenir (
  PRIMARY KEY (id_Parc, id_Sem, id_Niv),
  id_Parc INT NOT NULL,
  id_Sem  INT NOT NULL,
  id_Niv  INT NOT NULL
);

CREATE TABLE Cours (
  PRIMARY KEY (id_Parc, id_Sem, id_Niv, Code_PN),
  id_Parc     INT NOT NULL,
  id_Sem      INT NOT NULL,
  id_Niv      INT NOT NULL,
  Code_PN     INT NOT NULL,
  Mutualite   VARCHAR(255),
  Intitule    VARCHAR(255),
  nb_Group_CM VARCHAR(255),
  nb_Group_TP VARCHAR(255),
  nb_Group_TD VARCHAR(255),
  Remarque    VARCHAR(255),
  id_Nb_HRsrc INT NOT NULL
);

CREATE TABLE Competence (
  PRIMARY KEY (id_Parc, id_Sem, id_Niv, Code_Comp),
  id_Parc INT NOT NULL,
  id_Sem  INT NOT NULL,
  id_Niv  INT NOT NULL,
  Code_Comp VARCHAR(255) NOT NULL,
  Nom_Comp VARCHAR(255),
  ECTS_Comp VARCHAR(255)
);

CREATE TABLE UE (
  PRIMARY KEY (Code_UE),
  Code_UE VARCHAR(255) NOT NULL,
  Nom_UE VARCHAR(255),
  ECTS_UE VARCHAR(255)
);

CREATE TABLE Epreuve (
  PRIMARY KEY (Code_Ep),
  Code_Ep INT AUTO_INCREMENT NOT NULL,
  Nom_Ep VARCHAR(255),
  Duree_Ep VARCHAR(255),
  Type_Ep VARCHAR(255)
);

CREATE TABLE Evaluer (
  PRIMARY KEY (id_Parc, id_Sem, id_Niv, Code_PN),
  id_Parc INT NOT NULL,
  id_Sem INT NOT NULL,
  id_Niv INT NOT NULL,
  Code_PN INT NOT NULL,
  Code_Ep INT NOT NULL
);

CREATE TABLE Lier (
  PRIMARY KEY (id_Parc, id_Sem, id_Niv, Code_PN, Code_Comp),
  id_Parc INT NOT NULL,
  id_Sem INT NOT NULL,
  id_Niv INT NOT NULL,
  Code_PN INT NOT NULL,
  Code_Comp VARCHAR(255) NOT NULL,
  poids VARCHAR(255)
);

CREATE TABLE Inclure (
  PRIMARY KEY (id_Parc, id_Sem, id_Niv, Code_Comp, Code_UE),
  id_Parc INT NOT NULL,
  id_Sem  INT NOT NULL,
  id_Niv  INT NOT NULL,
  Code_Comp VARCHAR(255) NOT NULL,
  Code_UE VARCHAR(255) NOT NULL
);

CREATE TABLE Departement (
  PRIMARY KEY (code_Dpt),
  code_Dpt    INT AUTO_INCREMENT NOT NULL,
  nom_Dep     VARCHAR(255),
  id_Info_Dep INT NOT NULL,
  UNIQUE (id_Info_Dep)
);

CREATE TABLE Discipline (
  PRIMARY KEY (code_CNU),
  code_CNU INT AUTO_INCREMENT NOT NULL
);

CREATE TABLE Enseigner (
  PRIMARY KEY (id_Parc, id_Sem, id_Niv, Code_PN, code_CNU),
  id_Parc INT NOT NULL,
  id_Sem INT NOT NULL,
  id_Niv INT NOT NULL,
  Code_PN  INT NOT NULL,
  code_CNU INT NOT NULL
);

CREATE TABLE Informations_Dep (
  PRIMARY KEY (id_Info_Dep),
  id_Info_Dep INT AUTO_INCREMENT NOT NULL,
  Annee_Univ  VARCHAR(255),
  Conseil_G   VARCHAR(255),
  CFVU        VARCHAR(255)
);

CREATE TABLE Informations_Niv (
  PRIMARY KEY (id_Info_Niv),
  id_Info_Niv INT AUTO_INCREMENT NOT NULL,
  VDI         VARCHAR(255),
  VET         VARCHAR(255),
  id_Niv      INT NOT NULL
);

CREATE TABLE Nb_Heure_Resrc (
  PRIMARY KEY (id_Nb_HRsrc),
  id_Nb_HRsrc          INT AUTO_INCREMENT NOT NULL,
  nb_Heure_CMinit      VARCHAR(255),
  nb_Heure_CMApp       VARCHAR(255),
  nb_Heure_TPinit      VARCHAR(255),
  nb_Heure_TPApp       VARCHAR(255),
  nb_Heure_TDInit      VARCHAR(255),
  nb_Heure_TDApp       VARCHAR(255),
  nb_Heure_Autonominit VARCHAR(255),
  nb_Heure_Autonom_App VARCHAR(255)
);

CREATE TABLE Niveau (
  PRIMARY KEY (id_Niv),
  id_Niv        INT AUTO_INCREMENT NOT NULL,
  nom_Niv       VARCHAR(255)
);

CREATE TABLE Parcours (
  PRIMARY KEY (id_Parc),
  id_Parc  INT AUTO_INCREMENT NOT NULL,
  nom_Parc VARCHAR(255)
);

CREATE TABLE Semestre (
  PRIMARY KEY (id_Sem),
  id_Sem  INT AUTO_INCREMENT NOT NULL,
  nom_Sem VARCHAR(255)
);

CREATE TABLE Contenir (
  PRIMARY KEY (id_Niv, id_Dep),
  id_Niv INT NOT NULL,
  id_Dep INT NOT NULL
);

ALTER TABLE Appartenir ADD FOREIGN KEY (id_Niv) REFERENCES Niveau (id_Niv);
ALTER TABLE Appartenir ADD FOREIGN KEY (id_Sem) REFERENCES Semestre (id_Sem);
ALTER TABLE Appartenir ADD FOREIGN KEY (id_Parc) REFERENCES Parcours (id_Parc);

ALTER TABLE Cours ADD FOREIGN KEY (id_Nb_HRsrc) REFERENCES Nb_Heure_Resrc (id_Nb_HRsrc);
ALTER TABLE Cours ADD FOREIGN KEY (id_Parc, id_Sem, id_Niv)
  REFERENCES Appartenir (id_Parc, id_Sem, id_Niv);

ALTER TABLE Competence ADD FOREIGN KEY (id_Parc, id_Sem, id_Niv)
  REFERENCES Appartenir (id_Parc, id_Sem, id_Niv);

ALTER TABLE Departement ADD FOREIGN KEY (id_Info_Dep) REFERENCES Informations_Dep (id_Info_Dep);

ALTER TABLE Enseigner ADD FOREIGN KEY (code_CNU) REFERENCES Discipline (code_CNU);
ALTER TABLE Enseigner ADD FOREIGN KEY (id_Parc, id_Sem, id_Niv, Code_PN)
  REFERENCES Cours (id_Parc, id_Sem, id_Niv, Code_PN);

ALTER TABLE Evaluer ADD FOREIGN KEY (id_Parc, id_Sem, id_Niv, Code_PN)
  REFERENCES Cours (id_Parc, id_Sem, id_Niv, Code_PN);
ALTER TABLE Evaluer ADD FOREIGN KEY (Code_Ep) REFERENCES Epreuve (Code_Ep);

ALTER TABLE Lier ADD FOREIGN KEY (id_Parc, id_Sem, id_Niv, Code_PN)
  REFERENCES Cours (id_Parc, id_Sem, id_Niv, Code_PN);
ALTER TABLE Lier ADD FOREIGN KEY (id_Parc, id_Sem, id_Niv, Code_Comp)
  REFERENCES Competence (id_Parc, id_Sem, id_Niv, Code_Comp);

ALTER TABLE Inclure ADD FOREIGN KEY (id_Parc, id_Sem, id_Niv, Code_Comp)
  REFERENCES Competence (id_Parc, id_Sem, id_Niv, Code_Comp);
ALTER TABLE Inclure ADD FOREIGN KEY (Code_UE) REFERENCES UE (Code_UE);

ALTER TABLE Informations_Niv ADD FOREIGN KEY (id_Niv) REFERENCES Niveau (id_Niv);

ALTER TABLE Contenir ADD FOREIGN KEY (id_Niv) REFERENCES Niveau (id_Niv);
ALTER TABLE Contenir ADD FOREIGN KEY (id_Dep) REFERENCES Departement (code_Dpt);