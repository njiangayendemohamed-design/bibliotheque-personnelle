##### Projet Data Engineering #######

from pathlib import Path
from bibliotheque import Bibliotheque


# Constante de module pour le chemin du fichier de persistance

DOSSIER_PROJET = Path(__file__).parent # le dossier qui contient ce fichier
FICHIER_BIBLIOTHEQUE = DOSSIER_PROJET / "ma_bibliotheque.json"  # un fichier dans ce dossier
 




# Point d'entrée principal du programme
def main():
    biblio = Bibliotheque()  # Initialisation du moteur de la bibliothèque
    fichier_defaut = Path(FICHIER_BIBLIOTHEQUE)  # Définition du nom de fichier standard

    #Application de la règle de démarrage : test de l'existence du fichier sur le disque
    if fichier_defaut.exists():
        if fichier_defaut.is_file():
        # Tente de charger le fichier et détermine s'il est lisible ou illisible/corrompu
            if biblio.charger(fichier_defaut):
                print(f"[Démarrage] Fichier '{fichier_defaut}' détecté et chargé avec succès.")
            else:
                print(f"[Démarrage] Fichier '{fichier_defaut}' détecté mais il est illisible ou corrompu.")
                return
        else:
        # Cas où le chemin existe mais n'est pas un fichier (un dossier)
            print(f"[Démarrage] '{fichier_defaut}' trouvé est un dossier et non un fichier. Démarrage arrêté.")
            return
    else:
        # Cas où le fichier est absent au lancement du programme
        print(f"[Démarrage] Aucun fichier '{fichier_defaut}' trouvé. bibliothèque vide.")


    # Boucle de contrôle principale qui s'exécute jusqu'à l'action de sortie
    while True:
        # Affichage du menu restreint à deux choix
        print("\n--- MENU ---")
        print("1. Afficher")
        print("2. Ajouter")
        print("3. Rechercher")
        print("4. Supprimer")
        print("5. Modifier")
        print("6. Trier")
        print("7. Quitter")
        
        # Capture de la saisie utilisateur avec nettoyage des espaces
        choix = input("Entrer votre choix (1, 2, 3, 4, 5, 6 ou 7) :  ").strip()

        # Traitement du premier choix : Affichage du contenu
        if choix == "1":
            livres = biblio.afficher()
            print("\n--- CONTENU DE LA BIBLIOTHÈQUE ---")
            if not livres:
                print("La bibliothèque est vide")
                continue
            for livre in livres:
                print(f"{livre}\n")

        # Traitement du deuxième choix : Ajouter un livre
        elif choix == "2":
            print("\n--- AJOUTER UN LIVRE ---")  # Titre de la section
            titre = input("Titre:  ").strip() # Demande et nettoie le titre saisi
            auteur = input("Auteur:  ").strip() # Demande et nettoie l'auteur saisi
            categorie = input("Categorie:  ").strip() # Demande et nettoie la catégorie saisie

            if not titre:
                print("Erreur: Absence de titre")
                continue
            elif not auteur:
                print("Erreur: Absence d'auteur")
                continue
            elif not categorie:
                print("Erreur: Absence de categorie")
                continue
            else:
                id_attribue = biblio.ajouter(titre, auteur, categorie)
                print(f"Livre ajouté avec l'ID n°{id_attribue}")
                save = biblio.sauvegarder(FICHIER_BIBLIOTHEQUE)
                if save:
                    print("Sauvegardé.")
                    
                else:
                    print("Attention : la sauvegarde a échoué.")

        # Traitement du troisième choix : Rechercher un livre
        elif choix == "3":
            print("\n--- RECHERCHER UN LIVRE ---")  # Titre de la section
            terme = input("Entrez un mot-clé (titre/auteur):  ").strip() # Demande le terme de la recherche
            if not terme:
                print("Erreur : Le terme de recherche ne peut pas être vide.")  # Alerte si la saisie est blanche
                continue
            else:# Vérifie que la recherche ne repose pas sur du vide
                resultats = biblio.rechercher(terme) # Stocke la liste des livres correspondants retournée
                if not resultats:
                    print("Aucun livre ne correspond à ce terme.")  # Notification d'absence de résultat
                else:# Si la liste contient au moins un élément
                    print(f"\n{len(resultats)} livre(s) trouvé(s) :\n")  # Indique le volume de correspondances
                    for livre in resultats:  # Parcourt chaque livre trouvé
                        print(f"{livre}\n")  # Imprime la représentation textuelle de l'objet Livre

        # Traitement du quatrième choix : Supprimer un livre
        elif choix == "4":
            print("\n--- SUPPRIMER UN LIVRE ---")  # Titre de la section
            saisie = input("Entrez l'ID du livre:  ").strip() # Demande l'id du livre a supprimer
            try:
                id_livre = int(saisie) # Convertit l'ID cible en entier
            except ValueError:
                print("Erreur : L'ID doit être un nombre entier.")  # Intercepte les saisies non numériques pour l'ID
                continue
            # Exécute la suppression et valide la réussite de l'opération
            if biblio.supprimer(id_livre):
                print("Livre supprimé avec succès !")  # Confirmation de suppression
                save = biblio.sauvegarder(FICHIER_BIBLIOTHEQUE)
                if save:
                    print("Sauvegardé.")             
                else:
                    print("Attention : la sauvegarde a échoué.")
            else:
                print(f"Erreur : Aucun livre trouvé avec l'ID {id_livre}.")  # Alerte si l'ID n'est pas dans la liste

        # Traitement du cinquième choix : Modifier un livre
        elif choix == "5":
            print("\n--- MODIFIER UN LIVRE ---")  # Titre de la section
            saisie = input("Entrez l'ID du livre:  ").strip() # Demande l'id du livre a modifier
            try:
                id_livre = int(saisie) # Convertit l'ID cible en entier
            except ValueError:
                print("Erreur : L'ID doit être un nombre entier.")  # Intercepte les saisies non numériques pour l'ID
                continue
            # Capture les nouvelles données ; si l'utilisateur appuie directement sur Entrée, la variable reçoit None
            titre = input("Nouveau titre:  ").strip() or None 
            auteur = input("Nouvel auteur:  ").strip() or None 
            categorie = input("Nouvelle categorie:  ").strip() or None
            if not titre and not auteur and not categorie:
                print("Erreur : Aucune modification fournie.")  
                continue
            else:
                modifie = biblio.modifier(id_livre, titre, auteur, categorie)
                if modifie:
                    print("Livre modifié avec succès !")  # Confirmation d'édition
                    save = biblio.sauvegarder(FICHIER_BIBLIOTHEQUE)
                    if save:
                        print("Sauvegardé.")             
                    else:
                        print("Attention : la sauvegarde a échoué.")
                else:
                     print(f"Erreur : Aucun livre trouvé avec l'ID {id_livre}.")  # Alerte sur ID inconnu

        # Traitement du sixième choix : Trier un livre
        elif choix == "6":
            print("\n--- TRIER UN LIVRE ---")  # Titre de la section
            while True:
                # Affichage du menu restreint à deux choix
                print("\n--- CRITERE DE TRI ---")
                print("1. Par catégorie") # Option de tri 1
                print("2. Par date d'ajout") # Option de tri 2
                # Capture de la saisie utilisateur avec nettoyage des espaces
                choix_critere = input("Entrer votre choix (1 ou 2) :  ").strip()  # Récupère le choix de tri de l'utilisateur

                if choix_critere != "1" and choix_critere != "2":
                    print("Option de tri invalide. Veuillez entrer 1 ou 2") # Alerte si l'utilisateur n'a pas tapé 1 ou 2
                    continue
                else:
                    if choix_critere == "1":
                        critere = "categorie" # Aligne le choix sur la clé attendue par la méthode trier()
                        break
                    elif choix_critere == "2": 
                        critere = "date_ajout" # Aligne le choix sur l'autre clé valide de la méthode trier()
                        break
            livre_trier = biblio.trier(critere) # Récupère une copie triée de la liste des livres
            if not livre_trier:
                print("La bibliothèque est vide.")
                continue
            else:
                print(f"\n--- LIVRES TRIÉS PAR {critere.upper()} ---")  # Entête de la liste des livres réorganisée
                for livre in livre_trier:  # Parcourt la liste des livres trier
                            print(f"{livre}\n")

        # Traitement du septième choix : Sortie de la boucle et arrêt du programme
        elif choix == "7":
            print("\nFin du programme. Au revoir !")
            break
            
        # Gestion des choix invalides : capture les saisies incorrectes sans faire planter le script
        else:
            print("Choix invalide. Veuillez entrer 1, 2, 3, 4, 5, 6 ou 7.")


# Déclencheur standard Python pour lancer le main si le fichier est exécuté directement
if __name__ == "__main__":
    main()

