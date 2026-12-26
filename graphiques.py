"""Prépare les données des graphiques, sans moteur graphique externe."""
from core import valider_donnees
from descriptive import quartiles, bornes_aberrantes

def histogramme(donnees, bornes):
    """Classes [a,b[ sauf la dernière [a,b]. Renvoie les effectifs."""
    valider_donnees(donnees); valider_donnees(bornes)
    if len(bornes)<2 or any(a>=b for a,b in zip(bornes,bornes[1:])): raise ValueError('Bornes non croissantes.')
    if min(donnees)<bornes[0] or max(donnees)>bornes[-1]: raise ValueError('Données hors classes.')
    return [sum(a<=x<b or (i==len(bornes)-2 and x==b) for x in donnees) for i,(a,b) in enumerate(zip(bornes,bornes[1:]))]

def boite_moustaches(donnees):
    """Résumé de Tukey, moustaches aux observations non aberrantes."""
    q1,q2,q3=quartiles(donnees); bas,haut=bornes_aberrantes(donnees)
    dedans=[x for x in donnees if bas<=x<=haut]
    return dict(Q1=q1,mediane=q2,Q3=q3,moustache_basse=min(dedans),moustache_haute=max(dedans),valeurs_aberrantes=[x for x in donnees if x<bas or x>haut])
