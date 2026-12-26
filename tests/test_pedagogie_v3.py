import unittest
import core, descriptive as d, probabilites as p, est, graphiques as g, lois, va, distributions as dist
import tests_statistiques as t
from pedagogie import expliquer, expliquer_MOY

class PedagogieV3(unittest.TestCase):
    def test_modification(self):
        x=[1,2,3,4,5]; a=expliquer_MOY(x); x[0]=11; b=expliquer_MOY(x)
        self.assertEqual(a['resultat'],3); self.assertEqual(b['resultat'],5)
        self.assertEqual(a['donnees'][0],1); self.assertEqual(b['somme'],25)
        self.assertEqual(a['formule'],b['formule'])
    def test_familles(self):
        x=[1,2,3,4,5]; y=[2,4,5,7,9]
        cases=[(core.somme,(x,),{}),(d.covariance,(x,y),{'corrigee':True}),
          (d.correlation_pearson,(x,y),{}),(p.conditionnelle,(.2,.4),{}),
          (p.bayes,(.5,.4,.3),{}),(p.comb,(5,2),{}),
          (est.maximum_vraisemblance,(x,'poisson'),{}),(est.intervalle_confiance,(x,),{}),
          (g.histogramme,(x,[0,3,5]),{}),(g.boite_moustaches,(x,),{}),
          (t.student_une_moyenne,(x,),{'moyenne_H0':2}),(t.student_apparie,(x,y),{}),
          (t.student_welch,(x,y),{}),(t.fisher_variances,(x,y),{}),
          (t.khi_deux_ajustement,([10,20],[15,15]),{}),
          (t.khi_deux_independance,([[10,20],[20,10]],),{}),
          (t.khi_deux_variance,(x,2),{}),(t.shapiro_wilk_tableau,(x,),{}),
          (t.shapiro_wilk_p_value,(x,),{}),(t.kolmogorov_smirnov,(x,lois.Normale().repartition),{}),
          (dist.normal_repartition,(0,),{})]
        for f,args,kw in cases:
            with self.subTest(f=f.__name__):
                fiche=expliquer(f,*args,**kw)
                self.assertEqual(fiche['resultat'],f(*args,**kw)); self.assertTrue(fiche['formule']); self.assertTrue(fiche['etapes'])
    def test_lois(self):
        for obj in (lois.Bernoulli(.3),lois.Binomiale(4,.3),lois.Poisson(2),lois.Geometrique(.3),lois.Hypergeometrique(10,4,3),lois.UniformeDiscrete(1,4),lois.Uniforme(1,4),lois.Exponentielle(2),lois.Normale(),lois.KhiDeux(4),lois.Student(5),lois.Fisher(5,8)):
            for nom in ('esperance','variance','ecart_type','repartition'):
                f=getattr(obj,nom); args=(2,) if nom=='repartition' else ()
                with self.subTest(loi=type(obj).__name__,nom=nom): self.assertEqual(expliquer(f,*args)['resultat'],f(*args))
        v=va.VA({0:.5,1:.5}); self.assertEqual(expliquer(v.esp)['resultat'],.5)
        lc=va.LC({(0,0):.5,(1,1):.5}); self.assertEqual(expliquer(lc.covariance)['resultat'],.25)
    def test_erreurs(self):
        with self.assertRaises(ValueError): expliquer(d.moyenne,[])
        with self.assertRaises(ValueError): expliquer(d.variance,[1],corrigee=True)

if __name__=='__main__': unittest.main()
