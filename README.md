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

Toutes les données sont sauvegardées localement au format JSON dans le fichier **`ma_bibliotheque.json`**. Ce fichier est créé automatiquement à la première sauvegarde, et n'est pas dans le dépôt.

## Lancer le programme

Ce projet est testé avec **Python 3.12.11**. Aucune bibliothèque externe n'est requise.

```
python Projet_Data_engineering.py
```
## Exemple d'utilisation


```
--- MENU ---
1. Afficher
2. Ajouter
3. Rechercher
4. Supprimer
5. Modifier
6. Trier
7. Quitter
Entrer votre choix (1, 2, 3, 4, 5, 6 ou 7) :  2

--- AJOUTER UN LIVRE ---
Titre:  L'Enfant noir
Auteur:  Camara Laye
Categorie:  robbery
Livre ajouté avec l'ID n°3
Sauvegardé.

--- MENU ---
1. Afficher
2. Ajouter
3. Rechercher
4. Supprimer
5. Modifier
6. Trier
7. Quitter
Entrer votre choix (1, 2, 3, 4, 5, 6 ou 7) :  1

--- CONTENU DE LA BIBLIOTHÈQUE ---
Id_livre : 1
Titre : Coran
Auteur : ALLAH SWT
Categorie : Religious
Date_d'ajout : 15-12-2026 08:04:19

Id_livre : 2
Titre : Test
Auteur : T
Categorie : X
Date_d'ajout : 15-12-2026 08:38:52

Id_livre : 3
Titre : L'Enfant Noir
Auteur : CAMARA LAYE
Categorie : Robbery
Date_d'ajout : 16-12-2026 11:35:43


--- MENU ---
1. Afficher
2. Ajouter
3. Rechercher
4. Supprimer
5. Modifier
6. Trier
7. Quitter
Entrer votre choix (1, 2, 3, 4, 5, 6 ou 7) :  7

Fin du programme. Au revoir !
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

#######################################################################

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

Toutes les données sont sauvegardées localement au format JSON dans le fichier **`ma_bibliotheque.json`**. Ce fichier est créé automatiquement à la première sauvegarde, et n'est pas dans le dépôt.

## Lancer le programme

**Testé avec Python 3.12.11.** Aucune bibliothèque externe n'est requise.

```bash
python Projet_Data_engineering.py
```

## Exemple d'utilisation

```text
[Démarrage] Fichier '...\bibliotheque_perso\ma_bibliotheque.json' détecté et chargé avec succès.

--- MENU ---
1. Afficher
2. Ajouter
3. Rechercher
4. Supprimer
5. Modifier
6. Trier
7. Quitter
Entrer votre choix (1, 2, 3, 4, 5, 6 ou 7) :  2

--- AJOUTER UN LIVRE ---
Titre:  L'Enfant noir
Auteur:  Camara Laye
Categorie:  robbery
Livre ajouté avec l'ID n°3
Sauvegardé.

--- MENU ---
1. Afficher
2. Ajouter
3. Rechercher
4. Supprimer
5. Modifier
6. Trier
7. Quitter
Entrer votre choix (1, 2, 3, 4, 5, 6 ou 7) :  1

--- CONTENU DE LA BIBLIOTHÈQUE ---
Id_livre : 1
Titre : Coran
Auteur : ALLAH SWT
Categorie : Religious
Date_d'ajout : 15-12-2026 08:04:19

Id_livre : 2
Titre : Test
Auteur : T
Categorie : X
Date_d'ajout : 15-12-2026 08:38:52

Id_livre : 3
Titre : L'Enfant Noir
Auteur : CAMARA LAYE
Categorie : Robbery
Date_d'ajout : 16-12-2026 11:35:43


--- MENU ---
1. Afficher
2. Ajouter
3. Rechercher
4. Supprimer
5. Modifier
6. Trier
7. Quitter
Entrer votre choix (1, 2, 3, 4, 5, 6 ou 7) :  7

Fin du programme. Au revoir !
```

## Lancer les tests

Une suite de tests automatisés vérifie l'ajout, la suppression, la gestion des identifiants et la persistance des données :

```bash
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

## Améliorations possibles

* **Couverture de tests partielle :** Le fichier `test_bibliotheque.py` vérifie l'ajout, la suppression, les identifiants et la sauvegarde, mais les méthodes de **recherche**, de **modification** et de **tri** ne sont pas encore couvertes par des tests automatisés.
* **Validation des saisies et fichiers :** Renforcer la gestion des erreurs si le fichier `ma_bibliotheque.json` est modifié manuellement ou corrompu avant le chargement.
* **Passage à une base de données :** Remplacer le stockage JSON par SQLite pour gérer efficacement de plus grands volumes de données et des requêtes complexes.

