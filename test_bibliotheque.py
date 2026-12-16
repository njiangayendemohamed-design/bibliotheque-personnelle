
import tempfile
from pathlib import Path
from bibliotheque import Bibliotheque


def test_identifiants_apres_suppression():
    biblio = Bibliotheque()

    id1 = biblio.ajouter("L'Enfant noir", "Camara Laye", "robbery")
    assert id1 == 1, f"Attendu 1, obtenu {id1}"

    id2 = biblio.ajouter("Une si longue lettre", "Mariama Bâ", "romance")
    assert id2 == 2, f"Attendu 2, obtenu {id2}"

    biblio.supprimer(2)

    id3 = biblio.ajouter("Le Vieux Nègre et la Médaille", "Ferdinand Oyono", "history")
    assert id3 == 3, f"Attendu 3, obtenu {id3}"


def test_suppression_retire_livre():
    biblio = Bibliotheque()
    biblio.ajouter("L'Enfant noir", "Camara Laye", "robbery")
    biblio.ajouter("Une si longue lettre", "Mariama Bâ", "romance")

    assert biblio.supprimer(2) is True, "Le livre 2 aurait dû être supprimé"
    assert len(biblio.tous_les_livres) == 1, "Il reste plus d'un livre"
    assert biblio.supprimer(99) is False, "Le livre 99 existe"


def test_sauvegarde_et_rechargement():
    biblio = Bibliotheque()
    biblio.ajouter("Le Petit Prince", "Antoine de Saint-Exupéry", "history")
    id2 = biblio.ajouter("1984", "George Orwell", "war")
    biblio.supprimer(id2)

    with tempfile.TemporaryDirectory() as dossier_temp:
        fichier_temp = Path(dossier_temp) / "test_biblio.json"
        biblio.sauvegarder(fichier_temp)

        nouvelle_biblio = Bibliotheque()
        resultat_chargement = nouvelle_biblio.charger(fichier_temp)

        assert resultat_chargement is True, "charger() devrait retourner True"
        assert len(nouvelle_biblio.tous_les_livres) == 1, "Il devrait y avoir exactement 1 livre"
        assert nouvelle_biblio.tous_les_livres[0].titre == "Le Petit Prince", "Le titre du livre restant est incorrect"

        nouvel_id = nouvelle_biblio.ajouter("Dune", "Frank Herbert", "thriller")
        assert nouvel_id == 3, f"L'ID attendu était 3, mais obtenu {nouvel_id}"


if __name__ == "__main__":
    test_identifiants_apres_suppression()
    test_suppression_retire_livre()
    test_sauvegarde_et_rechargement()
    print("Tous les tests ont réussi !")
