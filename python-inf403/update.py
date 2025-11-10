import sqlite3

def update_telephone_patient(conn):
    try:
        cur = conn.cursor()
        numero_patient = int(input("Entrez le numéro du patient : "))
        nouveau_numero_telephone = input("Entrez le nouveau numéro de téléphone : ")

        # Vérifier si le patient existe avant la mise à jour
        cur.execute("SELECT 1 FROM Patients WHERE numero_patient = ?", (numero_patient,))
        if not cur.fetchone():
            print("Aucun patient trouvé avec le numéro donné. La mise à jour a échoué.")
            return

        # Mettre à jour le numéro de téléphone si le patient existe
        cur.execute("UPDATE Patients SET numtel_patient = ? WHERE numero_patient = ?", (nouveau_numero_telephone, numero_patient))
        conn.commit()

        # Confirmer la mise à jour
        if cur.rowcount > 0:
            print("Le numéro de téléphone du patient a été mis à jour avec succès.")
        else:
            print("La mise à jour a échoué ; aucun enregistrement n'a été modifié.")

    except ValueError:
        print("Entrée invalide : veuillez entrer un entier valide pour le numéro du patient.")
    except sqlite3.IntegrityError as e:
        print("Erreur de base de données :", e)
    except Exception as e:
        print("Une erreur s'est produite :", e)

def update_medecin(conn):
    try:
        cur = conn.cursor()
        matricule = int(input("Entrer le matricule du médecin: "))
        nom = input("Entrer le nouveau nom du médecin: ")
        prenom = input("Entrer le nouveau prénom du médecin: ")
        cur.execute("""
                    UPDATE Medecins SET nom_medecin = ?, prenom_medecin = ? WHERE matricule_medecin = ?;
                    """, (nom, prenom, matricule))
        conn.commit()
        if cur.rowcount == 0:
            print("Aucun médecin trouvé avec ce matricule.")
    except ValueError:
        print("Erreur de valeur: veuillez entrer le même type de valeur")
    except sqlite3.IntegrityError as e:
        print(f"Erreur: IntegrityError - {e}")

def update_patient_nom_adresse(conn):
    try:
        cur = conn.cursor()
        numero = int(input("Entrer le numéro du patient: "))
        nom = input("Entrer le nouveau nom du patient: ")
        adresse = input("Entrer la nouvelle adresse du patient: ")
        cur.execute("""
                    UPDATE Patients SET nom_patient = ?, adresse_patient = ? WHERE numero_patient = ?;
                    """, (nom, adresse, numero))
        conn.commit()
        if cur.rowcount == 0:
            print("Aucun patient trouvé avec ce numéro.")
    except ValueError:
        print("Erreur de valeur: veuillez entrer le même type de valeur")
    except sqlite3.IntegrityError as e:
        print(f"Erreur: IntegrityError - {e}")

def update_date_fichesoin(conn):
    try:
        cur = conn.cursor()
        numero = int(input("Entrer le numéro de la fiche de soin: "))
        date_soin = input("Entrer la nouvelle date de soin (YYYY-MM-DD): ")
        cur.execute("""
                    UPDATE FicheSoins SET date_fichesoin = ? WHERE numero_fichesoin = ?;
                    """, (date_soin, numero))
        conn.commit()
        if cur.rowcount == 0:
            print("Aucune fiche de soin trouvée avec ce numéro.")
    except ValueError:
        print("Erreur de valeur: veuillez entrer le même type de valeur")
    except sqlite3.IntegrityError as e:
        print(f"Erreur: IntegrityError - {e}")

def update_analysemedical(conn):
    try:
        cur = conn.cursor()
        numero = int(input("Entrer le numéro de l'analyse médicale: "))
        resultat = input("Entrer le nouveau résultat de l'analyse médicale: ")
        cur.execute("""
                    UPDATE AnalyseMedicals SET resultat_analysemedical = ? WHERE numero_analysemedical = ?;
                    """, (resultat, numero))
        conn.commit()
        if cur.rowcount == 0:
            print("Aucune analyse médicale trouvée avec ce numéro.")
    except ValueError:
        print("Erreur de valeur: veuillez entrer le même type de valeur")
    except sqlite3.IntegrityError as e:
        print(f"Erreur: IntegrityError - {e}")

def update_date_rendezvous(conn):
    try:
        cur = conn.cursor()
        numero_patient = int(input("Entrer le numéro du patient pour le rendez-vous: "))
        matricule_medecin = int(input("Entrer le matricule du médecin pour le rendez-vous: "))
        nouvelle_date = input("Entrer la nouvelle date du rendez-vous (YYYY-MM-DD): ")
        cur.execute("""
                    UPDATE RendezVous_base SET date_rendez_vous = ? WHERE numero_patient = ? AND matricule_medecin = ?;
                    """, (nouvelle_date, numero_patient, matricule_medecin))
        conn.commit()
        if cur.rowcount == 0:
            print("Aucun rendez-vous trouvé pour ce patient et ce médecin à cette date.")
    except ValueError:
        print("Erreur de valeur: veuillez entrer le même type de valeur")
    except sqlite3.IntegrityError as e:
        print(f"Erreur: IntegrityError - {e}")

def update_ordonnance(conn):
    try:
        cur = conn.cursor()
        numero_ordonnance = int(input("Entrer le numéro de l'ordonnance: "))
        nouvelle_date = input("Entrer la nouvelle date de l'ordonnance (YYYY-MM-DD): ")
        matricule_medecin = int(input("Entrer le matricule du médecin associé à l'ordonnance: "))
        cur.execute("""
                    UPDATE Ordonnances SET date_ordonnance = ?, matricule_medecin = ? WHERE numero_ordonnance = ?;
                    """, (nouvelle_date, matricule_medecin, numero_ordonnance))
        conn.commit()
        if cur.rowcount == 0:
            print("Aucune ordonnance trouvée avec ce numéro.")
    except ValueError:
        print("Erreur de valeur: veuillez entrer le même type de valeur")
    except sqlite3.IntegrityError as e:
        print(f"Erreur: IntegrityError - {e}")