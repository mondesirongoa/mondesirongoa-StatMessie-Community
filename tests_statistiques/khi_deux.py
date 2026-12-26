"""Khi-deux : ajustement, indépendance et variance normale."""
from math import isfinite
from .commun import donnees, VARR, resultat
from distributions import gamma_survie

def khi_deux_ajustement(observe,attendu,ddl=None,alpha=.05):
    o=donnees(observe); e=donnees(attendu)
    if len(o)!=len(e) or any(v<0 for v in o) or any(v<=0 for v in e): raise ValueError('Effectifs invalides.')
    if abs(sum(o)-sum(e))>1e-8*max(1,sum(o)): raise ValueError('Les totaux doivent être égaux.')
    ddl=len(o)-1 if ddl is None else ddl
    if ddl<=0: raise ValueError('Degrés de liberté invalides.')
    q=sum((a-b)**2/b for a,b in zip(o,e))
    return resultat(q,gamma_survie(ddl/2,q/2),alpha,ddl=ddl)

def khi_deux_independance(tableau,alpha=.05):
    t=[donnees(l,2) for l in tableau]
    if len(t)<2 or any(len(l)!=len(t[0]) for l in t) or any(v<0 for l in t for v in l): raise ValueError('Tableau invalide.')
    lignes=[sum(l) for l in t]; cols=[sum(c) for c in zip(*t)]; total=sum(lignes)
    if total<=0 or min(lignes+cols)<=0: raise ValueError('Marges nulles.')
    e=[[a*b/total for b in cols] for a in lignes]
    q=sum((t[i][j]-e[i][j])**2/e[i][j] for i in range(len(t)) for j in range(len(cols)))
    ddl=(len(t)-1)*(len(cols)-1)
    return resultat(q,gamma_survie(ddl/2,q/2),alpha,ddl=ddl,attendus=e)

def khi_deux_variance(x,variance_H0,alpha=.05):
    x=donnees(x)
    if not isfinite(variance_H0) or variance_H0<=0: raise ValueError('Variance H0 positive requise.')
    ddl=len(x)-1; q=ddl*VARR(x)/variance_H0
    p=2*min(gamma_survie(ddl/2,q/2),1-gamma_survie(ddl/2,q/2))
    return resultat(q,p,alpha,ddl=ddl)
