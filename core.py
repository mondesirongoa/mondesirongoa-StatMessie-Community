"""StatMessie — Core : calculs primaires et validation des données.

Bibliothèque statistique Python, phase 1.
Aucune dépendance statistique externe.
"""

import math


def valider_donnees(donnees):
    """Vérifie que les données forment une liste non vide de nombres finis.

    Retourne True si la liste est valide ; sinon lève une exception.
    """
    if not isinstance(donnees, list):
        raise TypeError("Les données doivent être une liste.")
    if len(donnees) == 0:
        raise ValueError("La liste ne doit pas être vide.")
    for valeur in donnees:
        if isinstance(valeur, bool) or not isinstance(valeur, (int, float)):
            raise TypeError("Chaque observation doit être un nombre.")
        if isinstance(valeur, float) and not math.isfinite(valeur):
            raise ValueError("Chaque observation doit être un nombre fini.")
    return True


def effectif(donnees):
    """Renvoie le nombre d'observations."""
    valider_donnees(donnees)
    return len(donnees)


def somme(donnees):
    """Calcule la somme des observations."""
    valider_donnees(donnees)
    resultat = 0
    for valeur in donnees:
        resultat = resultat + valeur
    return resultat


def somme_carres(donnees):
    """Calcule la somme des carrés des observations."""
    valider_donnees(donnees)
    resultat = 0
    for valeur in donnees:
        resultat = resultat + valeur * valeur
    return resultat
