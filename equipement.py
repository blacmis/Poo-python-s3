class Equipement:
    # Attributs de classe
    garantie_jours = 730
    ETATS_AUTORISES = ("neuf", "en service", "en panne")
    # Constructeur
    def __init__(self, identifiant, type_eq, date_achat, etat="neuf"):
        if not self.identifiant_valide(identifiant):
            raise ValueError(f"Identifiant invalide{identifiant!r}")
        self._identifiant = identifiant
        self.type_eq = type_eq
        self.date_achat = date_achat
        self.etat = etat

    @staticmethod
    def identifiant_valide(identifiant):
        return(
            isinstance(identifiant,str)
            and len(identifiant) == 3
            and identifiant[0] == "E"
            and identifiant[1:].isdigit()
        )
    # Getter de l'état

    @property
    def identifiant(self):
        return self._identifiant

    @property
    def etat(self):
        return self._etat
    # Setter de l'état avec validation
    @etat.setter
    def etat(self, valeur):
        if valeur not in self.ETATS_AUTORISES:
            raise ValueError(
                f"État invalide : {valeur!r} "
                f"(états autorisés : {', '.join(self.ETATS_AUTORISES)})"
            )
        self._etat = valeur
    # Représentation pour l'utilisateur
    def __str__(self):
        return f"{self.identifiant} | {self.type_eq} | {self.etat}"
    # Représentation pour le développeur
    def __repr__(self):
        return (
            f"Equipement({self.identifiant!r}, "
            f"{self.type_eq!r}, "
            f"{self.date_achat!r}, "
            f"{self.etat!r})"
        )
    # Mise à jour de l'état
    def changer_etat(self, nouvel_etat):
        self.etat = nouvel_etat
    # Vérification de l'état
    def est_en_panne(self):
        return self.etat == "en panne"
    # Déterminer l'ancienneté
    def anciennete(self, aujourd_hui):
        return (aujourd_hui - self.date_achat).days
    # Vérifier si la garantie a expiré
    def garantie_expiree(self, aujourd_hui):
        return self.anciennete(aujourd_hui) > self.garantie_jours
    # Vérifier si l'équipement doit être renouvelé
    def a_renouveler(self, aujourd_hui):
        return self.est_en_panne() or self.garantie_expiree(aujourd_hui)