import unittest
from tests_statistiques.student import *
from tests_statistiques.khi_deux import *
from tests_statistiques.fisher import *
from tests_statistiques.kolmogorov_smirnov import *
from distributions import normal_repartition

class Tests(unittest.TestCase):
 def test_student(self):
  r=student_une_moyenne([1,2,3,4,5],3)
  self.assertEqual(r['statistique'],0); self.assertAlmostEqual(r['p_value'],1)
  r=student_une_moyenne([1,2,3,4,5],0)
  self.assertAlmostEqual(r['p_value'],0.0132355995636827,places=12)
 def test_paires(self):
  r=student_apparie([2,4,6,8],[1,2,3,4]); self.assertAlmostEqual(r['statistique'],15**.5)
 def test_welch(self):
  self.assertAlmostEqual(student_welch([1,2,3],[1,2,3])['p_value'],1)
 def test_khi(self):
  self.assertAlmostEqual(khi_deux_ajustement([10,10],[10,10])['p_value'],1)
  self.assertAlmostEqual(khi_deux_independance([[10,10],[10,10]])['p_value'],1)
  self.assertAlmostEqual(khi_deux_variance([1,2,3],1)['p_value'],2*__import__('math').exp(-1))
 def test_fisher(self):
  self.assertAlmostEqual(fisher_variances([1,2,3],[1,2,3])['p_value'],1)
 def test_ks(self):
  r=kolmogorov_smirnov([.2,.5,.8],lambda x:x)
  self.assertAlmostEqual(r['statistique'],.2)
  self.assertTrue(0<=r['p_value']<=1)
 def test_invalides(self):
  with self.assertRaises(ValueError): student_une_moyenne([1,1])
  with self.assertRaises(ValueError): kolmogorov_smirnov([1,1],normal_repartition)
  with self.assertRaises(ValueError): khi_deux_ajustement([1,2],[1,1])
if __name__=='__main__': unittest.main()
