"""Exercice 2 — Bibliothèque.

Les classes Livre et Magazine spécialisent Document et redéfinissent
afficher(). Des assertions intégrées vérifient les attributs, l'héritage,
les affichages, les cas supplémentaires et le polymorphisme.
"""

from contextlib import redirect_stdout
from io import StringIO


class Document:
    """Représente un document générique de la bibliothèque."""

    def __init__(self, titre, annee):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        """Affiche le titre et l'année du document."""
        print(f"{self.titre} ({self.annee})")


class Livre(Document):
    """Document de type livre, associé à un auteur."""

    def __init__(self, titre, annee, auteur):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        """Affiche les informations propres au livre."""
        print(f"Livre: {self.titre} par {self.auteur} ({self.annee})")


class Magazine(Document):
    """Document de type magazine, identifié par un numéro."""

    def __init__(self, titre, annee, numero):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        """Affiche les informations propres au magazine."""
        print(f"Magazine: {self.titre} No. {self.numero} ({self.annee})")


def texte_affiche(document):
    """Capture le texte produit par afficher() pour faciliter les tests."""
    sortie = StringIO()
    with redirect_stdout(sortie):
        document.afficher()
    return sortie.getvalue().strip()


if __name__ == "__main__":
    # Tests de Document : initialisation, attributs et affichage
    document = Document("Introduction à Python", 2024)
    assert document.titre == "Introduction à Python"
    assert document.annee == 2024
    assert texte_affiche(document) == "Introduction à Python (2024)"

    # Cas supplémentaire : document avec un titre contenant des caractères spéciaux
    document_special = Document("C++ & Python", 2025)
    assert document_special.titre == "C++ & Python"
    assert texte_affiche(document_special) == "C++ & Python (2025)"

    # Tests de Livre : héritage, attributs spécifiques et affichage
    livre = Livre("1984", 1949, "George Orwell")
    assert isinstance(livre, Document)
    assert livre.titre == "1984"
    assert livre.annee == 1949
    assert livre.auteur == "George Orwell"
    assert texte_affiche(livre) == "Livre: 1984 par George Orwell (1949)"

    # Cas supplémentaire : titre et auteur avec accents
    livre_francais = Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry")
    assert isinstance(livre_francais, Document)
    assert livre_francais.auteur == "Antoine de Saint-Exupéry"
    assert texte_affiche(livre_francais) == (
        "Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943)"
    )

    # Tests de Magazine : héritage, numéro et affichage
    magazine = Magazine("Science & Vie", 2023, 456)
    assert isinstance(magazine, Document)
    assert magazine.titre == "Science & Vie"
    assert magazine.annee == 2023
    assert magazine.numero == 456
    assert texte_affiche(magazine) == "Magazine: Science & Vie No. 456 (2023)"

    # Cas supplémentaire : numéro différent
    magazine_special = Magazine("Linux Magazine", 2026, 100)
    assert magazine_special.numero == 100
    assert texte_affiche(magazine_special) == "Magazine: Linux Magazine No. 100 (2026)"

    # Test du polymorphisme sur une collection mixte
    documents = [
        livre,
        magazine,
        Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry"),
        document,
    ]
    resultats = [texte_affiche(doc) for doc in documents]
    assert resultats == [
        "Livre: 1984 par George Orwell (1949)",
        "Magazine: Science & Vie No. 456 (2023)",
        "Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943)",
        "Introduction à Python (2024)",
    ]
    assert all(isinstance(doc, Document) for doc in documents)

    print("Tous les tests de l'exercice 2 sont réussis.\\n")
    for doc in documents:
        doc.afficher()
