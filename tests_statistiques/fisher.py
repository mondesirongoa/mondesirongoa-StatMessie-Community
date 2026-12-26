"""Comparaison bilatérale de deux variances de populations normales."""
from .commun import donnees,VARR,resultat
from distributions import fisher_survie

def fisher_variances(x,y,alpha=.05):
    x=donnees(x); y=donnees(y); a=VARR(x); b=VARR(y)
    if min(a,b)<=0: raise ValueError('Les variances doivent être positives.')
    f=a/b; d1=len(x)-1; d2=len(y)-1
    p=2*min(fisher_survie(f,d1,d2),fisher_survie(1/f,d2,d1))
    return resultat(f,p,alpha,ddl=(d1,d2))
