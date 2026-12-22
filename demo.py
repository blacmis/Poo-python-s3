"""Séance 3 - Démonstration de la classe Equipement sécurisée."""

from equipement import Equipement

LIGNES = [
    "E01;Ordinateur;2023-03-15;neuf",
    "E02;Serveur;2021-09-01;en service",
    "E03;Imprimante;2025-06-20;neuf",
    "E04;Ordinateur;2024-11-05;en service",
    "E05;Scanner;2022-02-10;cassé",
    "X;Routeur;2022-02-10;neuf",
    "E06;Switch;2024-13-01;neuf",
]


def charger_parc(lignes):
    """Construit la liste d'équipements, en ignorant les lignes invalides."""
    parc = []
    for ligne in lignes:
        try:
            parc.append(Equipement.depuis_ligne(ligne))
        except ValueError as erreur:
            print(f"Ligne ignorée ({ligne}) : {erreur}")
    return parc


def main():
    print("--- Chargement ---")
    parc = charger_parc(LIGNES)
    print(f"{len(parc)} équipements chargés")

    print("--- Parc trié par date d'achat ---")
    for equipement in sorted(parc):
        print(equipement.date_achat.isoformat(), equipement)
    print("Plus ancien :", min(parc).identifiant)
    print("Plus récent :", max(parc).identifiant)

    print("--- Opérations refusées ---")
    pc = parc[0]
    try:
        pc.etat = "xyz"
    except ValueError as erreur:
        print("Refusé :", erreur)
    try:
        pc.identifiant = "Z9"
    except AttributeError as erreur:
        print("Refusé :", erreur)

    print("--- Égalité ---")
    copie = Equipement("E01", "Ordinateur", parc[1].date_achat)
    print(pc == copie, pc is copie, hash(pc) == hash(copie))
    print(len({pc, copie}), "équipement distinct dans l'ensemble")


if __name__ == "__main__":
    main()