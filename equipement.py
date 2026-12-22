from datetime import date 

class Equipement:

    #attritbue de la classe destine a chaque equipement
    garantie_jours = 730

    def __init__(self,identifiant, type_eq, date_achat, etat="neuf"):
        self.identifiant = identifiant
        self.type_eq = type_eq
        self.date_achat = date_achat
        self.etat = etat

    # representation visuel pour les utilisateur

    def __str__(self):
        return f"{self.identifiant} | {self.type_eq} | {self.etat}"

    #representation visuel pour le developpeur
    
    def __repr__(self):
        return (
            f"Equipement({self.identifiant!r}, "
            f"{self.type_eq!r}, "
            f"{self.etat!r}, "
            f"achat={self.date_achat})"
        )
    #mise a jour de l'etat de l'equipement 
    def changer_etat(self,nouvel_etat):
        self.etat = nouvel_etat

    # verification de l'etat de l'equipement
    def est_en_panne(self):
        return self.etat == "en panne"

    # determiner le temps de l'appareil

    def anciennete(self,aujourdhui):
        return (aujourdhui - self.date_achat).days

    #verifier si la garantie a expirer 

    def garantie_expiree(self,aujourdhui):
        return self.anciennete(aujourdhui) > self.garantie_jours


    def a_renouveler(self, aujourdhui):
        return self.est_en_panne() or self.garantie_expiree(aujourdhui)
