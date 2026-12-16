from datetime import datetime, timezone

class Livre:
    """Représente les informations d'un livre de la bibliothèque."""

    def __init__(self, titre, auteur, categorie, id_livre, date_ajout=None):
        self.titre = titre
        self.auteur = auteur
        self.categorie = categorie
        if date_ajout is None:
            date_ajout = datetime.now(timezone.utc)
        self.date_ajout = date_ajout
        self.id_livre = id_livre

    def __str__(self):
        return (
            f"Id_livre : {self.id_livre}\n"
            f"Titre : {self.titre.title()}\n"
            f"Auteur : {self.auteur.upper()}\n"
            f"Categorie : {self.categorie.title()}\n"
            f"Date_d'ajout : {self.date_ajout.strftime('%d-%m-%Y %H:%M:%S')}"
        )
