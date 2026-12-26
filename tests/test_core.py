"""Tests du module core de StatMessie. À placer à côté de core.py."""
import unittest
from core import valider_donnees, effectif, somme, somme_carres


class TestCore(unittest.TestCase):
    def test_serie(self):
        donnees = [10, 11, 12, 13, 14, 15]
        self.assertTrue(valider_donnees(donnees))
        self.assertEqual(effectif(donnees), 6)
        self.assertEqual(somme(donnees), 75)
        self.assertEqual(somme_carres(donnees), 955)

    def test_negatifs_et_decimaux(self):
        self.assertEqual(somme([-2, 0, 1.5]), -0.5)
        self.assertEqual(somme_carres([-2, 0, 1.5]), 6.25)

    def test_entrees_invalides(self):
        for fonction in (valider_donnees, effectif, somme, somme_carres):
            for donnees, erreur in (([], ValueError), ((1, 2), TypeError),
                                   ([1, '2'], TypeError), ([True], TypeError),
                                   ([float('nan')], ValueError),
                                   ([float('inf')], ValueError)):
                with self.subTest(fonction=fonction.__name__, donnees=donnees):
                    with self.assertRaises(erreur):
                        fonction(donnees)


if __name__ == '__main__':
    unittest.main()
