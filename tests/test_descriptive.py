"""Tests de StatMessie : placer avec core.py et descriptive.py."""
import unittest
import descriptive as d


class TestDescriptive(unittest.TestCase):
    def setUp(self):
        self.x = [10, 11, 12, 13, 14, 15]

    def test_position(self):
        self.assertEqual(d.moyenne(self.x), 12.5)
        self.assertEqual(d.mediane(self.x), 12.5)
        self.assertEqual(d.mediane([3, 1, 2]), 2)
        self.assertEqual(d.mode([1, 2, 2, 3]), [2])
        self.assertEqual(d.mode([1, 1, 2, 2]), [1, 2])
        self.assertEqual(d.frequences([1, 1, 2]), {1: 2, 2: 1})

    def test_dispersion(self):
        self.assertAlmostEqual(d.variance(self.x), 35 / 12)
        self.assertAlmostEqual(d.variance(self.x, corrigee=True), 3.5)
        self.assertAlmostEqual(d.ecart_type(self.x) ** 2, 35 / 12)
        self.assertEqual(d.etendue(self.x), 5)
        self.assertEqual(d.quartiles(self.x), (11, 12.5, 14))
        self.assertEqual(d.ecart_interquartile(self.x), 3)
        self.assertEqual(d.variance([4]), 0)

    def test_liaison(self):
        y = [2 * v for v in self.x]
        self.assertAlmostEqual(d.covariance(self.x, y), 35 / 6)
        self.assertAlmostEqual(d.correlation_pearson(self.x, y), 1)
        self.assertAlmostEqual(d.correlation_pearson(self.x, [-v for v in y]), -1)
        with self.assertRaises(ValueError):
            d.correlation_pearson(self.x, [1] * 6)
        with self.assertRaises(ValueError):
            d.covariance(self.x, [1])

    def test_erreurs(self):
        for f in (d.moyenne, d.mediane, d.mode, d.variance, d.quartiles):
            with self.assertRaises(ValueError):
                f([])
            with self.assertRaises(TypeError):
                f([1, '2'])
        with self.assertRaises(ValueError):
            d.variance([1], corrigee=True)
        with self.assertRaises(TypeError):
            d.variance(self.x, corrigee='oui')



class TestValeursAberrantes(unittest.TestCase):
    def test_detection(self):
        x = [100, 1, 2, 3, 4, 5, 6, 7, 8]
        self.assertEqual(d.quartiles(x), (3, 5, 7))
        self.assertEqual(d.ecart_interquartile(x), 4)
        self.assertEqual(d.bornes_aberrantes(x), (-3, 13))
        self.assertEqual(d.valeurs_aberrantes(x), [100])
        self.assertEqual(d.resume_quartiles(x)['valeurs_aberrantes'], [100])
        self.assertEqual(x[0], 100)

    def test_limites_et_repetitions(self):
        self.assertEqual(d.valeurs_aberrantes([0, 0, 0, 0, 0, 0, 9, 9]), [9, 9])
        self.assertEqual(d.valeurs_aberrantes([2]), [])
        self.assertEqual(d.valeurs_aberrantes([1, 2, 3, 4, 5, 6]), [])
        # Une valeur exactement sur la borne n'est pas aberrante.
        self.assertEqual(d.valeurs_aberrantes([0, 0, 1, 1, 2, 2, 5]), [])
        with self.assertRaises(ValueError):
            d.valeurs_aberrantes([])


if __name__ == '__main__':
    unittest.main()
