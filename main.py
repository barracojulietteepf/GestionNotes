"""Gestionnaire de notes : programme principal (menu en console)."""

from fonctions import moyenne_ponderee, mention


def main():
    notes = []
    while True:
        print("\n=== GESTIONNAIRE DE NOTES ===")
        print("1. Ajouter une note")
        print("2. Afficher les notes")
        print("3. Calculer la moyenne")
        print("4. Quitter")
        choix = input("Votre choix : ").strip()
        if choix == "1":
            matiere = input("Matière : ")
            note = float(input("Note (/20) : "))
            coef = float(input("Coefficient : "))
            notes.append((matiere, note, coef))
        elif choix == "2":
            for matiere, note, coef in notes:
                print(f"  {matiere} : {note}/20 (coef {coef})")
        elif choix == "3":
            moy = moyenne_ponderee(notes)
            if moy is None:
                print("  Aucune note enregistrée.")
            else:
                print(f"  Moyenne : {moy:.2f}/20 -> {mention(moy)}")
        elif choix == "4":
            print("Au revoir !")
            break


if __name__ == "__main__":
    main()
