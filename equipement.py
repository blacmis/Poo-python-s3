from datetime import date


class Equipement:

    # attribut de classe : partagé par tous les équipements
    garantie_jours = 730
    ETATS_AUTORISES = ("neuf", "en service", "en panne")

    def __init__(self, identifiant, type_eq, date_achat, etat="neuf"):
        if not Equipement.identifiant_valide(identifiant):
            raise ValueError(f"Identifiant invalide : {identifiant!r}")
        self._identifiant = identifiant
        self.type_eq = type_eq
        self.date_achat = date_achat
        # on passe par le setter pour que l'état soit validé dès la création
        self.etat = etat

    # --- méthode statique : utilitaire lié à la classe ---

    @staticmethod
    def identifiant_valide(texte):
        return (
            isinstance(texte, str)
            and len(texte) >= 2
            and texte[0].isalpha()
            and texte[1:].isdigit()
        )

    # --- méthode de classe : autre façon de créer un équipement ---

    @classmethod
    def depuis_ligne(cls, ligne):
        identifiant, type_eq, texte_date, etat = ligne.split(";")
        return cls(identifiant, type_eq, date.fromisoformat(texte_date), etat)

    # --- propriétés ---

    @property
    def identifiant(self):
        # lecture seule : pas de setter
        return self._identifiant

    @property
    def etat(self):
        return self._etat

    @etat.setter
    def etat(self, valeur):
        if valeur not in self.ETATS_AUTORISES:
            raise ValueError(
                f"État invalide : {valeur!r} "
                f"(états autorisés : {', '.join(self.ETATS_AUTORISES)})"
            )
        self._etat = valeur

    # --- représentation ---

    def __str__(self):
        return f"{self.identifiant} | {self.type_eq} | {self.etat}"

    def __repr__(self):
        return (
            f"Equipement({self.identifiant!r}, "
            f"{self.type_eq!r}, "
            f"{self.etat!r}, "
            f"achat={self.date_achat})"
        )

    # --- comparaison ---

    def __eq__(self, autre):
        if not isinstance(autre, Equipement):
            return NotImplemented
        return self.identifiant == autre.identifiant

    def __hash__(self):
        return hash(self.identifiant)

    def __lt__(self, autre):
        if not isinstance(autre, Equipement):
            return NotImplemented
        return (self.date_achat, self.identifiant) < (autre.date_achat, autre.identifiant)

    # --- méthodes de la séance 2 ---

    def changer_etat(self, nouvel_etat):
        self.etat = nouvel_etat

    def est_en_panne(self):
        return self.etat == "en panne"

    def anciennete(self, aujourdhui):
        return (aujourdhui - self.date_achat).days

    def garantie_expiree(self, aujourdhui):
        return self.anciennete(aujourdhui) > self.garantie_jours