import unittest
import pipeline as p
class Domain(unittest.TestCase):
 def test_explicit_numeric_domain(self):
  for xs,fs,f in [([0,True,0],128,10),([0,'1',0],128,10),([0,1,0],True,0.1),([0,1,0],128,True),([0,1,0],128,'10')]:
   with self.assertRaises(ValueError):p.spectral_power(xs,fs,f)
  self.assertEqual(p.spectral_power([1,1,1],128,10),0)
