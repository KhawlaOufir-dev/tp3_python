"""Exercice 1 — Gestion des employés.

Les tests par assertions sont intégrés au bloc principal afin de pouvoir
vérifier le comportement des trois classes en exécutant directement ce fichier.
"""


class Employe:
    """Représente un employé standard."""

    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    def salaire_total(self):
        """Retourne le salaire de base."""
        return self.salaire_base

    def __str__(self):
        """Retourne une représentation lisible du salaire."""
        return f"{self.nom} gagne {self.salaire_total()} €"


class Manager(Employe):
    """Employé qui reçoit une prime de management."""

    def __init__(self, nom, salaire_base, prime):
        super().__init__(nom, salaire_base)
        self.prime = prime

    def salaire_total(self):
        """Ajoute la prime au salaire de base."""
        return self.salaire_base + self.prime


class Developpeur(Employe):
    """Employé dont le bonus dépend de sa technologie principale."""

    def __init__(self, nom, salaire_base, technologie):
        super().__init__(nom, salaire_base)
        self.technologie = technologie

    def salaire_total(self):
        """Accorde 500 € aux développeurs Python, sinon 300 €."""
        bonus = 500 if self.technologie == "Python" else 300
        return self.salaire_base + bonus


if __name__ == "__main__":
    # Tests de la classe Employe
    employe = Employe("Alice", 2000)
    assert employe.nom == "Alice"
    assert employe.salaire_base == 2000
    assert employe.salaire_total() == 2000
    assert str(employe) == "Alice gagne 2000 €"

    # Tests de la classe Manager et de l'héritage
    manager = Manager("Bob", 2500, 800)
    assert isinstance(manager, Employe)
    assert manager.nom == "Bob"
    assert manager.salaire_base == 2500
    assert manager.prime == 800
    assert manager.salaire_total() == 3300
    assert str(manager) == "Bob gagne 3300 €"

    # Tests de la classe Developpeur et de ses deux cas de bonus
    developpeur_python = Developpeur("Charlie", 2200, "Python")
    developpeur_autre = Developpeur("Dina", 2200, "Java")
    assert isinstance(developpeur_python, Employe)
    assert developpeur_python.technologie == "Python"
    assert developpeur_python.salaire_total() == 2700
    assert developpeur_autre.salaire_total() == 2500
    assert str(developpeur_python) == "Charlie gagne 2700 €"
    assert str(developpeur_autre) == "Dina gagne 2500 €"

    # Vérification du polymorphisme : la même méthode est appelée
    # sur des objets de types différents.
    equipe = [employe, manager, developpeur_python]
    assert [personne.salaire_total() for personne in equipe] == [2000, 3300, 2700]

    print("Tous les tests de l'exercice 1 sont réussis.\n")
    for personne in equipe:
        print(personne)
