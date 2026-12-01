# 📊 Gestionnaire de notes

## Contexte du projet
Ce projet a été réalisé dans le cadre d'un TP à l'EPF. Il sert à mettre en pratique
la gestion de versions avec **Git** et **GitHub** : le développement a été découpé en
plusieurs étapes, chacune enregistrée par un commit.

Le programme permet à un étudiant de saisir ses notes avec leurs coefficients et de
calculer automatiquement sa moyenne générale.

## Objectifs
- Écrire un programme Python simple, organisé en deux fichiers (fonctions / programme principal).
- Calculer une moyenne pondérée et en déduire une mention.
- Conserver les notes entre deux utilisations grâce à une sauvegarde dans un fichier.
- Suivre l'évolution du projet avec Git (commits réguliers et explicites).

## Fonctionnalités réalisées
- ✅ Ajout d'une note (matière, note sur 20, coefficient)
- ✅ Affichage de toutes les notes sous forme de tableau
- ✅ Calcul de la moyenne pondérée et de la mention (Très bien, Bien, Assez bien, Validé, Non validé)
- ✅ Affichage de la meilleure et de la moins bonne note
- ✅ Suppression d'une note
- ✅ Sauvegarde automatique dans `notes.json` et rechargement au démarrage
- ✅ Vérification des saisies (nombre attendu, note entre 0 et 20, virgule acceptée)

## Technologies utilisées
- **Python 3** (bibliothèque standard uniquement : `json`, `os`)
- **Git** et **GitHub** pour la gestion de versions
- Éditeur au choix : VS Code, PyCharm…

## Structure du projet
```
GestionNotes/
├── README.md
├── .gitignore
├── main.py        # Menu et interaction avec l'utilisateur
└── fonctions.py   # Calculs (moyenne, mention) et sauvegarde JSON
```

## Lancer le projet
```bash
python3 main.py
```

Exemple :
```
=== GESTIONNAIRE DE NOTES ===
1. Ajouter une note
2. Afficher les notes
3. Moyenne et bilan
4. Supprimer une note
5. Quitter
Votre choix : 3
  Moyenne générale : 13.17/20 -> Assez bien
  Meilleure note : Maths (15)
  Moins bonne note : Anglais (9)
```

## Historique des commits
L'historique est consultable dans l'onglet **Commits** du dépôt GitHub ou avec `git log --oneline`.
