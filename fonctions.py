"""Fonctions de calcul et de sauvegarde pour le gestionnaire de notes."""

import json
import os

FICHIER_SAUVEGARDE = "notes.json"


def moyenne_ponderee(notes):
    """Calcule la moyenne pondérée d'une liste de (matiere, note, coefficient)."""
    total_coef = sum(coef for _, _, coef in notes)
    if total_coef == 0:
        return None
    return sum(note * coef for _, note, coef in notes) / total_coef


def mention(moyenne):
    """Retourne la mention correspondant à une moyenne sur 20."""
    if moyenne is None:
        return "Aucune note"
    if moyenne >= 16:
        return "Très bien"
    if moyenne >= 14:
        return "Bien"
    if moyenne >= 12:
        return "Assez bien"
    if moyenne >= 10:
        return "Validé"
    return "Non validé"


def meilleure_et_pire(notes):
    """Retourne la meilleure et la pire note sous forme de tuples."""
    if not notes:
        return None, None
    tri = sorted(notes, key=lambda n: n[1])
    return tri[-1], tri[0]


def sauvegarder(notes, fichier=FICHIER_SAUVEGARDE):
    """Enregistre les notes dans un fichier JSON."""
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)


def charger(fichier=FICHIER_SAUVEGARDE):
    """Charge les notes depuis le fichier JSON (liste vide s'il n'existe pas)."""
    if not os.path.exists(fichier):
        return []
    with open(fichier, encoding="utf-8") as f:
        return [tuple(n) for n in json.load(f)]
