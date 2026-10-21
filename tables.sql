SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS CONTENIR;
DROP TABLE IF EXISTS SPECIALISER;
DROP TABLE IF EXISTS APPRENDRE;
DROP TABLE IF EXISTS ENSEIGNER;
DROP TABLE IF EXISTS DEPARTEMENT;
DROP TABLE IF EXISTS NIVEAU;
DROP TABLE IF EXISTS PARCOURS;
DROP TABLE IF EXISTS SEMESTRE;
DROP TABLE IF EXISTS HORAIRES;
DROP TABLE IF EXISTS COURS;
DROP TABLE IF EXISTS COUTS;
DROP TABLE IF EXISTS DISCIPLINE;

SET FOREIGN_KEY_CHECKS = 1;

CREATE TABLE DEPARTEMENT(
    codeDpt VARCHAR(3) PRIMARY KEY,
    nomDep VARCHAR(6)
);

CREATE TABLE NIVEAU(
    idNiv INT,
    codeDpt VARCHAR(3),
    nomNiv VARCHAR(4),
    nbApprenti INT,
    nbInitial INT,
    nbEtu INT CHECK ((nbApprenti + nbInitial) <= nbEtu),
    PRIMARY KEY (codeDpt, idNiv),
    FOREIGN KEY(codeDpt) REFERENCES DEPARTEMENT(codeDpt)
);


CREATE TABLE PARCOURS(
    idParc INT PRIMARY KEY,
    nomParc VARCHAR(5)
);

CREATE TABLE SEMESTRE(
    idSem INT PRIMARY KEY,
    nomSem VARCHAR(4)
);

CREATE TABLE HORAIRES(
    idHor INT PRIMARY KEY,
    nbHeureCM DECIMAL(6,2),
    nbHeureTP DECIMAL(6,2),
    nbHeureTD DECIMAL(6,2),
    nbHeureAutonom DECIMAL(6,2)
);

CREATE TABLE COURS(
    codePN VARCHAR(20),
    codeDpt VARCHAR(3),
    idNiv INT,
    idParc INT,
    idSem INT,
    intitule VARCHAR(60),
    mutualite CHAR,
    nbGroupTD INT,
    nbGroupTP INT,
    nbGroupCM INT,
    remarque VARCHAR(100),
    idHor INT,
    coutCM DECIMAL(6,2),
    coutTP DECIMAL(6,2),
    coutTD DECIMAL(6,2),
    coutAutonomie DECIMAL(6,2),
    coutStage DECIMAL(6,2),
    coutTotal DECIMAL(6,2),
    PRIMARY KEY(codePN,codeDpt,idNiv,idParc,idSem),
    FOREIGN KEY(codeDpt, idNiv) REFERENCES NIVEAU(codeDpt, idNiv),
    FOREIGN KEY(idParc) REFERENCES PARCOURS(idParc),
    FOREIGN KEY(idSem) REFERENCES SEMESTRE(idSem),
    FOREIGN KEY(idHor) REFERENCES HORAIRES(idHor)
);

CREATE TABLE DISCIPLINE(
    codeCNU INT, -- dans le tableur c'est un nb à virgule, mais il faut que l'app ajoute 2 ligne distincte.
    nomDisipline VARCHAR(150)
);

CREATE TABLE ENSEIGNER(
    codePN VARCHAR(20),
    codeDpt VARCHAR(3),
    idNiv INT,
    idParc INT,
    idSem INT,
    codeCNU INT,
    PRIMARY KEY (codePN,codeDpt,idNiv,idParc,idSem,codeCNU)
);
