"""Calculateur pédagogique de TVA pour un projet étudiant BTS CG."""


def calculer_tva(montant_ht: float, taux_tva: float):
    """Renvoie le montant de TVA et le montant TTC."""
    if montant_ht < 0:
        raise ValueError("Le montant HT ne peut pas être négatif.")
    if taux_tva < 0:
        raise ValueError("Le taux de TVA ne peut pas être négatif.")

    montant_tva = montant_ht * taux_tva / 100
    montant_ttc = montant_ht + montant_tva
    return montant_tva, montant_ttc


if __name__ == "__main__":
    print("=== Calculateur de TVA (outil pédagogique) ===")
    try:
        ht = float(input("Montant hors taxes (€) : ").replace(",", "."))
        taux = float(input("Taux de TVA (%) : ").replace(",", "."))
        tva, ttc = calculer_tva(ht, taux)
        print(f"Montant de TVA : {tva:.2f} €")
        print(f"Montant TTC : {ttc:.2f} €")
    except ValueError as erreur:
        print(f"Entrée invalide : {erreur}")
