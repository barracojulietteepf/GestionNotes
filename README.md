# 📊 Gestionnaire de notes

## Contexte du projet
Ce projet a été réalisé dans le cadre d'un TP à l'EPF. Il sert à mettre en pratique
la gestion de versions avec **Git** et **GitHub** : le développement a été découpé en
plusieurs étapes, chacune enregistrée par un commit, et la version rendue est figée par
la release **v1.0**.

Le programme permet à un étudiant de saisir ses notes avec leurs coefficients et de
calculer automatiquement sa moyenne générale, sa mention et un bilan de ses résultats.

## Objectifs
- Écrire des algorithmes clairs avec AlgoBox (variables, boucles, conditions, listes).
- Calculer une moyenne pondérée et en déduire une mention.
- Vérifier les saisies de l'utilisateur (note entre 0 et 20, coefficient positif).
- Suivre l'évolution du projet avec Git (commits réguliers et explicites).

## Fonctionnalités réalisées
**Version AlgoBox (`src/`)**
- ✅ `moyenne_ponderee.algo` : saisie de n matières, calcul de la moyenne pondérée, mention
- ✅ `bilan_notes.algo` : notes et coefficients stockés dans des listes, récapitulatif,
  moyenne, mention, meilleure et moins bonne note, nombre de notes sous 10
- ✅ Contrôle des saisies (boucles `TANT_QUE` tant que la valeur est invalide)

**Version Python (prolongement)**
- ✅ `main.py` / `fonctions.py` : menu complet (ajout, affichage, bilan, suppression)
  avec sauvegarde automatique dans `notes.json`

## Technologies utilisées
- **AlgoBox** (version 1.1 ou plus récente)
- **Python 3** pour la version avec menu (bibliothèque standard uniquement)
- **Git** et **GitHub** pour la gestion de versions

## Structure du projet
```
GestionNotes/
├── README.md
├── .gitignore
├── src/
│   ├── moyenne_ponderee.algo   # Moyenne pondérée + mention
│   └── bilan_notes.algo        # Bilan complet avec listes
├── main.py                     # Version Python : menu
└── fonctions.py                # Version Python : calculs et sauvegarde
```

## Ouvrir et exécuter les algorithmes (AlgoBox)
1. Installer AlgoBox : https://www.xm1math.net/algobox/
2. Télécharger le projet (bouton **Code → Download ZIP**, ou `git clone`).
3. Dans AlgoBox : **Fichier → Ouvrir**, puis choisir un fichier du dossier `src/`.
   Si le fichier n'apparaît pas, choisir « Tous les fichiers » dans la fenêtre d'ouverture
   (AlgoBox enregistre par défaut en `.alg`, le format interne est le même).
4. Cliquer sur **Tester l'algorithme**, puis **Lancer l'algorithme** et répondre aux questions.

Exemple d'exécution de `bilan_notes.algo` (3 matières) :
```
Matière 1 : 15/20 (coef 3)
Matière 2 : 12.5/20 (coef 2)
Matière 3 : 9/20 (coef 1)
Moyenne générale : 13.17 / 20
Mention : Assez bien
Meilleure note : matière 1 avec 15
Moins bonne note : matière 3 avec 9
Nombre de notes sous 10 : 1
```

## Exécuter la version Python
```bash
python3 main.py
```

## Version rendue
Release figée : **v1.0** (onglet *Releases* du dépôt).
