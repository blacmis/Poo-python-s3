"""Séance 2 - Script de démonstration de la classe Equipement."""

from datetime import date
from equipement import Equipement

parc = [
    Equipement("E01", "Ordinateur", date(2023, 3, 15)),
    Equipement("E02", "Serveur", date(2021, 9, 1), "en service"),
    Equipement("E03", "Imprimante", date(2025, 6, 20)),
    Equipement("E04", "Ordinateur", date(2024, 11, 5), "en service"),
]


def chercher_equipement(parc, identifiant):
    """Renvoie l'objet trouvé, ou None."""
    for equipement in parc:
        if equipement.identifiant == identifiant:
            return equipement
    return None


def compter_par_etat(parc):
    """Renvoie un dictionnaire {etat: nombre d'équipements}."""
    compteurs = {}
    for equipement in parc:
        compteurs[equipement.etat] = compteurs.get(equipement.etat, 0) + 1
    return compteurs


def main():
    reference = date(2026, 12, 1)

    print("--- Parc ---")
    for equipement in parc:
        print(equipement)

    e03 = chercher_equipement(parc, "E03")
    e03.changer_etat("en panne")
    print(e03, "-> en panne ?", e03.est_en_panne())

    print(f"--- Garantie expirée au {reference.isoformat()} ---")
    for equipement in parc:
        if equipement.garantie_expiree(reference):
            print(f"{equipement.identifiant} {equipement.anciennete(reference)} jours")

    print("--- Compteurs ---")
    print(compter_par_etat(parc))


if __name__ == "__main__":
    main()