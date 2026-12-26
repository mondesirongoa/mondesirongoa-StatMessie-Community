from math import isfinite, sqrt

def donnees(x, minimum=2):
    x=[float(v) for v in x]
    if len(x)<minimum or not all(isfinite(v) for v in x):
        raise ValueError('Échantillon trop petit ou valeurs non finies.')
    return x

def MOY(x): return sum(x)/len(x)
def VARR(x):
    m=MOY(x)
    return sum((v-m)**2 for v in x)/(len(x)-1)

def resultat(statistique,p,alpha,**infos):
    if not 0<alpha<1: raise ValueError('alpha doit être entre 0 et 1.')
    p=max(0.,min(1.,p)); rejet=p<=alpha
    return dict(statistique=statistique,p_value=p,alpha=alpha,rejet_H0=rejet,
                decision='Rejet de H0' if rejet else 'Non-rejet de H0',**infos)
