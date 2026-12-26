"""Variables aléatoires discrètes à support fini."""
from math import exp, sqrt, isclose, isfinite

class VA:
    def __init__(self, probabilites):
        self.p = dict(probabilites)
        if not self.p or any(not isfinite(x) or not isfinite(p) or p<0 for x,p in self.p.items()) or not isclose(sum(self.p.values()),1,abs_tol=1e-10,rel_tol=0):
            raise ValueError('Support fini et probabilités positives de somme 1 requis.')
    def proba(self,x): return self.p.get(x,0.)
    def rep(self,x): return sum(p for v,p in self.p.items() if v<=x)
    def esp(self): return sum(x*p for x,p in self.p.items())
    def var(self): return self.moment_centre(2)
    def ecart_type(self): return sqrt(self.var())
    def moment(self,r): return sum(x**r*p for x,p in self.p.items())
    def moment_centre(self,r):
        m=self.esp(); return sum((x-m)**r*p for x,p in self.p.items())
    def fonction_generatrice(self,t): return sum(exp(t*x)*p for x,p in self.p.items())
    def transformation(self,f):
        p={}
        for x,v in self.p.items():
            y=f(x); p[y]=p.get(y,0)+v
        return VA(p)

class LC:
    """Loi conjointe : dictionnaire {(x,y): probabilité}."""
    def __init__(self,probabilites):
        self.p=dict(probabilites)
        if not self.p or any(not isinstance(k,tuple) or len(k)!=2 or not all(isfinite(v) for v in k) or not isfinite(p) or p<0 for k,p in self.p.items()) or not isclose(sum(self.p.values()),1,abs_tol=1e-10,rel_tol=0): raise ValueError('Loi conjointe invalide.')
    def marginales(self):
        a={}; b={}
        for (x,y),p in self.p.items(): a[x]=a.get(x,0)+p; b[y]=b.get(y,0)+p
        return VA(a),VA(b)
    def covariance(self):
        x,y=self.marginales(); return sum(a*b*p for (a,b),p in self.p.items())-x.esp()*y.esp()
    def correlation(self):
        x,y=self.marginales(); d=x.ecart_type()*y.ecart_type()
        if d==0: raise ValueError('Corrélation indéfinie.')
        return self.covariance()/d
    def combinaison(self,a,b):
        p={}
        for (x,y),v in self.p.items():
            z=a*x+b*y; p[z]=p.get(z,0)+v
        return VA(p)
