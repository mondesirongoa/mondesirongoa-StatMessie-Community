"""Tests bilatéraux de moyenne : un échantillon, paires, Welch."""
from math import sqrt
from .commun import donnees, MOY, VARR, resultat
from distributions import student_bilaterale

def student_une_moyenne(x, moyenne_H0=0, alpha=.05):
    x=donnees(x); n=len(x); v=VARR(x)
    if v<=0: raise ValueError('Variance nulle.')
    t=(MOY(x)-moyenne_H0)/sqrt(v/n)
    return resultat(t,student_bilaterale(t,n-1),alpha,ddl=n-1)

def student_apparie(x,y,alpha=.05):
    x=donnees(x); y=donnees(y)
    if len(x)!=len(y): raise ValueError('Les paires doivent être complètes.')
    return student_une_moyenne([a-b for a,b in zip(x,y)],0,alpha)

def student_welch(x,y,alpha=.05):
    x=donnees(x); y=donnees(y); n=len(x); m=len(y)
    a=VARR(x)/n; b=VARR(y)/m
    if a+b<=0: raise ValueError('Erreur standard nulle.')
    ddl=(a+b)**2/(a*a/(n-1)+b*b/(m-1))
    t=(MOY(x)-MOY(y))/sqrt(a+b)
    return resultat(t,student_bilaterale(t,ddl),alpha,ddl=ddl)
