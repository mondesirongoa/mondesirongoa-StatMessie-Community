import unittest
from pedagogie import expliquer_MOY


class TestPedagogie(unittest.TestCase):
    def test_modification(self):
        x = [10, 12, 14, 16, 18]
        avant = expliquer_MOY(x)
        x[0] = 20
        apres = expliquer_MOY(x)
        self.assertEqual(avant['resultat'], 14)
        self.assertEqual(apres['resultat'], 16)
        self.assertEqual(avant['donnees'][0], 10)
        self.assertEqual(avant['formule'], apres['formule'])
        self.assertEqual(apres['somme'], 80)
        self.assertEqual(apres['n'], 5)

    def test_ajout(self):
        self.assertEqual(expliquer_MOY([2, 4, 9])['resultat'], 5)

    def test_vide(self):
        with self.assertRaises(ValueError):
            expliquer_MOY([])

    def test_invalide(self):
        with self.assertRaises(TypeError):
            expliquer_MOY([1, '2'])


if __name__ == '__main__':
    unittest.main()
