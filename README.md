# TP3 Python — Héritage et polymorphisme

Ce dépôt contient les deux exercices du TP sur la programmation orientée objet en Python.

## Structure du projet

```text
tp3_python/
├── employe.py
├── bibliotheque.py
└── README.md
```

## Exercice 1 — Gestion des employés

Fichier : `employe.py`

- `Employe` représente un employé standard.
- `Manager` hérite de `Employe` et ajoute une prime au salaire de base.
- `Developpeur` hérite de `Employe` et reçoit un bonus de 500 € avec Python, ou de 300 € avec une autre technologie.
- La méthode `salaire_total()` est redéfinie dans les sous-classes.
- La méthode `__str__()` de la classe de base utilise `salaire_total()`, ce qui illustre le polymorphisme.

### Exécution et tests

```bash
python employe.py
```

Le bloc principal contient des tests automatisés avec `assert` pour vérifier les attributs, les calculs, l'héritage, la représentation textuelle et le polymorphisme.

## Exercice 2 — Bibliothèque

Fichier : `bibliotheque.py`

- `Document` définit les attributs communs `titre` et `annee`.
- `Livre` hérite de `Document` et ajoute l'attribut `auteur`.
- `Magazine` hérite de `Document` et ajoute l'attribut `numero`.
- Les sous-classes redéfinissent `afficher()` pour présenter leurs informations spécifiques.

### Exécution et tests

```bash
python bibliotheque.py
```

Le bloc principal vérifie les attributs, les relations d'héritage, les sorties exactes de chaque méthode `afficher()` et le polymorphisme sur une collection mixte.

## Prérequis

- Python 3.8 ou version ultérieure.
- Aucune bibliothèque externe n'est nécessaire.

## Exécuter les deux exercices

Depuis la racine du dépôt :

```bash
python employe.py
python bibliotheque.py
```

Chaque fichier exécute ses assertions avant d'afficher les résultats des exemples. Si une assertion échoue, Python interrompt l'exécution avec une erreur permettant d'identifier le test concerné.
