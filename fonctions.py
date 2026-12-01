"""Fonctions de calcul pour le gestionnaire de notes."""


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
