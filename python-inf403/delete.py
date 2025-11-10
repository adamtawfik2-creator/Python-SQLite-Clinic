import sqlite3

def delete_patient(conn):
    try:
        cur = conn.cursor()
        numero_patient = int(input("Entrer le numéro du patient : "))
        cur.execute("SELECT numero_patient FROM Patients")
        if numero_patient not in [row[0] for row in cur.fetchall()]:
            print("Le numéro du patient n'existe pas, la suppression a échoué :(")
            return
        cur.execute("DELETE FROM Patients WHERE numero_patient = ?", (numero_patient,))
        conn.commit()
        print("Patient supprimé avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer un entier valide pour le numéro du patient.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)

def delete_medecin(conn):
    try:
        cur = conn.cursor()
        matricule_medecin = int(input("Entrer le matricule du médecin : "))
        cur.execute("SELECT matricule_medecin FROM Medecins")
        if matricule_medecin not in [row[0] for row in cur.fetchall()]:
            print("Le matricule du médecin n'existe pas, la suppression a échoué :(")
            return
        cur.execute("DELETE FROM Medecins WHERE matricule_medecin = ?", (matricule_medecin,))
        conn.commit()
        print("Médecin supprimé avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer un entier valide pour le matricule du médecin.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)

def delete_rendez_vous(conn):
    try:
        cur = conn.cursor()
        numero_patient = int(input("Entrer le numéro du patient pour le rendez-vous : "))
        matricule_medecin = int(input("Entrer le matricule du médecin pour le rendez-vous : "))
        cur.execute("DELETE FROM RendezVous_base WHERE numero_patient = ? AND matricule_medecin = ?", (numero_patient, matricule_medecin))
        conn.commit()
        print("Rendez-vous supprimé avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer un entier valide.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)

def delete_ordonnance(conn):
    try:
        cur = conn.cursor()
        numero_ordonnance = int(input("Entrer le numéro de l'ordonnance : "))
        cur.execute("DELETE FROM Ordonnances WHERE numero_ordonnance = ?", (numero_ordonnance,))
        conn.commit()
        print("Ordonnance supprimée avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer un entier valide pour le numéro de l'ordonnance.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)

def delete_fiche_soin(conn):
    try:
        cur = conn.cursor()
        numero_fichesoin = int(input("Entrer le numéro de la fiche de soin : "))
        cur.execute("DELETE FROM FicheSoins WHERE numero_fichesoin = ?", (numero_fichesoin,))
        conn.commit()
        print("Fiche de soin supprimée avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer un entier valide pour le numéro de la fiche de soin.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)

def delete_analyse_medical(conn):
    try:
        cur = conn.cursor()
        numero_analysemedical = int(input("Entrer le numéro de l'analyse médicale : "))
        cur.execute("DELETE FROM AnalyseMedicals WHERE numero_analysemedical = ?", (numero_analysemedical,))
        conn.commit()
        print("Analyse médicale supprimée avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer un entier valide pour le numéro de l'analyse médicale.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)

def delete_medicament_prescrit(conn):
    try:
        cur = conn.cursor()
        numero_medicamentprescrit = int(input("Entrer le numéro du médicament prescrit à supprimer : "))

        cur.execute("SELECT 1 FROM Medicamentsprescrits WHERE numero_medicamentprescrit = ?", (numero_medicamentprescrit,))
        if not cur.fetchone():
            print("Le numéro du médicament prescrit n'existe pas, la suppression a échoué.")
            return

        cur.execute("DELETE FROM Medicamentsprescrits WHERE numero_medicamentprescrit = ?", (numero_medicamentprescrit,))
        conn.commit()
        print("Médicament prescrit supprimé avec succès.")
    except ValueError:
        print("Erreur de valeur : Veuillez entrer un entier valide pour le numéro du médicament prescrit.")
    except sqlite3.IntegrityError as e:
        print("Erreur d'intégrité :", e)
    except Exception as e:
        print("Une erreur est survenue :", e)

