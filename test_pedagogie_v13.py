import unittest
import core, descriptive as d, probabilites as p, est, graphiques as g, lois, va
from pedagogie import expliquer, NOTICES, expliquer_MOY
import tests_statistiques as t

class PedagogieV13(unittest.TestCase):
    def test_moyenne_actualisee(self):
        x=[10,12,14,16,18]; a=expliquer_MOY(x); x[0]=20; b=expliquer_MOY(x)
        self.assertEqual((a['resultat'],b['resultat']),(14,16))
        self.assertEqual(a['donnees'][0],10)
        self.assertEqual(b['etapes'][0]['resultat'],80)
    def test_descriptif(self):
        x=[1,2,3,4,20]
        for f in (d.moyenne,d.mediane,d.frequences,d.mode,d.variance,d.ecart_type,d.minimum,d.maximum,d.etendue,d.quartiles,d.ecart_interquartile,d.bornes_aberrantes,d.valeurs_aberrantes,d.resume_quartiles):
            self.assertEqual(expliquer(f,x)['resultat'],f(x))
        self.assertEqual(expliquer(d.variance,x,corrigee=True)['resultat'],d.variance(x,corrigee=True))
    def test_tests(self):
        x=[1,2,3,4,5]; f=expliquer(t.student_une_moyenne,x)
        self.assertEqual(f['resultat'],t.student_une_moyenne(x))
        self.assertEqual(f['etapes'][-1]['decision'],f['resultat']['decision'])
    def test_autres(self):
        for f,args in [(p.bayes,(.5,.4,.3)),(est.VARR,([1,2,3],)),(g.histogramme,([1,2],[0,2,3])),(lois.Normale().repartition,(0,)),(va.VA({0:.5,1:.5}).esp,())]:
            self.assertEqual(expliquer(f,*args)['resultat'],f(*args))
    def test_notices(self):
        for mod in (core,d,p,est,g,t):
            for name in getattr(mod,'__all__',[]): self.assertIn((mod.__name__,name),NOTICES)
    def test_erreur(self):
        with self.assertRaises(ValueError): expliquer(d.moyenne,[])
if __name__=='__main__': unittest.main()
