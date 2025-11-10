import sqlite3
from prettytable import PrettyTable
from datetime import datetime


def select_Patients(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM Patients;")
    rows = cur.fetchall()

    table = PrettyTable()
    table.field_names = ["Numero Patient", "Nom", "Prenom", "Date Naissance", "Adresse", "Numero Tel",
                         "Antécédents Médicaux"]
    for row in rows:
        table.add_row(row)

    print(table)


def select_Medecins(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM Medecins;")
    rows = cur.fetchall()

    table = PrettyTable()
    table.field_names = ["Matricule Medecin", "Nom", "Prenom", "Date Recrutement", "Grade"]
    for row in rows:
        table.add_row(row)

    print(table)


def select_RendezVous(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM RendezVous_base;")
    rows = cur.fetchall()

    table = PrettyTable()
    table.field_names = ["Numero Patient", "Matricule Medecin", "Date Rendez-Vous"]
    for row in rows:
        table.add_row(row)

    print(table)


def select_RendezVous_nbr(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM RendezVous_view;")
    rows = cur.fetchall()

    table = PrettyTable()
    table.field_names = ["Numero Patient", "Matricule Medecin", "Date Rendez-Vous","nb_personne Rendez_Vous"]
    for row in rows:
        table.add_row(row)

    print(table)




def select_Ordonnances(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM Ordonnances;")
    rows = cur.fetchall()

    table = PrettyTable()
    table.field_names = ["Numero Ordonnance", "Date Ordonnance", "Matricule Medecin"]
    for row in rows:
        table.add_row(row)

    print(table)


def select_AnalyseMedicals(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM AnalyseMedicals;")
    rows = cur.fetchall()

    table = PrettyTable()
    table.field_names = ["Numero Analyse", "Nom Determination", "Resultat", "Valeur Normale", "Numero Fiche Soin"]
    for row in rows:
        table.add_row(row)

    print(table)


def select_FicheSoins(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM FicheSoins;")
    rows = cur.fetchall()

    table = PrettyTable()
    table.field_names = ["Numero Fiche Soin", "Date Fiche Soin", "Matricule Medecin"]
    for row in rows:
        table.add_row(row)

    print(table)


def select_medicaments(conn):
    cur = conn.cursor()
    # Execute the query to fetch all entries from Medicamentsprescrits
    cur.execute("""
        SELECT * FROM Medicamentsprescrits;
    """)
    rows = cur.fetchall()

    # Setting up PrettyTable to display data
    table = PrettyTable()
    table.field_names = [
        "Numéro Médicament Prescrit",
        "Nom Médicament Prescrit",
        "Dose Médicament Prescrit",
        "Nombre de Prises par Jour",
        "Durée du Traitement (jours)",
        "Numéro Ordonnance"
    ]
    for row in rows:
        table.add_row(row)

    print(table)




def patients_sans_rendezvous(conn):
    cur = conn.cursor()
    cur.execute("""
        SELECT numero_patient, nom_patient FROM Patients
        WHERE numero_patient NOT IN (SELECT numero_patient FROM RendezVous_base);
    """)
    rows = cur.fetchall()
    table = PrettyTable()
    table.field_names = ["Numero Patient", "Nom patient"]
    for row in rows:
        table.add_row(row)

    print(table)




def medecins_sans_fichesoins(conn):
    cur = conn.cursor()
    cur.execute("""
        SELECT matricule_medecin, nom_medecin FROM Medecins
        WHERE matricule_medecin NOT IN (SELECT matricule_medecin FROM FicheSoins);
    """)
    rows = cur.fetchall()
    print(rows)





def nombre_rendezvous_par_medecin(conn):
    cur = conn.cursor()
    cur.execute("""
        SELECT Medecins.matricule_medecin, Medecins.nom_medecin, COUNT(*) AS Nombre_RendezVous
        FROM Medecins JOIN RendezVous_base ON Medecins.matricule_medecin = RendezVous_base.matricule_medecin
        GROUP BY Medecins.matricule_medecin;
    """)
    rows = cur.fetchall()
    table = PrettyTable()
    table.field_names = ["Matricule medecin","nom medecin","nombre de rendez vous"]
    for row in rows:
        table.add_row(row)

    print(table)




def nombre_ordonnances_par_patient(conn):
    cur = conn.cursor()
    cur.execute("""
        SELECT Patients.numero_patient, Patients.nom_patient, COUNT(*) AS Nombre_Ordonnances
        FROM Patients JOIN RendezVous_base ON Patients.numero_patient = RendezVous_base.numero_patient
                     JOIN Ordonnances ON RendezVous_base.matricule_medecin = Ordonnances.matricule_medecin
        GROUP BY Patients.numero_patient;
    """)
    rows = cur.fetchall()
    print(rows)


def rechercher_ordonnances_par_medecin(conn):
    # Création de l'objet cursor
    cur = conn.cursor()

    # Saisie du matricule du médecin par l'utilisateur
    matricule = input("Entrez le matricule du médecin pour rechercher ses ordonnances: ")

    # Exécution de la requête SQL
    cur.execute("""
                SELECT O.numero_ordonnance, O.date_ordonnance, M.nom_medecin
                FROM Ordonnances O
                JOIN Medecins M ON O.matricule_medecin = M.matricule_medecin
                WHERE M.matricule_medecin = ?;
                """, (matricule,))

    # Récupération des résultats
    rows = cur.fetchall()

    # Vérification de la présence de résultats
    if rows:
        # Création et affichage du tableau de résultats
        table = PrettyTable()
        table.field_names = ["Numéro Ordonnance", "Date Ordonnance", "Nom Médecin"]

        for row in rows:
            table.add_row(row)

        print(table)
    else:
        print("Aucune ordonnance trouvée pour le médecin avec le matricule spécifié.")
