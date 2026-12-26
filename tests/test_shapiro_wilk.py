import unittest
from tests_statistiques.shapiro_wilk import *

class TestShapiroWilk(unittest.TestCase):
    def test_tables(self):
        for n in range(3,31):
            self.assertEqual(len(coefficients_shapiro_wilk(n)), n//2)
        self.assertEqual(len(CRITIQUES),48)
        self.assertEqual(valeur_critique(12), .859)
        self.assertEqual(valeur_critique(12,.01), .805)
    def test_n3(self):
        self.assertAlmostEqual(statistique_W([1,2,3]),1,places=4)
    def test_n_pair(self):
        self.assertGreater(statistique_W(range(1,11)),.9)
    def test_n_impair(self):
        self.assertGreater(statistique_W(range(1,12)),.9)
    def test_decision(self):
        self.assertFalse(shapiro_wilk([1,2,3,4,5])['rejet_H0'])
        self.assertTrue(shapiro_wilk([0,0,0,0,10])['rejet_H0'])
    def test_invalides(self):
        for x in ([1,1,1],[1,2],[1,2,float('nan')],list(range(31))):
            with self.assertRaises(ValueError): statistique_W(x)
        with self.assertRaises(ValueError): valeur_critique(12,.1)
    def test_invariance(self):
        x=[1,2,4,6,10]
        self.assertAlmostEqual(statistique_W(x),statistique_W([3*v+7 for v in x]))

if __name__ == '__main__': unittest.main()
