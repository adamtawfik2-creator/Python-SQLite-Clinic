-- Inserting data into Medecins
INSERT INTO Medecins (matricule_medecin, nom_medecin, prenom_medecin, date_recrutement_medecin, grade_medecin) VALUES
(101, 'Durand', 'Sophie', '2015-03-01', 'Senior'),
(102, 'Leroy', 'Marc', '2018-06-15', 'Junior'),
(103, 'Moreau', 'Isabelle', '2012-09-20', 'Senior');

-- Inserting data into Patients
INSERT INTO Patients (numero_patient, nom_patient, prenom_patient, date_naissance_patient, adresse_patient, numtel_patient, antécédantmédical_patient) VALUES
(1, 'Dupont', 'Jean', '1980-04-15', '123 rue de la Paix, Paris', 1234567890, 'Aucun'),
(2, 'Martin', 'Alice', '1992-07-22', '456 avenue des Champs, Lyon', 2345678901, 'Allergie aux noix'),
(3, 'Bernard', 'Lucas', '1989-11-12', '789 boulevard Liberté, Marseille', 3456789012, 'Diabète');

-- Inserting data into RendezVous_base
INSERT INTO RendezVous_base(numero_patient, matricule_medecin, date_rendez_vous) VALUES
(1, 101, '2023-05-01'),
(2, 102, '2023-05-02'),
(3, 103, '2023-05-03');

-- Inserting data into Ordonnances
INSERT INTO Ordonnances (numero_ordonnance, date_ordonnance, matricule_medecin) VALUES
(201, '2023-05-01', 101),
(202, '2023-05-02', 102),
(203, '2023-05-03', 103);

-- Inserting data into Medicamentsprescrits
INSERT INTO Medicamentsprescrits (numero_medicamentprescrit, nom_medicamentprescrit, dose_medicamentprescrit, nombreprisejour_medicamentprescrit, dureetraitement_medicamentprescrit, numero_ordonnance) VALUES
(301, 'Amoxicillin', '500mg', 3, 7, 201),
(302, 'Ibuprofen', '200mg', 4, 10, 202),
(303, 'Metformin', '500mg', 2, 30, 203);

-- Inserting data into FicheSoins
INSERT INTO FicheSoins (numero_fichesoin, date_fichesoin, matricule_medecin) VALUES
(401, '2023-05-01', 101),
(402, '2023-05-02', 102),
(403, '2023-05-03', 103);

-- Inserting data into AnalyseMedicals
INSERT INTO AnalyseMedicals (numero_analysemedical, nomdetermination_analysemedical, resultat_analysemedical, valeurnormal, numero_fichesoin) VALUES
(501, 'Glucose Blood Test', 'Normal', 100, 401),
(502, 'CBC', 'Slightly Low', 120, 402),
(503, 'Cholesterol', 'High', 190, 403);
