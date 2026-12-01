"""Gestionnaire de notes : programme principal (menu en console)."""

from fonctions import moyenne_ponderee, mention, meilleure_et_pire, sauvegarder, charger


def lire_nombre(message, minimum, maximum):
    """Redemande la saisie tant qu'elle n'est pas un nombre entre minimum et maximum."""
    while True:
        saisie = input(message).replace(",", ".")
        try:
            valeur = float(saisie)
        except ValueError:
            print("  Merci d'entrer un nombre.")
            continue
        if minimum <= valeur <= maximum:
            return valeur
        print(f"  La valeur doit être entre {minimum} et {maximum}.")


def ajouter_note(notes):
    matiere = input("Matière : ").strip()
    if not matiere:
        print("  Le nom de la matière ne peut pas être vide.")
        return
    note = lire_nombre("Note (/20) : ", 0, 20)
    coef = lire_nombre("Coefficient : ", 0.5, 10)
    notes.append((matiere, note, coef))
    sauvegarder(notes)
    print("  Note ajoutée et sauvegardée.")


def afficher_notes(notes):
    if not notes:
        print("  Aucune note enregistrée.")
        return
    print(f"  {'N°':<4}{'Matière':<20}{'Note':>6}{'Coef':>6}")
    for i, (matiere, note, coef) in enumerate(notes, start=1):
        print(f"  {i:<4}{matiere:<20}{note:>6.2f}{coef:>6g}")


def afficher_bilan(notes):
    moy = moyenne_ponderee(notes)
    if moy is None:
        print("  Aucune note enregistrée.")
        return
    meilleure, pire = meilleure_et_pire(notes)
    print(f"  Moyenne générale : {moy:.2f}/20 -> {mention(moy)}")
    print(f"  Meilleure note : {meilleure[0]} ({meilleure[1]:g})")
    print(f"  Moins bonne note : {pire[0]} ({pire[1]:g})")


def supprimer_note(notes):
    afficher_notes(notes)
    if not notes:
        return
    numero = int(lire_nombre("Numéro de la note à supprimer : ", 1, len(notes)))
    matiere = notes.pop(numero - 1)[0]
    sauvegarder(notes)
    print(f"  Note de {matiere} supprimée.")


def main():
    notes = charger()
    actions = {"1": ajouter_note, "2": afficher_notes, "3": afficher_bilan, "4": supprimer_note}
    while True:
        print("\n=== GESTIONNAIRE DE NOTES ===")
        print("1. Ajouter une note")
        print("2. Afficher les notes")
        print("3. Moyenne et bilan")
        print("4. Supprimer une note")
        print("5. Quitter")
        choix = input("Votre choix : ").strip()
        if choix == "5":
            print("Au revoir !")
            break
        if choix in actions:
            actions[choix](notes)
        else:
            print("  Choix invalide.")


if __name__ == "__main__":
    main()
