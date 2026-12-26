import unittest
from tests_statistiques.shapiro_wilk import p_value, shapiro_wilk_p_value, shapiro_wilk_tableau

class TestPValue(unittest.TestCase):
    def test_n3(self):
        self.assertAlmostEqual(p_value(.75, 3), 0)
        self.assertAlmostEqual(p_value(1, 3), 1)
    def test_monotonie(self):
        for n in (4, 8, 12, 30):
            self.assertLess(p_value(.8,n), p_value(.9,n))
            self.assertLess(p_value(.9,n), p_value(.99,n))
    def test_decision(self):
        r=shapiro_wilk_p_value([0,0,0,0,10])
        self.assertTrue(r['rejet_H0'])
        self.assertFalse(shapiro_wilk_p_value([1,2,3,4,5])['rejet_H0'])
    def test_comparaison(self):
        x=[1,2,4,5,7,8,10,11,13,14,16,18]
        a=shapiro_wilk_p_value(x)
        b=shapiro_wilk_tableau(x)
        self.assertEqual(a['W'],b['W'])
        self.assertTrue(0 <= a['p_value'] <= 1)
    def test_invalides(self):
        for W,n in ((-1,5),(1.1,5),(.9,2),(.9,31),(float('nan'),5)):
            with self.assertRaises(ValueError): p_value(W,n)
        with self.assertRaises(ValueError): shapiro_wilk_p_value([1,2,3],alpha=1)

if __name__ == '__main__': unittest.main()
