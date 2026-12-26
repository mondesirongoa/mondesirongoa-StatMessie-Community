"""StatMessie — Statistiques descriptives (sans bibliothèque externe).
Placer ce fichier à côté de core.py.
"""
from math import sqrt
from core import valider_donnees, effectif, somme


def moyenne(donnees):
    """Moyenne arithmétique."""
    return somme(donnees) / effectif(donnees)


def mediane(donnees):
    """Médiane ; ne modifie pas la liste initiale."""
    n = effectif(donnees)
    valeurs = sorted(donnees)
    if n % 2 == 1:
        return valeurs[n // 2]
    return (valeurs[n // 2 - 1] + valeurs[n // 2]) / 2


def frequences(donnees):
    """Dictionnaire valeur -> nombre d'occurrences."""
    valider_donnees(donnees)
    comptes = {}
    for x in donnees:
        comptes[x] = comptes.get(x, 0) + 1
    return comptes


def mode(donnees):
    """Liste des valeurs les plus fréquentes, triées.
    Si toutes ont la même fréquence, renvoie toutes les valeurs.
    """
    comptes = frequences(donnees)
    maximum = max(comptes.values())
    return sorted(x for x in comptes if comptes[x] == maximum)


def variance(donnees, *, corrigee=False):
    """Variance descriptive (division par n), ou corrigée (n-1)."""
    n = effectif(donnees)
    if not isinstance(corrigee, bool):
        raise TypeError('corrigee doit être un booléen.')
    if corrigee and n < 2:
        raise ValueError('La variance corrigée exige au moins deux observations.')
    m = moyenne(donnees)
    total = 0.0
    for x in donnees:
        total += (x - m) ** 2
    return total / (n - 1 if corrigee else n)


def ecart_type(donnees, *, corrigee=False):
    """Racine carrée de la variance choisie."""
    return sqrt(variance(donnees, corrigee=corrigee))


def minimum(donnees):
    valider_donnees(donnees)
    return min(donnees)


def maximum(donnees):
    valider_donnees(donnees)
    return max(donnees)


def etendue(donnees):
    return maximum(donnees) - minimum(donnees)


def quartiles(donnees):
    """Quartiles selon les rangs ceil(n/4) et ceil(3n/4).
    Q2 est la médiane usuelle. Convention de rang, sans interpolation.
    """
    n = effectif(donnees)
    valeurs = sorted(donnees)
    return (valeurs[(n + 3) // 4 - 1], mediane(donnees),
            valeurs[(3 * n + 3) // 4 - 1])


def ecart_interquartile(donnees):
    q1, _, q3 = quartiles(donnees)
    return q3 - q1


def covariance(x, y, *, corrigee=False):
    """Covariance de deux séries appariées (division par n ou n-1)."""
    n = effectif(x)
    if effectif(y) != n:
        raise ValueError('Les deux séries doivent avoir le même effectif.')
    if not isinstance(corrigee, bool):
        raise TypeError('corrigee doit être un booléen.')
    if corrigee and n < 2:
        raise ValueError('La covariance corrigée exige deux observations.')
    mx, my = moyenne(x), moyenne(y)
    total = 0.0
    for a, b in zip(x, y):
        total += (a - mx) * (b - my)
    return total / (n - 1 if corrigee else n)


def correlation_pearson(x, y):
    """Corrélation linéaire de Pearson ; indéfinie si une série est constante."""
    cov = covariance(x, y)
    sx, sy = ecart_type(x), ecart_type(y)
    if sx == 0 or sy == 0:
        raise ValueError('La corrélation est indéfinie pour une série constante.')
    return cov / (sx * sy)


def bornes_aberrantes(donnees):
    """Bornes de Tukey : Q1 - 1,5 EIQ et Q3 + 1,5 EIQ."""
    q1, _, q3 = quartiles(donnees)
    eiq = q3 - q1
    return (q1 - 1.5 * eiq, q3 + 1.5 * eiq)


def valeurs_aberrantes(donnees):
    """Observations strictement hors des bornes, dans l'ordre initial.
    Les répétitions sont conservées. Une liste vide signifie aucune détection.
    """
    borne_inf, borne_sup = bornes_aberrantes(donnees)
    return [x for x in donnees if x < borne_inf or x > borne_sup]


def resume_quartiles(donnees):
    """Regroupe les quartiles, l'écart interquartile et les valeurs aberrantes."""
    q1, q2, q3 = quartiles(donnees)
    borne_inf, borne_sup = bornes_aberrantes(donnees)
    return {
        'Q1': q1, 'Q2': q2, 'Q3': q3,
        'ecart_interquartile': q3 - q1,
        'borne_inferieure': borne_inf, 'borne_superieure': borne_sup,
        'valeurs_aberrantes': valeurs_aberrantes(donnees)
    }
