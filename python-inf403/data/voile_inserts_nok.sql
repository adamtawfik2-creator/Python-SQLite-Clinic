-- Jeux de données NOK (ne doit pas marcher après avoir exécuté le jeux de données NOK)

-- Erreur : Patient sans numéro
INSERT INTO Patients VALUES (NULL, 'Dupont', 'Jean', '1980-01-01', '123 rue Liberté', 1234567890, 'Aucun');

-- Erreur : Médecin sans matricule
INSERT INTO Medecins VALUES (NULL, 'Doe', 'John', '2020-05-01', 'Senior');

-- Erreur : RendezVous avec un patient inconnu
INSERT INTO RendezVous_base VALUES (9999, 1, '2024-04-01');

-- Erreur : RendezVous avec un médecin inconnu
INSERT INTO RendezVous_base VALUES (1, 9999, '2024-04-01');

-- Erreur : Ordonnance avec un médecin inconnu
INSERT INTO Ordonnances VALUES (1, '2024-04-01', 9999);

-- Erreur : Medicamentsprescrits avec une ordonnance inconnue
INSERT INTO Medicamentsprescrits VALUES (1, 'Aspirine', '500mg', 3, 7, 9999);

-- Erreur : FicheSoins avec un médecin inconnu
INSERT INTO FicheSoins VALUES (1, '2024-04-01', 9999);

-- Erreur : AnalyseMedicals avec une fiche de soins inconnue
INSERT INTO AnalyseMedicals VALUES (1, 'Glucose', 'Normal', 100, 9999);

-- Erreur : Patient avec un numéro déjà existant (supposer que le numéro 1 existe déjà)
INSERT INTO Patients VALUES (1, 'Martin', 'Paul', '1975-03-15', '456 avenue Paix', 987654321, 'Diabète');

-- Erreur : Nom du patient manquant
INSERT INTO Patients VALUES (2, NULL, 'Lucie', '1992-07-25', '789 rue Victoire', 1122334455, 'Asthme');

-- Erreur : Numéro de téléphone du patient incorrect (supposons que cela doive être une valeur non nulle)
INSERT INTO Patients VALUES (3, 'Bernard', 'Sophie', '1988-11-11', '321 chemin Égalité', NULL, 'Hypertension');