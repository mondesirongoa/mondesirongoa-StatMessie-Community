"""Fonctions de répartition numériques (bibliothèque standard uniquement)."""
from math import exp, log, lgamma, sqrt, isfinite, erfc

def _beta_fraction(a,b,x):
    tiny=1e-300
    c=1.; d=1-(a+b)*x/(a+1)
    if abs(d)<tiny: d=tiny
    d=1/d; h=d
    for m in range(1,10001):
        for v in (m*(b-m)*x/((a+2*m-1)*(a+2*m)), -(a+m)*(a+b+m)*x/((a+2*m)*(a+2*m+1))):
            d=1+v*d
            if abs(d)<tiny: d=tiny
            c=1+v/c
            if abs(c)<tiny: c=tiny
            d=1/d; delta=d*c; h*=delta
        if abs(delta-1)<3e-14: return h
    raise ArithmeticError('Non-convergence de la bêta incomplète.')

def beta_reg(a,b,x):
    if a<=0 or b<=0 or not 0<=x<=1: raise ValueError('Paramètres bêta invalides.')
    if x==0 or x==1: return x
    t=exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*log(x)+b*log(1-x))
    if x<(a+1)/(a+b+2): return t*_beta_fraction(a,b,x)/a
    return 1-t*_beta_fraction(b,a,1-x)/b

def gamma_survie(a,x):
    if a<=0 or x<0: raise ValueError('Paramètres gamma invalides.')
    if x==0: return 1.
    t=exp(a*log(x)-x-lgamma(a))
    if x<a+1:
        terme=1/a; s=terme
        for i in range(1,10001):
            terme*=x/(a+i); s+=terme
            if abs(terme)<abs(s)*3e-14: return max(0.,1-t*s)
    else:
        b=x+1-a; c=1e300; d=1/b; h=d
        for i in range(1,10001):
            an=-i*(i-a); b+=2; d=an*d+b
            if abs(d)<1e-300: d=1e-300
            c=b+an/c
            if abs(c)<1e-300: c=1e-300
            d=1/d; delta=d*c; h*=delta
            if abs(delta-1)<3e-14: return min(1.,max(0.,t*h))
    raise ArithmeticError('Non-convergence de la gamma incomplète.')

def student_bilaterale(t,ddl):
    return beta_reg(ddl/2,.5,ddl/(ddl+t*t))

def fisher_survie(f,d1,d2):
    return beta_reg(d2/2,d1/2,d2/(d2+d1*f))

def normal_repartition(x): return .5*erfc(-x/sqrt(2))
