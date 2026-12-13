import unittest
from contextlib import redirect_stdout
from io import StringIO

from bibliotheque import Document, Livre, Magazine


def capture_affichage(document):
    sortie = StringIO()
    with redirect_stdout(sortie):
        document.afficher()
    return sortie.getvalue().strip()


class TestBibliotheque(unittest.TestCase):
    def test_document_attributes_and_display(self):
        document = Document("Introduction à Python", 2024)
        self.assertEqual(document.titre, "Introduction à Python")
        self.assertEqual(document.annee, 2024)
        self.assertEqual(
            capture_affichage(document),
            "Introduction à Python (2024)",
        )

    def test_livre_inheritance_attributes_and_display(self):
        livre = Livre("1984", 1949, "George Orwell")
        self.assertIsInstance(livre, Document)
        self.assertEqual(livre.titre, "1984")
        self.assertEqual(livre.annee, 1949)
        self.assertEqual(livre.auteur, "George Orwell")
        self.assertEqual(
            capture_affichage(livre),
            "Livre: 1984 par George Orwell (1949)",
        )

    def test_magazine_inheritance_attributes_and_display(self):
        magazine = Magazine("Science & Vie", 2023, 456)
        self.assertIsInstance(magazine, Document)
        self.assertEqual(magazine.titre, "Science & Vie")
        self.assertEqual(magazine.annee, 2023)
        self.assertEqual(magazine.numero, 456)
        self.assertEqual(
            capture_affichage(magazine),
            "Magazine: Science & Vie No. 456 (2023)",
        )

    def test_polymorphism(self):
        documents = [
            Livre("1984", 1949, "George Orwell"),
            Magazine("Science & Vie", 2023, 456),
            Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry"),
        ]
        self.assertEqual(
            [capture_affichage(document) for document in documents],
            [
                "Livre: 1984 par George Orwell (1949)",
                "Magazine: Science & Vie No. 456 (2023)",
                "Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943)",
            ],
        )


if __name__ == "__main__":
    unittest.main()
