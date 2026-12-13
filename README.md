# TP3 Python — Héritage et polymorphisme

Ce dépôt contient les deux exercices du TP sur la programmation orientée objet en Python.

## Structure du projet

```text
tp3_python/
├── employe.py
├── bibliotheque.py
├── tests/
│   ├── test_employe.py
│   └── test_bibliotheque.py
├── .github/
│   └── workflows/
│       └── tests.yml
└── README.md
```

## Exercice 1 — Gestion des employés

Fichier : `employe.py`

- `Employe` représente un employé standard.
- `Manager` hérite de `Employe` et ajoute une prime au salaire de base.
- `Developpeur` hérite de `Employe` et reçoit un bonus de 500 € avec Python, ou de 300 € avec une autre technologie.
- La méthode `salaire_total()` est redéfinie dans les sous-classes.
- La méthode `__str__()` de la classe de base utilise `salaire_total()`, ce qui illustre le polymorphisme.

## Exercice 2 — Bibliothèque

Fichier : `bibliotheque.py`

- `Document` définit les attributs communs `titre` et `annee`.
- `Livre` hérite de `Document` et ajoute l'attribut `auteur`.
- `Magazine` hérite de `Document` et ajoute l'attribut `numero`.
- Les sous-classes redéfinissent `afficher()` pour présenter leurs informations spécifiques.

## Exécuter les tests automatisés

Prérequis : Python 3.8 ou version ultérieure. Aucune bibliothèque externe n'est nécessaire.

Depuis la racine du dépôt, exécuter :

```bash
python -m unittest discover -s tests -v
```

La suite utilise le module standard `unittest`. Elle vérifie notamment :

- l'initialisation et les attributs des objets ;
- les calculs de salaire et les bonus ;
- l'héritage entre les classes ;
- les sorties des méthodes `__str__()` et `afficher()` ;
- le polymorphisme sur des collections d'objets différents.

Il est également possible d'exécuter séparément les exemples et assertions intégrés aux fichiers :

```bash
python employe.py
python bibliotheque.py
```

## Intégration continue

Le workflow GitHub Actions situé dans `.github/workflows/tests.yml` lance automatiquement la suite de tests à chaque push et à chaque pull request. Le résultat est consultable dans l'onglet **Actions** du dépôt.
