from select_niveau import *
from insert import *
from delete import *
from update import *
import time
import os
import sys

def press_any_key(message):
    input(message)


def clear_console():
    if sys.platform.startswith('win'):
        os.system('cls')
    else:
        os.system('clear')




def afficher_bienvenue():
    try:
        terminal_width = os.get_terminal_size().columns
    except OSError:  # Fallback if terminal size can't be determined
        terminal_width = 80  # Default width

    welcome_message = "SOYEZ LE BIENVENU À NOTRE HÔPITAL"
    padding = (terminal_width - len(welcome_message)) // 2

    print("\033[1;34m*" * terminal_width + "\033[0m")  # Bold and blue stars
    print("\033[1;34m*" + " " * (terminal_width - 2) + "*\033[0m")
    print("\033[1;34m*\033[0m" + " " * (padding - 1) + "\033[1;32m" + welcome_message + "\033[0m" + " " * (padding - 1) + "\033[1;34m*\033[0m")  # Bold and green for the message
    print("\033[1;34m*" + " " * (terminal_width - 2) + "*\033[0m")
    print("\033[1;34m*" * terminal_width + "\033[0m")

    time.sleep(1)


def afficher_table(conn):
    clear_console()
    print("-" * 30)
    print("\033[1;34mAffichage des tables :\033[0m")  # Gras et bleu
    options = [
        "Patients",
        "Medecins",
        "RendezVous",
        "RendezVous avec le nombre de rdv",
        "Ordonnances",
        "FicheSoins",
        "AnalyseMedicals",
        "Medicamentsprescrits",
        "Quitter"
    ]
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")
    print("-" * 30)

    choix = int(input("Entrez le numéro de l'option choisie : "))
    clear_console()
    if 1 <= choix <= len(options):
        
        if choix == 1:
            print(f"\033[1;35mAffichage de la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            select_Patients(conn)
        elif choix == 2:
            print(f"\033[1;35mAffichage de la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            select_Medecins(conn)
        elif choix == 3:
            print(f"\033[1;35mAffichage de la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            select_RendezVous(conn)
        elif choix == 4:
            print(f"\033[1;35mAffichage de la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            select_RendezVous_nbr(conn)
        elif choix == 5:
            print(f"\033[1;35mAffichage de la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            select_Ordonnances(conn)
        elif choix == 6:
            print(f"\033[1;35mAffichage de la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            select_FicheSoins(conn)
        elif choix == 7:
            print(f"\033[1;35mAffichage de la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            select_AnalyseMedicals(conn)
        elif choix == 8:
            print(f"\033[1;35mAffichage de la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            select_medicaments(conn)

        elif choix == 9:
            print(f"\033[1;35mQuitter....\033[0m")  # Gras et magenta
            press_any_key("\nAppuyez sur Entrée pour revenir vers le menu principale...")
            return
        
        press_any_key("\nAppuyez sur Entrée pour revenir...")
        clear_console()
        afficher_table(conn)
    else:
        print("\033[1;31mErreur : Option incorrecte.\033[0m")  # Gras et rouge
        press_any_key("\nAppuyez sur Entrée pour revenir...")
        clear_console()
        afficher_table(conn)


def insertion(conn):
    clear_console()
    print("-" * 30)
    print("\033[1;32;40m Insertion dans les table :\033[0m")  # Gras et bleu
    options = [
        "Patients",
        "Medecins",
        "RendezVous",
        "Ordonnances",
        "FicheSoins",
        "AnalyseMedicals",
        "Medicamentsprescrits",
        "Quitter"
    ]
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")
    print("-" * 30)

    choix = int(input("Entrez le numéro de l'option choisie : "))
    clear_console()
    if 1 <= choix <= len(options):
        
        if choix == 1:
            print(f"\033[1;35mInsertion dans la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            insert_patient(conn)
        elif choix == 2:
            print(f"\033[1;35mInsertion dans la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            insert_medecin(conn)
        elif choix == 3:
            print(f"\033[1;35mInsertion dans la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            insert_rendez_vous(conn)
        elif choix == 4:
            print(f"\033[1;35mInsertion dans la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            insert_ordonnance(conn)
        elif choix == 5:
            print(f"\033[1;35mInsertion dans la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            insert_fiche_soins(conn)
        elif choix == 6:
            print(f"\033[1;35mInsertion dans la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            insert_analyse_medical(conn)
        elif choix == 7:
            print(f"\033[1;35mInsertion dans la table {options[choix - 1]} :\033[0m")  # Gras et magenta
            insert_medicament_prescrit(conn)
        elif choix ==8:
            print(f"\033[1;35mQuitter....\033[0m")  # Gras et magenta
            press_any_key("\nAppuyez sur Entrée pour revenir vers le menu principale...")
            return
        
        press_any_key("\nAppuyez sur Entrée pour revenir...")
        clear_console()
        insertion(conn)
    else:
        print("\033[1;31mErreur : Option incorrecte.\033[0m")  # Gras et rouge
        press_any_key("\nAppuyez sur Entrée pour revenir...")
        clear_console()
        insertion(conn)


def requete(conn):
    clear_console()
    print("-" * 80)
    print("\033[1;35;40m Requêtes :\033[0m")  # Gras et bleu
    options = [
        "Patients sans rendez vous",
        "medecins sans fiche de soins",
        "nombre de rendez vous par medecin ",
        "nombre d' ordonnances par patient",
        "la recherche d ordonnace par medecin",
        "Quitter"
    ]
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")
    print("-" * 80)

    choix = int(input("Entrez le numéro de l'option choisie : "))
    clear_console()
    if 1 <= choix <= len(options):
        
        if choix == 1:
            print(f"\033[1;35m{options[choix - 1]} :\033[0m")  # Gras et magenta
            patients_sans_rendezvous(conn)
        elif choix == 2:
            print(f"\033[1;35m{options[choix - 1]} :\033[0m")  # Gras et magenta
            medecins_sans_fichesoins(conn)
        elif choix == 3:
            print(f"\033[1;35m{options[choix - 1]} :\033[0m")  # Gras et magenta
            nombre_rendezvous_par_medecin(conn)
        elif choix == 4:
            print(f"\033[1;35m{options[choix - 1]} :\033[0m")  # Gras et magenta
            nombre_ordonnances_par_patient(conn)
        elif choix == 5:
            print(f"\033[1;35m{options[choix - 1]} :\033[0m")  # Gras et magenta
            rechercher_ordonnances_par_medecin(conn)
        elif choix == 6:
            print(f"\033[1;35mQuitter....\033[0m")  # Gras et magenta
            press_any_key("\nAppuyez sur Entrée pour revenir vers le menu principale...")
            return
        
        press_any_key("\nAppuyez sur Entrée pour revenir...")
        clear_console()
        requete(conn)
    else:
        print("\033[1;31mErreur : Option incorrecte.\033[0m")  # Gras et rouge
        press_any_key("\nAppuyez sur Entrée pour revenir...")
        clear_console()
        requete(conn)


def update(conn):
    clear_console()
    print("-" * 50)
    print("\033[1;32;40m Updates : \033[0m")  # Gras et bleu
    options = [
        "Changer numero telephone du patient",
        "Changer le nom et l'adresse du patient",
        "changer la date du rendez vous",
        "update ordonnace",
        "update analyse medical",
        "update_date_fichesoin",
        "Quitter"
    ]
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")
    print("-" * 50)

    choix = int(input("Entrez le numéro de l'option choisie : "))
    clear_console()
    if 1 <= choix <= len(options):
        
        if choix == 1:
            print(f"\033[1;35m{options[choix - 1]} :\033[0m")  # Gras et magenta
            update_telephone_patient(conn)
        elif choix == 2:
            print(f"\033[1;35m{options[choix - 1]} :\033[0m")  # Gras et magenta
            update_patient_nom_adresse(conn)
        elif choix == 3:
            print(f"\033[1;35m{options[choix - 1]} :\033[0m")  # Gras et magenta
            update_date_rendezvous(conn)
        elif choix == 4:
            print(f"\033[1;35m{options[choix - 1]} :\033[0m")  # Gras et magenta
            update_ordonnance(conn)
        elif choix == 5:
            print(f"\033[1;35m{options[choix - 1]} :\033[0m")  # Gras et magenta
            update_analysemedical(conn)
        elif choix == 6:
            print(f"\033[1;35m{options[choix - 1]} :\033[0m")  # Gras et magenta
            update_date_fichesoin(conn)
        elif choix == 7:
            print(f"\033[1;35mQuitter....\033[0m")  # Gras et magenta
            press_any_key("\nAppuyez sur Entrée pour revenir vers le menu principale...")
            return
        
        press_any_key("\nAppuyez sur Entrée pour revenir...")
        clear_console()
        update(conn)
    else:
        print("\033[1;31mErreur : Option incorrecte.\033[0m")  # Gras et rouge
        press_any_key("\nAppuyez sur Entrée pour revenir...")
        clear_console()
        update(conn)


def delete(conn):
    clear_console()
    print("-" * 30)
    print("\033[91m\033[1mSuppression :\033[0m")  # Gras et bleu
    options = [
        "Patients",
        "Medecins",
        "RendezVous",
        "Ordonnances",
        "FicheSoins",
        "AnalyseMedicals",
        "Medicamentsprescrits",
        "Quitter"
    ]
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")
    print("-" * 30)

    choix = int(input("Entrez le numéro de l'option choisie : "))
    clear_console()
    if 1 <= choix <= len(options):
        
        if choix == 1:
            print(f"\033[1;35mSuppression du {options[choix - 1]} :\033[0m")  # Gras et magenta
            delete_patient(conn)
        elif choix == 2:
            print(f"\033[1;35mSuppression de  {options[choix - 1]} :\033[0m")  # Gras et magenta
            delete_medecin(conn)
        elif choix == 3:
            print(f"\033[1;35mSuppression de  {options[choix - 1]} :\033[0m")  # Gras et magenta
            delete_rendez_vous(conn)
        elif choix == 4:
            print(f"\033[1;35mSuppression de {options[choix - 1]} :\033[0m")  # Gras et magenta
            delete_ordonnance(conn)
        elif choix == 5:
            print(f"\033[1;35mSuppression d'{options[choix - 1]} :\033[0m")  # Gras et magenta
            delete_fiche_soin(conn)
        elif choix == 6:
            print(f"\033[1;35mSuppression d'{options[choix - 1]} :\033[0m")  # Gras et magenta
            delete_analyse_medical(conn)
        elif choix == 7:
            print(f"\033[1;35mSuppression d'{options[choix - 1]} :\033[0m")  # Gras et magenta
            delete_medicament_prescrit(conn)
        elif choix == 8:
            print(f"\033[1;35mQuitter....\033[0m")  # Gras et magenta
            press_any_key("\nAppuyez sur Entrée pour revenir vers le menu principale...")
            return
        
        press_any_key("\nAppuyez sur Entrée pour revenir...")
        clear_console()
        delete(conn)
    else:
        print("\033[1;31mErreur : Option incorrecte.\033[0m")  # Gras et rouge
        press_any_key("\nAppuyez sur Entrée pour revenir...")
        clear_console()
        delete(conn)


def principale(conn):

    iteration = 1

    if iteration == 1:
            afficher_bienvenue()
            press_any_key("\nAppuyez sur Entrée pour continuer...")
            clear_console()
    
    while True:
        print("*" * 30)
        print("\033[1;33mMenu principal :\033[0m")  # Gras et jaune
        print("1. Affichage des tables")
        print("2. Insertions dans les tables")
        print("3. Affichage des requêtes")
        print("4. Modifications")
        print("5. Suppression")
        print("6. Quitter")
        print("*" * 30)
        choix = input("Veuillez entrer le numéro de l'option choisie : ")

        if choix == "1":
            afficher_table(conn)
        elif choix == "2":
            insertion(conn)
        elif choix == "3":
            requete(conn)
        elif choix == "4":
            update(conn)
        elif choix == "5":
            delete(conn)
        elif choix == "6":
            print("\033[1;32mA plus tard  !\033[0m")  # Gras et vert
            break
        else:
            press_any_key("\n\033[1;31mErreur : Commande incorrecte. Appuyez sur Entrée pour continuer...\033[0m")
        clear_console()

        iteration += 1

