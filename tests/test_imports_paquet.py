"""Vérifie les points d'entrée destinés à la future interface."""
import unittest
import tests_statistiques as ts

class TestPaquet(unittest.TestCase):
    def test_exports(self):
        for nom in ts.__all__:
            self.assertTrue(callable(getattr(ts, nom)))

    def test_student(self):
        self.assertAlmostEqual(ts.student_une_moyenne([1, 2, 3], 2)['p_value'], 1)

    def test_shapiro_deux_methodes(self):
        x = [1, 2, 3, 4, 5]
        a = ts.shapiro_wilk_tableau(x)
        b = ts.shapiro_wilk_p_value(x)
        self.assertEqual(a['W'], b['W'])
        self.assertIn('valeur_critique', a)
        self.assertIn('p_value', b)
