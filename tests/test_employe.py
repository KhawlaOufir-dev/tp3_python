import unittest

from employe import Employe, Manager, Developpeur


class TestEmploye(unittest.TestCase):
    def test_employe_initialization_and_salary(self):
        employe = Employe("Alice", 2000)
        self.assertEqual(employe.nom, "Alice")
        self.assertEqual(employe.salaire_base, 2000)
        self.assertEqual(employe.salaire_total(), 2000)

    def test_employe_string_representation(self):
        self.assertEqual(str(Employe("Alice", 2000)), "Alice gagne 2000 €")

    def test_manager_inheritance_and_salary_with_bonus(self):
        manager = Manager("Bob", 2500, 800)
        self.assertIsInstance(manager, Employe)
        self.assertEqual(manager.prime, 800)
        self.assertEqual(manager.salaire_total(), 3300)
        self.assertEqual(str(manager), "Bob gagne 3300 €")

    def test_python_developer_bonus(self):
        developpeur = Developpeur("Charlie", 2200, "Python")
        self.assertIsInstance(developpeur, Employe)
        self.assertEqual(developpeur.technologie, "Python")
        self.assertEqual(developpeur.salaire_total(), 2700)

    def test_other_technology_developer_bonus(self):
        developpeur = Developpeur("Dina", 2200, "Java")
        self.assertEqual(developpeur.salaire_total(), 2500)

    def test_polymorphism(self):
        equipe = [
            Employe("Alice", 2000),
            Manager("Bob", 2500, 800),
            Developpeur("Charlie", 2200, "Python"),
        ]
        self.assertEqual(
            [personne.salaire_total() for personne in equipe],
            [2000, 3300, 2700],
        )


if __name__ == "__main__":
    unittest.main()
