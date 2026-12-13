"""Exercice 1 — Gestion des employés.

Les tests par assertions sont intégrés au bloc principal afin de vérifier
les attributs, les calculs, l'héritage, les cas limites et le polymorphisme.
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
    # Tests de la classe Employe : initialisation, attributs et affichage
    employe = Employe("Alice", 2000)
    assert employe.nom == "Alice"
    assert employe.salaire_base == 2000
    assert employe.salaire_total() == 2000
    assert str(employe) == "Alice gagne 2000 €"

    # Cas supplémentaire : salaire nul
    stagiaire = Employe("Eve", 0)
    assert stagiaire.salaire_total() == 0
    assert str(stagiaire) == "Eve gagne 0 €"

    # Tests de Manager : héritage, attributs, prime et salaire total
    manager = Manager("Bob", 2500, 800)
    assert isinstance(manager, Employe)
    assert manager.nom == "Bob"
    assert manager.salaire_base == 2500
    assert manager.prime == 800
    assert manager.salaire_total() == 3300
    assert str(manager) == "Bob gagne 3300 €"

    # Cas supplémentaires : manager sans prime et prime élevée
    manager_sans_prime = Manager("Omar", 3000, 0)
    manager_prime = Manager("Sara", 3000, 1500)
    assert manager_sans_prime.salaire_total() == 3000
    assert manager_prime.salaire_total() == 4500
    assert str(manager_prime) == "Sara gagne 4500 €"

    # Tests de Developpeur : bonus Python et autre technologie
    developpeur_python = Developpeur("Charlie", 2200, "Python")
    developpeur_java = Developpeur("Dina", 2200, "Java")
    assert isinstance(developpeur_python, Employe)
    assert developpeur_python.technologie == "Python"
    assert developpeur_python.salaire_total() == 2700
    assert developpeur_java.salaire_total() == 2500
    assert str(developpeur_python) == "Charlie gagne 2700 €"
    assert str(developpeur_java) == "Dina gagne 2500 €"

    # Vérification d'autres technologies : elles reçoivent le bonus standard
    developpeur_c = Developpeur("Yassine", 1800, "C++")
    developpeur_web = Developpeur("Lina", 1800, "JavaScript")
    assert developpeur_c.salaire_total() == 2100
    assert developpeur_web.salaire_total() == 2100

    # Vérification du polymorphisme sur plusieurs types d'employés
    equipe = [employe, manager, developpeur_python, manager_sans_prime]
    assert [personne.salaire_total() for personne in equipe] == [
        2000, 3300, 2700, 3000
    ]
    assert [str(personne) for personne in equipe] == [
        "Alice gagne 2000 €",
        "Bob gagne 3300 €",
        "Charlie gagne 2700 €",
        "Omar gagne 3000 €",
    ]

    print("Tous les tests de l'exercice 1 sont réussis.\\n")
    for personne in equipe:
        print(personne)
