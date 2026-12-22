def creer_equipement(identifiant, type_eq, etat="neuf"):
    return {
        "id": identifiant,
        "type": type_eq,
        "etat": etat
    }


def ajouter_equipement(parc, equipement):
    parc.append(equipement)

def afficher_equipement(equipement):
    print(f"{equipement['id']} | {equipement['type']} | {equipement['etat']}")


def afficher_parc(parc):
    for equipement in parc:
        afficher_equipement(equipement)


def chercher_equipement(parc, identifiant):
    for equipement in parc:
        if equipement["id"] == identifiant:
            return equipement
    return None


def changer_etat(parc, identifiant, nouvel_etat):
    equipement = chercher_equipement(parc, identifiant)

    if equipement is not None:
        equipement["etat"] = nouvel_etat
    else:
        print(f"Équipement {identifiant} introuvable")

def compter_par_etat(parc):
    compteurs = {}

    for equipement in parc:
        etat = equipement["etat"]
        compteurs[etat] = compteurs.get(etat, 0) + 1

    return compteurs

def main():
    parc = []

    # Création des équipements
    e1 = creer_equipement("E01", "Ordinateur")
    e2 = creer_equipement("E02", "Ordinateur")
    e3 = creer_equipement("E03", "Imprimante")
    e4 = creer_equipement("E04", "Scanner")

    # Ajout des équipements au parc
    ajouter_equipement(parc, e1)
    ajouter_equipement(parc, e2)
    ajouter_equipement(parc, e3)
    ajouter_equipement(parc, e4)

    # Affichage du parc
    print("=== Liste des équipements ===")
    afficher_parc(parc)

    # Modification de l'état
    print("\n=== Modification d'un équipement ===")
    changer_etat(parc, "E01", "en panne")

    # Tentative de modification d'un équipement inexistant
    changer_etat(parc, "E99", "en panne")

    # Affichage des statistiques
    print("\n=== Statistiques par état ===")
    statistiques = compter_par_etat(parc)

    for etat, nombre in statistiques.items():
        print(f"{etat} : {nombre}")


if __name__ == "__main__":
    main()