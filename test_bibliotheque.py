import unittest
from math import exp, pi, sqrt
from lois import Bernoulli, Binomiale, Poisson, Normale, Exponentielle, Hypergeometrique, Geometrique, Uniforme, UniformeDiscrete, KhiDeux, Student, Fisher
from va import VA, LC
from est import MOY,VARR,erreur_standard,maximum_vraisemblance,intervalle_confiance
from probabilites import conditionnelle,bayes,union,comb
from graphiques import histogramme,boite_moustaches

class Bibliotheque(unittest.TestCase):
    def test_lois_discretes(self):
        self.assertAlmostEqual(Binomiale(10,.5).probabilite(3),.1171875)
        self.assertAlmostEqual(Poisson(2).repartition(0),exp(-2))
        self.assertAlmostEqual(Bernoulli(.3).variance(),.21)
        self.assertAlmostEqual(Geometrique(.5).esperance(),2)
        self.assertAlmostEqual(Hypergeometrique(10,4,2).esperance(),.8)
        self.assertAlmostEqual(UniformeDiscrete(1,3).variance(),2/3)
    def test_lois_continues(self):
        self.assertAlmostEqual(Normale().repartition(0),.5)
        self.assertAlmostEqual(Exponentielle(2).repartition(1),1-exp(-2))
        self.assertAlmostEqual(Uniforme(2,4).repartition(3),.5)
        self.assertAlmostEqual(KhiDeux(2).repartition(2),1-exp(-1))
        self.assertAlmostEqual(Student(1).repartition(1),.75)
        self.assertAlmostEqual(Fisher(2,2).repartition(1),.5)
    def test_va(self):
        x=VA({1:.5,3:.5}); self.assertEqual(x.esp(),2); self.assertEqual(x.var(),1)
        self.assertEqual(x.transformation(lambda v:2*v).esp(),4)
        self.assertEqual(LC({(1,1):.5,(2,2):.5}).correlation(),1)
    def test_estimation(self):
        self.assertEqual(MOY([1,2,3]),2); self.assertEqual(VARR([1,2,3]),1)
        self.assertAlmostEqual(erreur_standard([1,2,3]),1/sqrt(3))
        self.assertEqual(maximum_vraisemblance([1,2,3],'poisson'),2)
        a,b=intervalle_confiance([1,2,3]); self.assertAlmostEqual((a+b)/2,2)
    def test_probabilites(self):
        self.assertAlmostEqual(conditionnelle(.2,.5),.4)
        self.assertAlmostEqual(bayes(.4,.5,.4),.5)
        self.assertAlmostEqual(union(.5,.4,.2),.7); self.assertEqual(comb(5,2),10)
    def test_graphiques(self):
        self.assertEqual(histogramme([0,1,2],[0,1,2]),[1,2])
        self.assertEqual(boite_moustaches([1,2,3])['mediane'],2)
if __name__=='__main__': unittest.main()
