"""Estimations ponctuelles et intervalles normaux approchés."""
from math import sqrt, log, isfinite
from statistics import NormalDist
from descriptive import moyenne as MOY, variance, ecart_type
from core import valider_donnees

def VARR(x): return variance(x,corrigee=True)
def erreur_standard(x): return sqrt(VARR(x)/len(x))
def moment(x,r):
    valider_donnees(x)
    if not isinstance(r,int) or r<0: raise ValueError('Ordre entier positif ou nul requis.')
    return sum(v**r for v in x)/len(x)
def maximum_vraisemblance(x,loi):
    """Renvoie les paramètres MV : normale (mu, sigma²), autres : paramètre unique."""
    valider_donnees(x)
    if loi=='normale': return (MOY(x),variance(x))
    if loi=='bernoulli':
        if any(v not in (0,1) for v in x): raise ValueError('Données de Bernoulli invalides.')
        return MOY(x)
    if loi=='poisson':
        if any(v<0 or int(v)!=v for v in x): raise ValueError('Comptages entiers requis.')
        return MOY(x)
    if loi=='exponentielle':
        if min(x)<0 or MOY(x)<=0: raise ValueError('Observations non négatives et moyenne positive requises.')
        return 1/MOY(x)
    raise ValueError('Loi non prise en charge.')
def intervalle_confiance(x,confiance=.95):
    """IC normal approché de la moyenne, variance inconnue (grand échantillon)."""
    if not 0<confiance<1: raise ValueError('Confiance invalide.')
    z=NormalDist().inv_cdf((1+confiance)/2); m=MOY(x); e=z*erreur_standard(x)
    return m-e,m+e
