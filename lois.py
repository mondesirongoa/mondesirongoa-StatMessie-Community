"""Lois usuelles. Calculs en bibliothèque standard ; paramètres explicites."""
from math import exp, log, sqrt, pi, floor, comb, factorial, lgamma, isfinite
from distributions import normal_repartition, beta_reg, gamma_survie

def _p(p):
    if not 0<=p<=1: raise ValueError('p doit être dans [0,1].')
def _positif(x):
    if not isfinite(x) or x<=0: raise ValueError('Paramètre strictement positif requis.')
def _entier(n,minimum=0):
    if isinstance(n,bool) or not isinstance(n,int) or n<minimum: raise ValueError('Entier invalide.')
class _Loi:
    def ecart_type(self): return sqrt(self.variance())
class Bernoulli(_Loi):
    def __init__(self,p): _p(p); self.p=p
    def probabilite(self,k): return self.p if k==1 else 1-self.p if k==0 else 0.
    def repartition(self,x): return 0. if x<0 else 1-self.p if x<1 else 1.
    def esperance(self): return self.p
    def variance(self): return self.p*(1-self.p)
class Binomiale(_Loi):
    def __init__(self,n,p): _entier(n); _p(p); self.n=n; self.p=p
    def probabilite(self,k):
        if not isinstance(k,int) or not 0<=k<=self.n: return 0.
        return comb(self.n,k)*self.p**k*(1-self.p)**(self.n-k)
    def repartition(self,x): return min(1.,sum(self.probabilite(k) for k in range(max(0,min(self.n,floor(x))+1))))
    def esperance(self): return self.n*self.p
    def variance(self): return self.n*self.p*(1-self.p)
class Poisson(_Loi):
    def __init__(self,lambda_):
        if not isfinite(lambda_) or lambda_<0: raise ValueError('Lambda doit être positif ou nul.')
        self.lambda_=lambda_
    def probabilite(self,k):
        if not isinstance(k,int) or k<0: return 0.
        if self.lambda_==0: return float(k==0)
        return exp(-self.lambda_+k*log(self.lambda_)-lgamma(k+1))
    def repartition(self,x): return 0. if x<0 else gamma_survie(floor(x)+1,self.lambda_)
    def esperance(self): return self.lambda_
    def variance(self): return self.lambda_
class Geometrique(_Loi):
    """Nombre d'essais jusqu'au premier succès, support 1,2,..."""
    def __init__(self,p): _p(p); _positif(p); self.p=p
    def probabilite(self,k): return self.p*(1-self.p)**(k-1) if isinstance(k,int) and k>=1 else 0.
    def repartition(self,x): return 0. if x<1 else 1-(1-self.p)**floor(x)
    def esperance(self): return 1/self.p
    def variance(self): return (1-self.p)/self.p**2
class Hypergeometrique(_Loi):
    def __init__(self,N,K,n):
        _entier(N,1); _entier(K); _entier(n)
        if K>N or n>N: raise ValueError('K et n doivent être <= N.')
        self.N,self.K,self.n=N,K,n
    def probabilite(self,k):
        if not isinstance(k,int) or not max(0,self.n-(self.N-self.K))<=k<=min(self.n,self.K): return 0.
        return comb(self.K,k)*comb(self.N-self.K,self.n-k)/comb(self.N,self.n)
    def repartition(self,x): return min(1.,sum(self.probabilite(k) for k in range(max(0,min(self.n,floor(x))+1))))
    def esperance(self): return self.n*self.K/self.N
    def variance(self):
        if self.N==1: return 0.
        p=self.K/self.N
        return self.n*p*(1-p)*(self.N-self.n)/(self.N-1)
class UniformeDiscrete(_Loi):
    def __init__(self,a,b):
        if not isinstance(a,int) or not isinstance(b,int) or b<a: raise ValueError('Bornes entières invalides.')
        self.a,self.b=a,b
    def probabilite(self,k): return 1/(self.b-self.a+1) if isinstance(k,int) and self.a<=k<=self.b else 0.
    def repartition(self,x): return max(0,min(self.b-self.a+1,floor(x)-self.a+1))/(self.b-self.a+1)
    def esperance(self): return (self.a+self.b)/2
    def variance(self): return ((self.b-self.a+1)**2-1)/12
class Uniforme(_Loi):
    def __init__(self,a,b):
        if not isfinite(a) or not isfinite(b) or a>=b: raise ValueError('Bornes invalides.')
        self.a,self.b=a,b
    def densite(self,x): return 1/(self.b-self.a) if self.a<=x<=self.b else 0.
    def repartition(self,x): return max(0.,min(1.,(x-self.a)/(self.b-self.a)))
    def esperance(self): return (self.a+self.b)/2
    def variance(self): return (self.b-self.a)**2/12
class Exponentielle(_Loi):
    def __init__(self,lambda_): _positif(lambda_); self.lambda_=lambda_
    def densite(self,x): return self.lambda_*exp(-self.lambda_*x) if x>=0 else 0.
    def repartition(self,x): return 1-exp(-self.lambda_*x) if x>=0 else 0.
    def esperance(self): return 1/self.lambda_
    def variance(self): return 1/self.lambda_**2
class Normale(_Loi):
    def __init__(self,mu=0,sigma=1):
        _positif(sigma)
        if not isfinite(mu): raise ValueError('Moyenne non finie.')
        self.mu,self.sigma=mu,sigma
    def densite(self,x): return exp(-.5*((x-self.mu)/self.sigma)**2)/(self.sigma*sqrt(2*pi))
    def repartition(self,x): return normal_repartition((x-self.mu)/self.sigma)
    def esperance(self): return self.mu
    def variance(self): return self.sigma**2
class KhiDeux(_Loi):
    def __init__(self,ddl): _positif(ddl); self.ddl=ddl
    def densite(self,x):
        if x<0: return 0.
        a=self.ddl/2
        if x==0: return float('inf') if a<1 else .5 if a==1 else 0.
        return exp((a-1)*log(x)-x/2-a*log(2)-lgamma(a))
    def repartition(self,x): return 0. if x<=0 else 1-gamma_survie(self.ddl/2,x/2)
    def esperance(self): return self.ddl
    def variance(self): return 2*self.ddl
class Student(_Loi):
    def __init__(self,ddl): _positif(ddl); self.ddl=ddl
    def densite(self,x):
        d=self.ddl
        return exp(lgamma((d+1)/2)-lgamma(d/2)-.5*log(d*pi)-(d+1)/2*log(1+x*x/d))
    def repartition(self,x):
        d=self.ddl; b=beta_reg(d/2,.5,d/(d+x*x))/2
        return b if x<0 else 1-b
    def esperance(self):
        if self.ddl<=1: raise ValueError('Espérance non définie.')
        return 0.
    def variance(self):
        if self.ddl<=2: raise ValueError('Variance finie non définie.')
        return self.ddl/(self.ddl-2)
class Fisher(_Loi):
    def __init__(self,d1,d2): _positif(d1); _positif(d2); self.d1,self.d2=d1,d2
    def densite(self,x):
        a,b=self.d1/2,self.d2/2
        if x<0: return 0.
        if x==0: return float('inf') if a<1 else 1. if a==1 else 0.
        return exp(a*log(self.d1/self.d2)+(a-1)*log(x)-(a+b)*log(1+self.d1*x/self.d2)+lgamma(a+b)-lgamma(a)-lgamma(b))
    def repartition(self,x): return 0. if x<=0 else beta_reg(self.d1/2,self.d2/2,self.d1*x/(self.d1*x+self.d2))
    def esperance(self):
        if self.d2<=2: raise ValueError('Espérance finie non définie.')
        return self.d2/(self.d2-2)
    def variance(self):
        if self.d2<=4: raise ValueError('Variance finie non définie.')
        a,b=self.d1,self.d2
        return 2*b*b*(a+b-2)/(a*(b-2)**2*(b-4))
