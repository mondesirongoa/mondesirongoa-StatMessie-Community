"""KS à un échantillon, loi continue entièrement spécifiée ; p asymptotique."""
from math import exp, sqrt, isfinite
from .commun import donnees,resultat

def kolmogorov_smirnov(x,repartition,alpha=.05):
    x=sorted(donnees(x,1)); n=len(x); f=[repartition(v) for v in x]
    if any(not isfinite(v) or not 0<=v<=1 for v in f) or any(a>b for a,b in zip(f,f[1:])): raise ValueError('Répartition invalide.')
    if len(set(x))<n: raise ValueError('Ex aequo : calibration continue non applicable.')
    d=max(max((i+1)/n-v,v-i/n) for i,v in enumerate(f))
    z=(sqrt(n)+.12+.11/sqrt(n))*d
    if z==0: p=1.
    elif z<1.18:
        from math import pi
        p=1-sqrt(2*pi)/z*sum(exp(-(2*k-1)**2*pi*pi/(8*z*z)) for k in range(1,101))
    else:
        p=2*sum((-1)**(k-1)*exp(-2*k*k*z*z) for k in range(1,101))
    return resultat(d,p,alpha,methode='Approximation asymptotique corrigée')
