# Bibliothèque Personnelle

Application en ligne de commande développée en Python permettant de gérer, organiser et sauvegarder une collection de livres personnelle.

## Fonctionnalités

Le menu interactif propose sept actions :
1. **Afficher** : Liste tous les livres enregistrés dans la collection.
2. **Ajouter** : Enregistre un nouveau livre (titre, auteur, catégorie) avec un identifiant unique généré automatiquement.
3. **Rechercher** : Filtre et retrouve rapidement un livre précis.
4. **Supprimer** : Retire un livre de la bibliothèque à partir de son identifiant.
5. **Modifier** : Met à jour les informations d'un livre existant.
6. **Trier** : Réorganise l'affichage des livres selon un critère choisi.
7. **Quitter** : Ferme proprement l'application.

Toutes les données sont sauvegardées localement au format JSON dans le fichier **`ma_bibliotheque.json`**.

## Lancer le programme

Ce projet fonctionne avec **Python 3.12.11**. Aucune bibliothèque externe n'est requise.

```
python Projet_Data_engineering.py
```

## Lancer les tests

Une suite de tests automatisés vérifie l'ajout, la suppression, la gestion des identifiants et la persistance des données :

```
python test_bibliotheque.py
```

## Structure du projet

* **`Projet_Data_engineering.py`** : Point d'entrée qui gère la boucle du menu, les saisies utilisateur et l'affichage dans le terminal.
* **`bibliotheque.py`** : Contient la classe `Bibliotheque` et la logique métier pour manipuler la collection et le fichier JSON.
* **`livre.py`** : Définit le modèle de données `Livre` et ses attributs.
* **`test_bibliotheque.py`** : Regroupe les tests unitaires basés sur `assert` et `tempfile` pour valider le bon fonctionnement du code.
* **`README.md`** : Documentation du projet et guide de démarrage rapide.
* **`.gitignore`** : Exclut du suivi Git les fichiers locaux et temporaires (`ma_bibliotheque.json`, `__pycache__/`, `.vscode/`).

## Choix techniques

* **Identifiants uniques non réutilisés :** Lorsqu'un livre est supprimé, son numéro n'est jamais réattribué aux ajouts suivants afin de garantir l'intégrité des références et d'éviter toute confusion d'historique.
* **Écriture atomique sécurisée :** La sauvegarde passe d'abord par un fichier temporaire (`.tmp`) avant de remplacer le fichier final, ce qui protège `ma_bibliotheque.json` contre toute corruption en cas d'interruption pendant l'écriture.
