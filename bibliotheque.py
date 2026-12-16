
from livre import Livre
from pathlib import Path
import json
import os
from datetime import datetime, timezone

class Bibliotheque:
    """Gère le stockage, la recherche et la persistance des livres."""

    VERSION_SUPPORTEE = 2

    def __init__(self):
        self.tous_les_livres = []
        self.compteur = 1

    def ajouter(self, titre, auteur, categorie):
        """Crée et Ajoute un livre en mémoire et retourne son identifiant unique."""
        nouveau_livre = Livre(titre, auteur, categorie, self.compteur) 
        self.tous_les_livres.append(nouveau_livre)
        id_genere = self.compteur
        self.compteur += 1
        return id_genere # Renvoie l'ID généré pour permettre au menu de confirmer l'action.

    def afficher(self):
        """Affiche tous les livres de la bibliothèque à l'écran."""

        return self.tous_les_livres


    def rechercher(self, terme):
        """Recherche les livres par mot-clé (titre ou auteur).

        Retourne la liste (list) des objets Livre trouvés.
        """
        liste_trouver = []
        for item in self.tous_les_livres:
            if (
                terme.lower() in item.titre.lower()
                or terme.lower() in item.auteur.lower()
            ):
                liste_trouver.append(item)
        return liste_trouver

    def supprimer(self, id_livre):
        """Supprime un livre de la bibliothèque par son ID.

        Retourne True si le livre a été supprimé, False sinon.
        """
        for item in self.tous_les_livres:
            if item.id_livre == id_livre:
                self.tous_les_livres.remove(item)
                return True
        return False

    def modifier(self, id_livre, titre=None, auteur=None, categorie=None):
        """Modifie sélectivement les attributs d'un livre trouvé par son ID.

        Retourne True si le livre a été trouvé et modifié, False sinon.
        """
        for item in self.tous_les_livres:
            if item.id_livre == id_livre:
                if titre is not None:
                    item.titre = titre
                if auteur is not None:
                    item.auteur = auteur
                if categorie is not None:
                    item.categorie = categorie
                return True
        return False

    def trier(self, critere):
        """Trie la liste des livres selon le critère demandé.

        Retourne une nouvelle liste triée (list).
        """
        if critere == "categorie":
            return sorted(self.tous_les_livres, key=lambda x: x.categorie.lower())
        elif critere == "date_ajout":
            return sorted(self.tous_les_livres, key=lambda x: x.date_ajout)
        else:
            raise ValueError(f"Le critère '{critere}' n'est pas pris en charge.")

    def sauvegarder(self, chemin_fichier):
        """Enregistre la bibliothèque dans un fichier JSON.

        Args:
            chemin_fichier (str): Le chemin du fichier où enregistrer.

        Returns:
            bool: True si la sauvegarde a réussi, False sinon.
        """
        donnees_livres = []
        for item in self.tous_les_livres:
            donnees = {
                "titre": item.titre,
                "auteur": item.auteur,
                "categorie": item.categorie,
                "id_livre": item.id_livre,
                "date_ajout": item.date_ajout.isoformat(),
            }
            donnees_livres.append(donnees)

        conteneur_global = {
            "version_format": self.VERSION_SUPPORTEE,
            #"last_mise_a_jour": datetime.now(timezone.utc).isoformat(),
            "prochain_id_livre": self.compteur,
            "liste_livres": donnees_livres,
        }
        # On crée le chemin du fichier temporaire : "ma_bibliotheque.tmp"
        fichier_temporaire = Path(chemin_fichier).with_suffix(".tmp")
        try:
            # On simule l'écriture des données dans le fichier temporaire
            with open(fichier_temporaire, "w", encoding="utf-8") as f_out:
                json.dump(conteneur_global, f_out, indent=4, ensure_ascii=False)
            # Une fois l'écriture terminée avec succès, on remplace le vrai fichier par le temporaire
            os.replace(fichier_temporaire, chemin_fichier)
        except OSError:
            return False

        return True

    def charger(self, chemin_fichier):
        """Restaure la bibliothèque depuis un fichier JSON.

        Args:
            chemin_fichier (str): Le chemin du fichier JSON à charger.

        Returns:
            bool: True si le chargement a réussi, False sinon.
        """
        liste_temporaire = []
        id_max_trouve = 0
        ids_rencontres = set()
        try:
            with open(chemin_fichier, "r", encoding="utf-8") as f:
                lecteur = json.load(f)

                if ( not isinstance(lecteur, dict) or "version_format" not in lecteur):
                    return False
                if lecteur["version_format"] != self.VERSION_SUPPORTEE:
                    return False

                compteur_fichier = lecteur["prochain_id_livre"]

                if not isinstance(compteur_fichier, int):
                    return False

            for item in lecteur["liste_livres"]:
                titre = item["titre"]
                auteur = item["auteur"]
                categorie = item["categorie"]
                id_livre = item["id_livre"]

                if not all(isinstance(x, str) for x in (titre, auteur, categorie)):
                    return False
                if not isinstance(id_livre, int):
                    return False

                if id_livre in ids_rencontres:
                    return False
                ids_rencontres.add(id_livre)

                date_brute = datetime.fromisoformat(item["date_ajout"])
                if date_brute.tzinfo is None:
                    date_reconvertie = date_brute.replace(tzinfo=timezone.utc)
                else:
                    date_reconvertie = date_brute

                if id_livre > id_max_trouve:
                    id_max_trouve = id_livre

                nouveau_livre = Livre(titre, auteur, categorie, id_livre, date_reconvertie)
                liste_temporaire.append(nouveau_livre)

            if compteur_fichier <= id_max_trouve:
                self.compteur = id_max_trouve + 1
            else:
                self.compteur = compteur_fichier

            self.tous_les_livres = liste_temporaire
            return True

        except (
            FileNotFoundError,
            json.JSONDecodeError,
            KeyError,
            ValueError,
            TypeError,):
            return False
