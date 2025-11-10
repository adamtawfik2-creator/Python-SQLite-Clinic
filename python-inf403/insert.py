import sqlite3
from datetime import datetime


def insert_patient(conn):
    try:
        cur = conn.cursor()
        numero_patient = int(input("Entrer le numéro du patient : "))
        nom_patient = input("Entrer le nom du patient : ")
        prenom_patient = input("Entrer le prénom du patient : ")
        date_naissance_patient = input("Entrer la date de naissance du patient (AAAA-MM-JJ) : ")
        adresse_patient = input("Entrer l'adresse du patient : ")
        numtel_patient = int(input("Entrer le numéro de téléphone du patient : "))
        antecedent_medical_patient = input("Entrer les antécédents médicaux du patient : ")

        cur.execute("""
            INSERT INTO Patients (numero_patient, nom_patient, prenom_patient, date_naissance_patient, adresse_patient, numtel_patient,  antécédantmédical_patient )
            VALUES (?, ?, ?, ?, ?, ?, ?);
        """, (numero_patient, nom_patient, prenom_patient, date_naissance_patient, adresse_patient, numtel_patient,
              antecedent_medical_patient))
        conn.commit()
        print("Patient inséré avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer une valeur correcte.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)


def insert_medecin(conn):
    try:
        cur = conn.cursor()
        matricule_medecin = int(input("Entrer le matricule du médecin : "))
        nom_medecin = input("Entrer le nom du médecin : ")
        prenom_medecin = input("Entrer le prénom du médecin : ")
        date_recrutement_medecin = input("Entrer la date de recrutement du médecin (AAAA-MM-JJ) : ")
        grade_medecin = input("Entrer le grade du médecin : ")

        cur.execute("""
            INSERT INTO Medecins (matricule_medecin, nom_medecin, prenom_medecin, date_recrutement_medecin, grade_medecin)
            VALUES (?, ?, ?, ?, ?);
        """, (matricule_medecin, nom_medecin, prenom_medecin, date_recrutement_medecin, grade_medecin))
        conn.commit()
        print("Médecin inséré avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer une valeur correcte.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)


def insert_rendez_vous(conn):
    try:
        cur = conn.cursor()
        numero_patient = int(input("Entrer le numéro du patient pour le rendez-vous : "))
        matricule_medecin = int(input("Entrer le matricule du médecin pour le rendez-vous : "))
        date_rendez_vous = input("Entrer la date du rendez-vous (AAAA-MM-JJ) : ")

        cur.execute("""
            INSERT INTO RendezVous_base (numero_patient, matricule_medecin, date_rendez_vous)
            VALUES (?, ?, ?);
        """, (numero_patient, matricule_medecin, date_rendez_vous))
        conn.commit()
        print("Rendez-vous programmé avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer une valeur correcte.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)


def insert_ordonnance(conn):
    try:
        cur = conn.cursor()
        numero_ordonnance = int(input("Entrer le numéro de l'ordonnance : "))
        date_ordonnance = input("Entrer la date de l'ordonnance (AAAA-MM-JJ) : ")
        matricule_medecin = int(input("Entrer le matricule du médecin : "))

        cur.execute("""
            INSERT INTO Ordonnances (numero_ordonnance, date_ordonnance, matricule_medecin)
            VALUES (?, ?, ?);
        """, (numero_ordonnance, date_ordonnance, matricule_medecin))
        conn.commit()
        print("Ordonnance insérée avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer une valeur correcte.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)


def insert_fiche_soins(conn):
    try:
        cur = conn.cursor()
        numero_fichesoin = int(input("Entrer le numéro de la fiche de soin : "))
        date_fichesoin = input("Entrer la date de la fiche de soin (AAAA-MM-JJ) : ")
        matricule_medecin = int(input("Entrer le matricule du médecin : "))

        cur.execute("""
            INSERT INTO FicheSoins (numero_fichesoin, date_fichesoin, matricule_medecin)
            VALUES (?, ?, ?);
        """, (numero_fichesoin, date_fichesoin, matricule_medecin))
        conn.commit()
        print("Fiche de soin insérée avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer une valeur correcte.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)


def insert_analyse_medical(conn):
    try:
        cur = conn.cursor()
        numero_analysemedical = int(input("Entrer le numéro de l'analyse médicale : "))
        nom_determination = input("Entrer le nom de la détermination : ")
        resultat_analysemedical = input("Entrer le résultat de l'analyse : ")
        valeur_normal = int(input("Entrer la valeur normale : "))
        numero_fichesoin = int(input("Entrer le numéro de la fiche de soin associée : "))

        cur.execute("""
            INSERT INTO AnalyseMedicals (numero_analysemedical, nomdetermination_analysemedical, resultat_analysemedical, valeurnormal, numero_fichesoin)
            VALUES (?, ?, ?, ?, ?);
        """, (numero_analysemedical, nom_determination, resultat_analysemedical, valeur_normal, numero_fichesoin))
        conn.commit()
        print("Analyse médicale insérée avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer une valeur correcte.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)

def insert_medicament_prescrit(conn):
    try:
        cur = conn.cursor()
        numero_medicamentprescrit = int(input("Entrer le numéro du médicament prescrit : "))
        nom_medicamentprescrit = input("Entrer le nom du médicament prescrit : ")
        dose_medicamentprescrit = input("Entrer la dose du médicament prescrit : ")
        nombreprisejour_medicamentprescrit = int(input("Entrer le nombre de prises par jour : "))
        dureetraitement_medicamentprescrit = int(input("Entrer la durée du traitement en jours : "))
        numero_ordonnance = int(input("Entrer le numéro de l'ordonnance associée : "))

        cur.execute("""
            INSERT INTO Medicamentsprescrits (numero_medicamentprescrit, nom_medicamentprescrit, dose_medicamentprescrit, nombreprisejour_medicamentprescrit, dureetraitement_medicamentprescrit, numero_ordonnance)
            VALUES (?, ?, ?, ?, ?, ?);
        """, (numero_medicamentprescrit, nom_medicamentprescrit, dose_medicamentprescrit, nombreprisejour_medicamentprescrit, dureetraitement_medicamentprescrit, numero_ordonnance))

        conn.commit()
        print("Médicament prescrit inséré avec succès.")
    except ValueError as e:
        print("Erreur de valeur : Veuillez entrer une valeur correcte.", e)
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité : Un des éléments entrés viole les contraintes de la base de données.", e)
    except Exception as e:
        print("Une erreur est survenue lors de l'insertion des données.", e)







