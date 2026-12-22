# POO Python - Séance 2

Auteur : TANGOUA ZANGUE ODIN PAVEL

## Ce que la classe apporte

- Tous les équipements ont la même structure. Si j'appelle `Equipement()` sans arguments, Python lève une `TypeError`, alors qu'avec un dictionnaire un équipement incomplet passait sans aucune réaction.
- Les données et les actions sont au même endroit : `pc.changer_etat("en panne")` remplace `changer_etat(parc, "E01", "en panne")`.
- Une faute de frappe en lecture (`pc.etatt`) donne une `AttributeError` qui nomme l'attribut inexistant.
- L'objet sait se présenter (`__str__`, `__repr__`) et `garantie_jours` est défini une seule fois pour tous les équipements.

## Ce qui reste à résoudre

- Une valeur absurde est acceptée : `pc.etat = "xyz"` ne provoque aucune erreur (séance 3).
- Une faute de frappe en écriture (`pc.etta = "en panne"`) crée un nouvel attribut en silence, et `pc.etat` reste inchangé (séance 3).
- Un ordinateur et une imprimante ne se distinguent que par un texte : il n'y a pas encore de types d'équipements distincts (séance 4).
- Les équipements ne sont reliés à aucun autre objet, comme un utilisateur ou un service (séance 5).

## Cas d'usage

- La classe accepte uniquement les états "neuf", "en service" et "en panne", dès la création de l'objet comme à chaque modification.
- Elle refuse un identifiant mal formé (par exemple "X" ou "???") : il faut une lettre suivie de chiffres, comme E01.
- L'identifiant est en lecture seule : le modifier après la création lève une AttributeError.
- Deux équipements de même identifiant sont égaux, même si leurs autres données diffèrent.
- On peut trier les équipements par date d'achat, puis par identifiant.
- Toutes ces règles sont dans la classe : demo.py ne contient aucune validation.