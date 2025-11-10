DROP TABLE IF EXISTS Ordonnances;
DROP TABLE IF EXISTS Medecins;
DROP TABLE IF EXISTS Patients;
DROP TABLE IF EXISTS FicheSoins;
DROP TABLE IF EXISTS AnalyseMedicals;
DROP TABLE IF EXISTS RendezVous_base;
DROP TABLE IF EXISTS Medicamentsprescrits;
DROP VIEW IF EXISTS RendezVous_view;



CREATE TABLE Patients (
   numero_patient INTEGER  NOT NULL,
   nom_patient TEXT NOT NULL,
   prenom_patient TEXT NOT NULL,
   date_naissance_patient DATE NOT NULL,
   adresse_patient TEXT NOT NULL,
   numtel_patient INTEGER NOT NULL,
   antécédantmédical_patient TEXT NOT NULL,
   CONSTRAINT patient_c0 PRIMARY KEY (numero_patient)
);
CREATE TABLE Medecins (
   matricule_medecin INTEGER  NOT NULL,
   nom_medecin TEXT NOT NULL,
   prenom_medecin TEXT NOT NULL,
   date_recrutement_medecin DATE NOT NULL,
   grade_medecin TEXT NOT NULL,
    CONSTRAINT medecin_c0 PRIMARY KEY ( matricule_medecin)
);
CREATE TABLE RendezVous_base (
   numero_patient INTEGER NOT NULL,
   matricule_medecin INTEGER NOT NULL,
   date_rendez_vous DATE NOT NULL,
   CONSTRAINT rendez_vous_c0 PRIMARY KEY (numero_patient, matricule_medecin),
   CONSTRAINT fk_rendez_vous_numero_patient FOREIGN KEY (numero_patient) REFERENCES Patients(numero_patient),
   CONSTRAINT fk_rendez_vous_matricule_medecin FOREIGN KEY (matricule_medecin) REFERENCES Medecins(matricule_medecin)
);
CREATE TABLE Ordonnances (
   numero_ordonnance INTEGER  NOT NULL,
   date_ordonnance DATE NOT NULL,
   matricule_medecin INTEGER NOT NULL,
   CONSTRAINT ordonnance_c0 PRIMARY KEY (numero_ordonnance),
   CONSTRAINT fk_ordonnances FOREIGN KEY (matricule_medecin) REFERENCES Medecins(matricule_medecin)
);
CREATE TABLE Medicamentsprescrits (
   numero_medicamentprescrit INTEGER  NOT NULL,
   nom_medicamentprescrit TEXT NOT NULL,
   dose_medicamentprescrit TEXT NOT NULL,
   nombreprisejour_medicamentprescrit INTEGER NOT NULL,
   dureetraitement_medicamentprescrit INTEGER NOT NULL,
   numero_ordonnance INTEGER NOT NULL,
   CONSTRAINT medicament_c0 PRIMARY KEY (numero_medicamentprescrit),
   CONSTRAINT fk_numero_ordonnace FOREIGN KEY (numero_ordonnance) REFERENCES Ordonnances(numero_ordonnance)
);
CREATE TABLE FicheSoins (
   numero_fichesoin INTEGER NOT NULL,
   date_fichesoin DATE NOT NULL,
   matricule_medecin INTEGER NOT NULL,
   CONSTRAINT fichesoin_c0 PRIMARY KEY (numero_fichesoin),
   CONSTRAINT fk_fichesoins FOREIGN KEY (matricule_medecin) REFERENCES Medecins(matricule_medecin)
);
CREATE TABLE AnalyseMedicals (
   numero_analysemedical INTEGER NOT NULL,
   nomdetermination_analysemedical TEXT NOT NULL,
   resultat_analysemedical TEXT NOT NULL,
   valeurnormal INTEGER NOT NULL,
   numero_fichesoin INTEGER NOT NULL,
    CONSTRAINT analysemedical_c0 PRIMARY KEY (numero_analysemedical),
   CONSTRAINT fk_analysemedicals FOREIGN KEY (numero_fichesoin) REFERENCES FicheSoins(numero_fichesoin)
);

CREATE VIEW RendezVous_view(

    numero_patient ,

    matricule_medecin ,

    date_rendez_vous ,

    nb_personne_rendez_vous) AS

SELECT

    numero_patient ,

    matricule_medecin ,

    date_rendez_vous ,

    ROW_NUMBER() OVER(ORDER BY date_rendez_vous) AS nb_personne_rendez_vous

FROM

    RendezVous_base;
