"""Probabilités élémentaires sur événements et dénombrement."""
from math import comb as _comb, factorial

def proba(favorables, possibles):
    if possibles <= 0 or not 0 <= favorables <= possibles:
        raise ValueError('Effectifs invalides.')
    return favorables / possibles

def conditionnelle(p_intersection, p_condition):
    if not 0 < p_condition <= 1 or not 0 <= p_intersection <= p_condition:
        raise ValueError('Probabilités invalides.')
    return p_intersection / p_condition

def union(p_a, p_b, p_intersection):
    if not all(0 <= p <= 1 for p in (p_a,p_b,p_intersection)) or not max(0,p_a+p_b-1) <= p_intersection <= min(p_a,p_b):
        raise ValueError('Probabilités incompatibles.')
    return p_a+p_b-p_intersection

def bayes(p_b_sachant_a, p_a, p_b):
    if not all(0 <= p <= 1 for p in (p_b_sachant_a,p_a,p_b)):
        raise ValueError('Probabilités invalides.')
    return conditionnelle(p_b_sachant_a*p_a,p_b)

def comb(n,k):
    return _comb(n,k)

def arrangements(n,k):
    if not isinstance(n,int) or not isinstance(k,int) or not 0<=k<=n: raise ValueError('n et k invalides.')
    return factorial(n)//factorial(n-k)
